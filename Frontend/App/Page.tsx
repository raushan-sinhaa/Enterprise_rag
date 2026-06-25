"use client";

import { useState } from "react";
import API from "@/lib/api";

export default function ChatPage() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!question.trim()) return;

    const userMsg = { role: "user", content: question };
    setMessages((prev) => [...prev, userMsg]);

    setQuestion("");
    setLoading(true);

    try {
      const res = await API.post("/chat", {
        question: question,
      });

      const botMsg = {
        role: "assistant",
        content: res.data.answer,
        citations: res.data.citations,
      };

      setMessages((prev) => [...prev, botMsg]);
    } catch (err) {
      console.error(err);
    }

    setLoading(false);
  };

  return (
    <div className="flex h-screen bg-gray-100">

      {/* MAIN CHAT AREA */}
      <div className="flex flex-col flex-1 p-4">

        <div className="flex-1 overflow-y-auto space-y-4">
          {messages.map((msg, i) => (
            <div
              key={i}
              className={`p-3 rounded-lg max-w-xl ${
                msg.role === "user"
                  ? "bg-blue-500 text-white ml-auto"
                  : "bg-white shadow"
              }`}
            >
              {msg.content}
            </div>
          ))}
        </div>

        {/* INPUT BOX */}
        <div className="flex gap-2 mt-4">
          <input
            className="flex-1 p-2 border rounded"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask something..."
          />

          <button
            onClick={sendMessage}
            className="bg-black text-white px-4 py-2 rounded"
          >
            Send
          </button>
        </div>

      </div>
    </div>
  );
}

