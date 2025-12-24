"use client";

import { useQuery } from "@tanstack/react-query";
import { useState } from "react";

interface NewsArticle {
  title: string;
  description: string;
  url: string;
  published_at: string;
  source: string;
  sentiment: string;
}

interface NewsResponse {
  symbol: string;
  articles: NewsArticle[];
}

const MAGNIFICENT_7 = [
  { symbol: "AAPL", name: "Apple" },
  { symbol: "MSFT", name: "Microsoft" },
  { symbol: "GOOGL", name: "Google" },
  { symbol: "AMZN", name: "Amazon" },
  { symbol: "NVDA", name: "NVIDIA" },
  { symbol: "META", name: "Meta" },
  { symbol: "TSLA", name: "Tesla" },
];

export default function NewsModule() {
  const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
  const [selectedStock, setSelectedStock] = useState(MAGNIFICENT_7[0].symbol);

  const { data, isLoading, error, refetch } = useQuery<NewsResponse>({
    queryKey: ["news", selectedStock],
    queryFn: async () => {
      const response = await fetch(`${API_URL}/api/news/${selectedStock}`);
      if (!response.ok) {
        throw new Error("Failed to fetch news");
      }
      return response.json();
    },
    refetchInterval: 300000, // Refresh every 5 minutes
  });

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment.toLowerCase()) {
      case "positive":
        return "text-green-400";
      case "negative":
        return "text-red-400";
      default:
        return "text-gray-400";
    }
  };

  const getSentimentBadge = (sentiment: string) => {
    switch (sentiment.toLowerCase()) {
      case "positive":
        return "bg-green-900/30 text-green-400 border-green-500/30";
      case "negative":
        return "bg-red-900/30 text-red-400 border-red-500/30";
      default:
        return "bg-gray-900/30 text-gray-400 border-gray-500/30";
    }
  };

  const formatDate = (dateString: string) => {
    try {
      const date = new Date(dateString);
      const now = new Date();
      const diffInHours = Math.floor(
        (now.getTime() - date.getTime()) / (1000 * 60 * 60)
      );

      if (diffInHours < 1) return "Just now";
      if (diffInHours < 24) return `${diffInHours}h ago`;
      if (diffInHours < 48) return "Yesterday";
      return date.toLocaleDateString();
    } catch {
      return dateString;
    }
  };

  return (
    <section className="mb-12">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold">Market News</h2>
        <button
          onClick={() => refetch()}
          className="px-4 py-2 bg-purple-600 hover:bg-purple-700 rounded-lg transition-colors flex items-center gap-2"
        >
          <svg
            className="w-4 h-4"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"
            />
          </svg>
          Refresh
        </button>
      </div>

      {/* Stock Selector */}
      <div className="mb-6 flex gap-2 flex-wrap">
        {MAGNIFICENT_7.map((stock) => (
          <button
            key={stock.symbol}
            onClick={() => setSelectedStock(stock.symbol)}
            className={`px-4 py-2 rounded-lg font-semibold transition-all ${
              selectedStock === stock.symbol
                ? "bg-purple-600 text-white shadow-lg shadow-purple-500/30"
                : "bg-gray-800/50 text-gray-300 hover:bg-gray-700/50 border border-gray-700"
            }`}
          >
            {stock.symbol}
          </button>
        ))}
      </div>

      {/* News Content */}
      <div className="bg-gray-800/50 backdrop-blur-sm border border-gray-700 rounded-lg overflow-hidden">
        {isLoading && (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-purple-500"></div>
            <p className="mt-4 text-gray-400">Loading news...</p>
          </div>
        )}

        {error && (
          <div className="p-6 text-center text-red-400">
            <p className="font-semibold">Error loading news</p>
            <p className="text-sm mt-2">
              {error instanceof Error ? error.message : "Failed to fetch news"}
            </p>
          </div>
        )}

        {!isLoading && !error && data && (
          <>
            {data.articles.length === 0 ? (
              <div className="p-12 text-center text-gray-400">
                <svg
                  className="w-16 h-16 mx-auto mb-4 text-gray-600"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M19 20H5a2 2 0 01-2-2V6a2 2 0 012-2h10a2 2 0 012 2v1m2 13a2 2 0 01-2-2V7m2 13a2 2 0 002-2V9a2 2 0 00-2-2h-2m-4-3H9M7 16h6M7 8h6v4H7V8z"
                  />
                </svg>
                <p className="text-lg">
                  No recent news available for {selectedStock}
                </p>
              </div>
            ) : (
              <div className="divide-y divide-gray-700">
                {data.articles.map((article, index) => (
                  <a
                    key={index}
                    href={article.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="block p-6 hover:bg-gray-700/30 transition-colors group"
                  >
                    <div className="flex items-start justify-between gap-4 mb-3">
                      <h3 className="text-lg font-semibold text-white group-hover:text-purple-400 transition-colors flex-1">
                        {article.title}
                      </h3>
                      <span
                        className={`px-3 py-1 rounded-full text-xs font-semibold border ${getSentimentBadge(
                          article.sentiment
                        )}`}
                      >
                        {article.sentiment}
                      </span>
                    </div>

                    <p className="text-gray-400 text-sm mb-4 line-clamp-2">
                      {article.description}
                    </p>

                    <div className="flex items-center justify-between text-xs text-gray-500">
                      <span className="font-semibold text-gray-400">
                        {article.source}
                      </span>
                      <span>{formatDate(article.published_at)}</span>
                    </div>

                    <div className="mt-3 flex items-center gap-2 text-purple-400 text-sm group-hover:text-purple-300">
                      <span>Read more</span>
                      <svg
                        className="w-4 h-4 group-hover:translate-x-1 transition-transform"
                        fill="none"
                        stroke="currentColor"
                        viewBox="0 0 24 24"
                      >
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M14 5l7 7m0 0l-7 7m7-7H3"
                        />
                      </svg>
                    </div>
                  </a>
                ))}
              </div>
            )}
          </>
        )}
      </div>

      <p className="text-center text-gray-500 text-sm mt-4">
        News updates every 5 minutes • Powered by Marketaux
      </p>
    </section>
  );
}
