"use client"

import Navbar from "@/components/navbar"
import VideoCall from "@/components/consultation/video-call"

export default function VideoPage() {
  return (
    <main className="min-h-screen bg-background">
      <Navbar />
      <VideoCall />
    </main>
  )
}
