"use client"

import { useState } from "react"
import { Navbar } from "@/components/Navbar"
import { VideoCall } from "@/components/VideoCall"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function VideoConsultPage() {
  const [isCallActive, setIsCallActive] = useState(false)

  return (
    <>
      <Navbar />
      <main className="min-h-screen bg-background px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-3xl font-bold mb-8">Video Consultation</h1>

          {!isCallActive ? (
            <Card className="p-8 text-center">
              <h2 className="text-2xl font-semibold mb-4">Ready for a video consultation?</h2>
              <p className="text-foreground/70 mb-8">
                Connect with a doctor via video call for a detailed consultation.
              </p>
              <Button onClick={() => setIsCallActive(true)} size="lg">
                Start Video Call
              </Button>
            </Card>
          ) : (
            <>
              <VideoCall onEndCall={() => setIsCallActive(false)} />
            </>
          )}
        </div>
      </main>
    </>
  )
}
