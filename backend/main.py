"""
FastAPI backend server for LLM-powered chat service.
Provides a POST /chat endpoint that processes messages with tool calling support.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal, Optional, List
from orchestrator import ChatOrchestrator
import yfinance as yf
from datetime import datetime
from dotenv import load_dotenv
import os
import httpx

# Load environment variables from .env file
load_dotenv(dotenv_path="../.env")
OPENAI_API_KEY = os.getenv("OPENAI_KEY")
MARKETAUX_API_KEY = os.getenv("MARKETAUX_API")
print(f"OpenAI Key loaded: {OPENAI_API_KEY[:20]}..." if OPENAI_API_KEY else "No OpenAI Key")


# Pydantic models for request/response
class Message(BaseModel):
    """Single message in a conversation."""
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    """Request body for /chat endpoint."""
    messages: list[Message]


class ChatResponse(BaseModel):
    """Response body for /chat endpoint."""
    reply: str


class StockPrice(BaseModel):
    """Stock price information."""
    symbol: str
    price: float
    currency: str
    company_name: str
    change_percent: Optional[float] = None
    previous_close: Optional[float] = None
    timestamp: str
    error: Optional[str] = None


class NewsArticle(BaseModel):
    """News article information."""
    uuid: str
    title: str
    description: str
    url: str
    published_at: str
    source: str
    entities: List[str]
    image_url: Optional[str] = None


class NewsResponse(BaseModel):
    """Response for news endpoint."""
    symbol: str
    articles: List[NewsArticle]
    total_found: int


# Initialize FastAPI app
app = FastAPI(title="LLM Chat Service", version="1.0.0")

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Initialize orchestrator (reads OPENAI_API_KEY from environment)
try:
    orchestrator = ChatOrchestrator(OPENAI_API_KEY)
except ValueError as e:
    print(f"Error initializing orchestrator: {e}")
    print("Make sure OPENAI_API_KEY is set in your environment")
    orchestrator = None


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Process a chat conversation with LLM and tool calling support.
    
    Args:
        request: ChatRequest with list of messages
    
    Returns:
        ChatResponse with the model's reply
    
    Raises:
        HTTPException: If orchestrator is not initialized or processing fails
    """
    if orchestrator is None:
        raise HTTPException(
            status_code=500,
            detail="Orchestrator not initialized. Check OPENAI_API_KEY environment variable."
        )
    
    try:
        # Convert Pydantic models to dict format expected by orchestrator
        messages = [msg.model_dump() for msg in request.messages]
        
        # Process the chat with tool calling
        reply = orchestrator.process_chat(messages)
        
        return ChatResponse(reply=reply)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "orchestrator_initialized": orchestrator is not None
    }


@app.get("/api/stock/{symbol}", response_model=StockPrice)
async def get_stock_price(symbol: str):
    """
    Get the current price for a specific stock symbol.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
    
    Returns:
        StockPrice with current price information
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        hist = ticker.history(period="2d")
        
        # Get current price
        current_price = (
            info.get('currentPrice') or 
            info.get('regularMarketPrice') or 
            info.get('previousClose')
        )
        
        if current_price is None:
            raise HTTPException(
                status_code=404,
                detail=f"Unable to fetch price data for {symbol}"
            )
        
        # Calculate change percent
        previous_close = info.get('previousClose')
        change_percent = None
        if previous_close and previous_close > 0:
            change_percent = round(((current_price - previous_close) / previous_close) * 100, 2)
        
        # Handle timestamp conversion
        timestamp = ""
        if info.get('regularMarketTime'):
            try:
                # regularMarketTime can be int (unix timestamp) or datetime
                market_time = info.get('regularMarketTime')
                if isinstance(market_time, int):
                    timestamp = datetime.fromtimestamp(market_time).isoformat()
                else:
                    timestamp = market_time.isoformat()
            except:
                timestamp = datetime.now().isoformat()
        else:
            timestamp = datetime.now().isoformat()
        
        return StockPrice(
            symbol=symbol.upper(),
            price=round(float(current_price), 2),
            currency=info.get('currency', 'USD'),
            company_name=info.get('longName', symbol),
            change_percent=change_percent,
            previous_close=round(float(previous_close), 2) if previous_close else None,
            timestamp=timestamp
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching stock price: {str(e)}"
        )


@app.get("/api/stocks/magnificent7")
async def get_magnificent7():
    """
    Get current prices for the Magnificent 7 stocks.
    
    Returns:
        List of stock prices for AAPL, MSFT, GOOGL, AMZN, NVDA, META, TSLA
    """
    magnificent7_symbols = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA"]
    stocks = []
    
    for symbol in magnificent7_symbols:
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            # Get current price
            current_price = (
                info.get('currentPrice') or 
                info.get('regularMarketPrice') or 
                info.get('previousClose')
            )
            
            if current_price is None:
                continue
            
            # Calculate change percent
            previous_close = info.get('previousClose')
            change_percent = None
            if previous_close and previous_close > 0:
                change_percent = round(((current_price - previous_close) / previous_close) * 100, 2)
            
            # Handle timestamp conversion
            timestamp = ""
            if info.get('regularMarketTime'):
                try:
                    market_time = info.get('regularMarketTime')
                    if isinstance(market_time, int):
                        timestamp = datetime.fromtimestamp(market_time).isoformat()
                    else:
                        timestamp = market_time.isoformat()
                except:
                    timestamp = datetime.now().isoformat()
            else:
                timestamp = datetime.now().isoformat()
            
            stocks.append({
                "symbol": symbol,
                "price": round(float(current_price), 2),
                "currency": info.get('currency', 'USD'),
                "company_name": info.get('longName', symbol),
                "change_percent": change_percent,
                "previous_close": round(float(previous_close), 2) if previous_close else None,
                "timestamp": timestamp
            })
        
        except Exception as e:
            print(f"Error fetching {symbol}: {str(e)}")
            continue
    
    if not stocks:
        raise HTTPException(
            status_code=500,
            detail="Unable to fetch any stock data"
        )
    
    return {"stocks": stocks}


@app.get("/api/news/{symbol}", response_model=NewsResponse)
async def get_stock_news(symbol: str, limit: int = 10):
    """
    Get recent news articles for a specific stock symbol using Marketaux API.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'TSLA')
        limit: Maximum number of articles to return (default: 10, max: 50)
    
    Returns:
        NewsResponse with list of news articles
    """
    if not MARKETAUX_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="Marketaux API key not configured"
        )
    
    try:
        # Marketaux API endpoint for news
        url = "https://api.marketaux.com/v1/news/all"
        
        params = {
            "api_token": MARKETAUX_API_KEY,
            "symbols": symbol.upper(),
            "limit": min(limit, 50),  # Max 50 per request
            "language": "en"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params, timeout=10.0)
            
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Marketaux API error: {response.text}"
                )
            
            data = response.json()
            
            # Transform the response
            articles = []
            for item in data.get("data", []):
                articles.append(NewsArticle(
                    uuid=item.get("uuid", ""),
                    title=item.get("title", ""),
                    description=item.get("description", ""),
                    url=item.get("url", ""),
                    published_at=item.get("published_at", ""),
                    source=item.get("source", ""),
                    entities=[e.get("symbol", "") for e in item.get("entities", [])],
                    image_url=item.get("image_url")
                ))
            
            return NewsResponse(
                symbol=symbol.upper(),
                articles=articles,
                total_found=data.get("meta", {}).get("found", 0)
            )
    
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Request to Marketaux API timed out"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching news: {str(e)}"
        )
