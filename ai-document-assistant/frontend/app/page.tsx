"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
  
export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const router = useRouter();

  useEffect(() => {
    async function fetchData() {
      const res = await fetch("http://localhost:8000/home", {
        cache: "no-store",
      });
      const data = await res.json();
      console.log(data);
    }

    fetchData();
  }, []);

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://localhost:8000/upload", {
      method: "POST",
      body: formData,
    });

    router.push("/chat");

  };

  return (
    <div>
      <h3>Chat with RAG chatbot</h3>

      <form onSubmit={handleSubmit}>
        <input
          type="file"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          required
        />
        <br />
        <input type="submit" value="Send" />
      </form>
    </div>
  );
}