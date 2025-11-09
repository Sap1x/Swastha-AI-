"use client"

import Navbar from "@/components/navbar"
import ChatBox from "@/components/consultation/chat-box"

export default function ChatPage() {
  return (
    <main className="min-h-screen bg-background flex flex-col">
      <Navbar />
      <div className="flex-1 flex">
        <ChatBox />
      </div>
    </main>
  )
}
