"use client";

import Magnificent7 from "./components/Magnificent7";
import ChatModule from "./components/ChatModule";
// import NewsModule from "./components/NewsModule";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-white">
      {/* Header */}
      <header className="border-b border-gray-700 bg-gray-900/50 backdrop-blur-sm">
        <div className="container mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
            Market Intelligence Hub
          </h1>
          <p className="text-gray-400 mt-2">
            Real-time stock data and AI-powered market insights
          </p>
        </div>
      </header>

      <main className="container mx-auto px-4 py-8">
        {/* Hero Section */}
        <section className="mb-12 text-center">
          <h2 className="text-4xl font-bold mb-4">
            Welcome to Your Market Dashboard
          </h2>
          <p className="text-xl text-gray-300 max-w-2xl mx-auto">
            Track the Magnificent 7 tech giants and chat with our AI assistant
            for market insights
          </p>
        </section>

        {/* Magnificent 7 Stocks Module */}
        <Magnificent7 />

        {/* News Module */}
        {/* <NewsModule /> */}

        {/* Chat Module */}
        <ChatModule />
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-800 mt-16 py-8">
        <div className="container mx-auto px-4 text-center text-gray-500">
          <p>Market Intelligence Hub • Powered by OpenAI & Yahoo Finance</p>
        </div>
      </footer>
    </div>
  );
}
