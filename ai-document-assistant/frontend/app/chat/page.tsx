"use client";

import { useEffect, useRef, useState } from "react";

export default function Home() {
  const [messages, setMessages] = useState<string[]>([]);
  const [input, setInput] = useState("");

  const ws = useRef<WebSocket | null>(null);

  useEffect(() => {
    ws.current = new WebSocket("ws://localhost:8000/send");

    ws.current.onmessage = (event) => {
      setMessages((prev) => [...prev, "AI: " + event.data]);
    };

    return () => ws.current?.close();
  }, []);

  const sendMessage = (e: React.FormEvent) => {
    e.preventDefault();

    if (!input.trim()) return;

    // user message
    setMessages((prev) => [...prev, "You: " + input]);

    ws.current?.send(input);

    setInput("");
  };

  return (
    <div>
      <h1>Chat With RAG chatbot</h1>

      {/* messages */}
      <div>
        {messages.map((msg, i) => (
          <div key={i}>{msg}</div>
        ))}
      </div>

      {/* form */}
      <form onSubmit={sendMessage}>
        <textarea rows={10}
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />
        <br />
        <input type="submit" value="Send" />
      </form>
    </div>
  );
}