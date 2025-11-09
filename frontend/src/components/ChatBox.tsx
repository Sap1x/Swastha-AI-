"use client"

import { useState } from "react"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

interface Message {
  id: string
  sender: "user" | "doctor"
  text: string
  timestamp: Date
}

export function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([])
  const [inputValue, setInputValue] = useState("")

  const handleSendMessage = () => {
    if (!inputValue.trim()) return

    const newMessage: Message = {
      id: Date.now().toString(),
      sender: "user",
      text: inputValue,
      timestamp: new Date(),
    }

    setMessages((prev) => [...prev, newMessage])
    setInputValue("")

    // Simulate doctor response
    setTimeout(() => {
      const response: Message = {
        id: (Date.now() + 1).toString(),
        sender: "doctor",
        text: "Thank you for sharing that information. Let me review your case...",
        timestamp: new Date(),
      }
      setMessages((prev) => [...prev, response])
    }, 500)
  }

  return (
    <Card className="p-6">
      <h2 className="text-xl font-semibold mb-4">Live Chat with Doctor</h2>

      <div className="bg-background rounded-lg p-4 mb-4 h-64 overflow-y-auto border border-primary/10">
        {messages.length === 0 ? (
          <p className="text-center text-foreground/50 text-sm">No messages yet</p>
        ) : (
          <div className="space-y-3">
            {messages.map((msg) => (
              <div key={msg.id} className={`flex ${msg.sender === "user" ? "justify-end" : "justify-start"}`}>
                <div
                  className={`max-w-xs p-3 rounded-lg ${
                    msg.sender === "user" ? "bg-primary text-white" : "bg-background border border-primary/10"
                  }`}
                >
                  <p className="text-sm">{msg.text}</p>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="flex gap-2">
        <Input
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Type your message..."
          onKeyPress={(e) => e.key === "Enter" && handleSendMessage()}
        />
        <Button onClick={handleSendMessage}>Send</Button>
      </div>
    </Card>
  )
}
