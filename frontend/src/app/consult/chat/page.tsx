"use client"

import { useState } from "react"
import { Navbar } from "@/components/Navbar"
import { ChatBox } from "@/components/ChatBox"
import { AIResultCard } from "@/components/AIResultCard"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function ChatConsultPage() {
  const [symptoms, setSymptoms] = useState("")
  const [aiResult, setAiResult] = useState<any>(null)
  const [isLoading, setIsLoading] = useState(false)

  const handleAnalyzeSymptoms = async () => {
    if (!symptoms.trim()) return

    setIsLoading(true)
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_GATEWAY_URL}/ai/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ symptoms }),
      })

      if (response.ok) {
        const data = await response.json()
        setAiResult(data)
      }
    } catch (error) {
      console.error("Analysis failed:", error)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <>
      <Navbar />
      <main className="min-h-screen bg-background px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-3xl font-bold mb-8">AI Symptom Analysis & Chat</h1>

          <div className="grid lg:grid-cols-3 gap-6">
            {/* Symptom Input */}
            <div className="lg:col-span-2">
              <Card className="p-6 mb-6">
                <h2 className="text-xl font-semibold mb-4">Describe Your Symptoms</h2>
                <textarea
                  value={symptoms}
                  onChange={(e) => setSymptoms(e.target.value)}
                  placeholder="Describe your symptoms in detail..."
                  className="w-full p-3 border border-primary/20 rounded-lg mb-4 focus:outline-none focus:ring-2 focus:ring-primary"
                  rows={5}
                />
                <Button onClick={handleAnalyzeSymptoms} disabled={isLoading} className="w-full">
                  {isLoading ? "Analyzing..." : "Analyze Symptoms"}
                </Button>
              </Card>

              {/* AI Result */}
              {aiResult && <AIResultCard result={aiResult} />}

              {/* Chat Box */}
              <ChatBox />
            </div>

            {/* Sidebar */}
            <div>
              <Card className="p-6 sticky top-8">
                <h3 className="font-semibold mb-4">Consultation Tips</h3>
                <ul className="space-y-2 text-sm text-foreground/70">
                  <li>✓ Be as detailed as possible</li>
                  <li>✓ Mention duration of symptoms</li>
                  <li>✓ Include any medications</li>
                  <li>✓ List allergies if any</li>
                  <li>✓ AI results are recommendations only</li>
                </ul>
              </Card>
            </div>
          </div>
        </div>
      </main>
    </>
  )
}
