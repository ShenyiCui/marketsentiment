"use client";

import { useQuery } from "@tanstack/react-query";

interface Stock {
  symbol: string;
  price: number;
  currency: string;
  company_name: string;
  change_percent: number | null;
  previous_close: number | null;
  timestamp: string;
}

export default function Magnificent7() {
  const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

  const {
    data: stocks = [],
    isLoading: loading,
    error,
    refetch,
  } = useQuery<Stock[]>({
    queryKey: ["magnificent7"],
    queryFn: async () => {
      const response = await fetch(`${API_URL}/api/stocks/magnificent7`);
      if (!response.ok) {
        throw new Error("Failed to fetch stock data");
      }
      const data = await response.json();
      return data.stocks;
    },
    refetchInterval: 30000, // Auto-refetch every 30 seconds
  });

  return (
    <section className="mb-12">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold">Magnificent 7 Stocks</h2>
        <button
          onClick={() => refetch()}
          className="px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg transition-colors flex items-center gap-2"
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

      {loading && (
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
          <p className="mt-4 text-gray-400">Loading stock data...</p>
        </div>
      )}

      {error && (
        <div className="bg-red-900/20 border border-red-500 rounded-lg p-4 text-red-300">
          <p className="font-semibold">Error loading stocks:</p>
          <p>{error instanceof Error ? error.message : String(error)}</p>
        </div>
      )}

      {!loading && !error && stocks.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {stocks.map((stock) => (
            <div
              key={stock.symbol}
              className="bg-gray-800/50 backdrop-blur-sm border border-gray-700 rounded-lg p-6 hover:border-gray-600 transition-all hover:shadow-lg hover:shadow-blue-500/10"
            >
              <div className="flex justify-between items-start mb-3">
                <div>
                  <h3 className="text-2xl font-bold text-blue-400">
                    {stock.symbol}
                  </h3>
                  <p className="text-sm text-gray-400 mt-1">
                    {stock.company_name}
                  </p>
                </div>
                {stock.change_percent !== null && (
                  <div
                    className={`flex items-center gap-1 px-2 py-1 rounded ${
                      stock.change_percent >= 0
                        ? "bg-green-900/30 text-green-400"
                        : "bg-red-900/30 text-red-400"
                    }`}
                  >
                    <svg
                      className={`w-4 h-4 ${
                        stock.change_percent >= 0 ? "rotate-0" : "rotate-180"
                      }`}
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M5 10l7-7m0 0l7 7m-7-7v18"
                      />
                    </svg>
                    <span className="text-sm font-semibold">
                      {stock.change_percent >= 0 ? "+" : ""}
                      {stock.change_percent.toFixed(2)}%
                    </span>
                  </div>
                )}
              </div>

              <div className="space-y-2">
                <div>
                  <p className="text-3xl font-bold">
                    ${stock.price.toFixed(2)}
                  </p>
                  <p className="text-xs text-gray-500">{stock.currency}</p>
                </div>

                {stock.previous_close !== null && (
                  <div className="text-sm text-gray-400">
                    <span>Prev Close: </span>
                    <span className="font-semibold">
                      ${stock.previous_close.toFixed(2)}
                    </span>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}

      <p className="text-center text-gray-500 text-sm mt-6">
        Auto-refreshes every 30 seconds • Last updated:{" "}
        {new Date().toLocaleTimeString()}
      </p>
    </section>
  );
}
