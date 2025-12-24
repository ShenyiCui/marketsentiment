# Market Intelligence Hub 📈

A full-stack web application that provides real-time stock market data, news, and AI-powered insights for the Magnificent 7 tech stocks (AAPL, MSFT, GOOGL, AMZN, NVDA, META, TSLA).

![Market Intelligence Hub](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.9+-green.svg)
![Next.js](https://img.shields.io/badge/Next.js-16.1-black.svg)

## ✨ Features

- 📊 **Real-time Stock Prices** - Live price updates for Magnificent 7 stocks with percentage changes
- 📰 **Market News** - Latest news articles with sentiment analysis
- 🤖 **AI Chat Assistant** - Ask questions about stocks and get intelligent responses powered by OpenAI
- 🔄 **Auto-refresh** - Stock prices update every 30 seconds, news every 5 minutes
- 🎨 **Modern UI** - Beautiful dark theme with responsive design

## 🏗️ Tech Stack

### Backend

- **FastAPI** - Modern Python web framework
- **OpenAI API** - AI-powered chat responses
- **Yahoo Finance (yfinance)** - Real-time stock data
- **Marketaux API** - News articles with sentiment analysis
- **python-dotenv** - Environment variable management

### Frontend

- **Next.js 16** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **TanStack Query** - Data fetching and caching
- **Tailwind CSS** - Utility-first styling

## 📋 Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- pnpm (or npm/yarn)

## 🔑 API Keys Required

You'll need to obtain API keys from the following services:

### 1. OpenAI API Key

- Visit [OpenAI Platform](https://platform.openai.com/api-keys)
- Sign up or log in
- Click "Create new secret key"
- Copy the key (starts with `sk-proj-...`)

### 2. Marketaux API Key

- Visit [Marketaux](https://www.marketaux.com/)
- Sign up for a free account
- Navigate to your dashboard
- Copy your API token

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone git@github.com:ShenyiCui/marketsentiment.git
cd marketsentiment
```

### 2. Configure Environment Variables

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```properties
# OpenAI API Key (required for chat functionality)
OPENAI_API_KEY=sk-proj-your-openai-api-key-here

# Marketaux API Key (required for news)
MARKETAUX_API=your-marketaux-api-key-here

# Backend API URL (default: http://localhost:8000)
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Install Frontend Dependencies

```bash
cd ../frontend
pnpm install
# Or use: npm install
```

## 🏃 Running the Application

You need to run both the backend and frontend servers:

### Terminal 1 - Start Backend Server

```bash
cd backend
python -m uvicorn main:app --reload
```

The backend will run at `http://localhost:8000`

### Terminal 2 - Start Frontend Server

```bash
cd frontend
pnpm dev
# Or use: npm run dev
```

The frontend will run at `http://localhost:3000`

### Access the Application

Open your browser and navigate to:

```
http://localhost:3000
```

## 📚 API Endpoints

### Stock Endpoints

- `GET /api/stock/{symbol}` - Get current price for a specific stock
- `GET /api/stocks/magnificent7` - Get prices for all Magnificent 7 stocks

### News Endpoint

- `GET /api/news/{symbol}` - Get latest news articles for a stock symbol

### Chat Endpoint

- `POST /chat` - Send messages to AI assistant
  ```json
  {
    "messages": [{ "role": "user", "content": "What's the price of AAPL?" }]
  }
  ```

### Health Check

- `GET /health` - Check backend server status

## 🏗️ Project Structure

```
marketsentiment/
├── backend/
│   ├── main.py              # FastAPI server & endpoints
│   ├── orchestrator.py      # OpenAI chat orchestration
│   ├── tools.py             # Tool functions for AI
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── app/
│   │   ├── components/
│   │   │   ├── ChatModule.tsx       # AI chat interface
│   │   │   ├── Magnificent7.tsx    # Stock price display
│   │   │   └── NewsModule.tsx      # News articles display
│   │   ├── layout.tsx       # Root layout
│   │   ├── page.tsx         # Home page
│   │   └── providers.tsx    # TanStack Query provider
│   ├── package.json         # Node dependencies
│   └── next.config.ts       # Next.js configuration
├── .env                     # Environment variables (DO NOT COMMIT)
├── .env.example             # Environment template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🛠️ Development

### Backend Development

The backend uses FastAPI with hot reload enabled. Any changes to Python files will automatically restart the server.

### Frontend Development

The frontend uses Next.js with Fast Refresh. Changes to React components will hot-reload in the browser.

## 🐛 Troubleshooting

### Backend Issues

**Error: "Incorrect API key provided"**

- Make sure your `OPENAI_API_KEY` is correctly set in `.env`
- Unset any conflicting environment variables: `unset OPENAI_API_KEY`
- Restart the backend server after changing `.env`

**Error: "Unable to fetch stock data"**

- Check your internet connection
- Yahoo Finance may be rate-limiting requests
- Try again in a few moments

### Frontend Issues

**Error: "Failed to fetch"**

- Make sure the backend server is running on `http://localhost:8000`
- Check `NEXT_PUBLIC_API_URL` in `.env` matches your backend URL
- Restart the frontend server after changing environment variables

**Error: "Failed to fetch news"**

- Verify your `MARKETAUX_API` key is correct in `.env`
- Free tier has rate limits - you may need to wait before trying again

## 📝 Environment Variables Reference

| Variable              | Description                | Required | Default                 |
| --------------------- | -------------------------- | -------- | ----------------------- |
| `OPENAI_API_KEY`      | OpenAI API key for chat    | Yes      | -                       |
| `MARKETAUX_API`       | Marketaux API key for news | Yes      | -                       |
| `NEXT_PUBLIC_API_URL` | Backend API URL            | No       | `http://localhost:8000` |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [OpenAI](https://openai.com/) for GPT models
- [Yahoo Finance](https://finance.yahoo.com/) for stock data
- [Marketaux](https://www.marketaux.com/) for news data
- [Next.js](https://nextjs.org/) for the amazing React framework
- [FastAPI](https://fastapi.tiangolo.com/) for the backend framework

---
