"""
Tool functions for the chat service.
These are callable by the LLM via function calling.
"""

import yfinance as yf
from datetime import datetime


def get_realtime_price(symbol: str) -> dict:
    """
    Get the current real-time price for a stock symbol using Yahoo Finance.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
    
    Returns:
        Dictionary with price information
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        # Get the current price (try multiple fields as Yahoo Finance API can vary)
        current_price = (
            info.get('currentPrice') or 
            info.get('regularMarketPrice') or 
            info.get('previousClose')
        )
        
        if current_price is None:
            return {
                "symbol": symbol,
                "error": "Unable to fetch price data",
                "timestamp": datetime.now().isoformat()
            }
        
        return {
            "symbol": symbol.upper(),
            "price": round(float(current_price), 2),
            "currency": info.get('currency', 'USD'),
            "company_name": info.get('longName', symbol),
            "market_cap": info.get('marketCap'),
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        return {
            "symbol": symbol,
            "error": f"Failed to fetch price: {str(e)}",
            "timestamp": datetime.now().isoformat()
        }


def get_news_by_stock(symbol: str, days: int = 3) -> dict:
    """
    Get recent news articles for a stock symbol.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
        days: Number of days to look back (default: 3)
    
    Returns:
        Dictionary with news articles
    """
    # Mock data - replace with actual news API call in production
    mock_news = {
        "AAPL": {
            "symbol": "AAPL",
            "articles": [
                {
                    "title": "Apple announces new product lineup",
                    "summary": "Apple unveils innovative features in latest release",
                    "date": "2025-12-23",
                    "sentiment": "positive"
                },
                {
                    "title": "Apple stock reaches new high",
                    "summary": "Investors bullish on Apple's future prospects",
                    "date": "2025-12-22",
                    "sentiment": "positive"
                }
            ],
            "days_requested": days
        },
        "GOOGL": {
            "symbol": "GOOGL",
            "articles": [
                {
                    "title": "Google AI advances in 2025",
                    "summary": "Google showcases breakthrough AI capabilities",
                    "date": "2025-12-23",
                    "sentiment": "positive"
                }
            ],
            "days_requested": days
        }
    }
    
    return mock_news.get(
        symbol.upper(),
        {"symbol": symbol, "articles": [], "days_requested": days}
    )


# Tool definitions for OpenAI function calling
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "get_realtime_price",
            "description": "Get the current real-time price for a stock symbol",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., 'AAPL', 'GOOGL')"
                    }
                },
                "required": ["symbol"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_news_by_stock",
            "description": "Get recent news articles for a stock symbol",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., 'AAPL', 'GOOGL')"
                    },
                    "days": {
                        "type": "integer",
                        "description": "Number of days to look back for news (default: 3)",
                        "default": 3
                    }
                },
                "required": ["symbol"]
            }
        }
    }
]


# Map function names to actual Python functions
TOOL_MAP = {
    "get_realtime_price": get_realtime_price,
    "get_news_by_stock": get_news_by_stock
}
