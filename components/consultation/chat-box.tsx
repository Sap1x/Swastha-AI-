"use client"

import { useState } from "react"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

interface Message {
  id: number
  sender: "user" | "doctor"
  text: string
  timestamp: string
}

export default function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([
    { id: 1, sender: "doctor", text: "Hello! How can I help you today?", timestamp: "2:30 PM" },
    { id: 2, sender: "user", text: "I have been experiencing headaches", timestamp: "2:31 PM" },
  ])
  const [inputValue, setInputValue] = useState("")

  const handleSendMessage = () => {
    if (inputValue.trim()) {
      const newMessage: Message = {
        id: messages.length + 1,
        sender: "user",
        text: inputValue,
        timestamp: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
      }
      setMessages([...messages, newMessage])
      setInputValue("")

      // Mock doctor response
      setTimeout(() => {
        setMessages((prev) => [
          ...prev,
          {
            id: prev.length + 1,
            sender: "doctor",
            text: "I see. Can you describe the intensity and duration of the headaches?",
            timestamp: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
          },
        ])
      }, 1000)
    }
  }

  return (
    <div className="w-full max-w-2xl mx-auto flex flex-col h-[calc(100vh-80px)]">
      <Card className="flex-1 flex flex-col m-4 overflow-hidden">
        {/* Header */}
        <div className="border-b border-border p-4">
          <h2 className="font-semibold text-lg">Dr. Raj Kumar</h2>
          <p className="text-sm text-muted-foreground">General Practitioner - Online</p>
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((msg) => (
            <div key={msg.id} className={`flex ${msg.sender === "user" ? "justify-end" : "justify-start"}`}>
              <div
                className={`max-w-xs px-4 py-2 rounded-lg ${msg.sender === "user" ? "bg-primary text-white" : "bg-accent text-foreground"}`}
              >
                <p className="text-sm">{msg.text}</p>
                <p className="text-xs opacity-70 mt-1">{msg.timestamp}</p>
              </div>
            </div>
          ))}
        </div>

        {/* Input */}
        <div className="border-t border-border p-4 flex gap-2">
          <Input
            placeholder="Type your message..."
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && handleSendMessage()}
          />
          <Button className="bg-primary" onClick={handleSendMessage}>
            Send
          </Button>
        </div>
      </Card>
    </div>
  )
}
