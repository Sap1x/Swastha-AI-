"use client"

import { useRef, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

interface VideoCallProps {
  onEndCall: () => void
}

export function VideoCall({ onEndCall }: VideoCallProps) {
  const videoRef = useRef<HTMLVideoElement>(null)
  const remoteVideoRef = useRef<HTMLVideoElement>(null)

  useEffect(() => {
    // Request camera access
    navigator.mediaDevices
      .getUserMedia({ video: true, audio: true })
      .then((stream) => {
        if (videoRef.current) {
          videoRef.current.srcObject = stream
        }
      })
      .catch((err) => console.error("Camera access denied:", err))
  }, [])

  return (
    <div className="grid lg:grid-cols-2 gap-6">
      <Card className="p-6">
        <h3 className="font-semibold mb-4">Your Video</h3>
        <video ref={videoRef} autoPlay playsInline className="w-full bg-black rounded-lg" />
      </Card>

      <Card className="p-6">
        <h3 className="font-semibold mb-4">Doctor's Video</h3>
        <video ref={remoteVideoRef} autoPlay playsInline className="w-full bg-black rounded-lg" />
      </Card>

      <div className="lg:col-span-2 flex justify-center gap-4">
        <Button variant="outline">Mute Microphone</Button>
        <Button variant="outline">Turn Off Camera</Button>
        <Button variant="destructive" onClick={onEndCall}>
          End Call
        </Button>
      </div>
    </div>
  )
}
