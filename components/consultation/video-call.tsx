"use client"

import { Button } from "@/components/ui/button"
import { Card } from "@/components/ui/card"

export default function VideoCall() {
  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      <Card className="p-6">
        <div className="grid md:grid-cols-2 gap-6">
          {/* Local Video */}
          <div className="bg-black rounded-lg aspect-video flex items-center justify-center">
            <div className="text-center">
              <div className="text-6xl mb-4">📹</div>
              <p className="text-white">Your Camera</p>
            </div>
          </div>

          {/* Remote Video */}
          <div className="bg-black rounded-lg aspect-video flex items-center justify-center">
            <div className="text-center">
              <div className="text-6xl mb-4">👨‍⚕️</div>
              <p className="text-white">Dr. Raj Kumar</p>
            </div>
          </div>
        </div>

        {/* Controls */}
        <div className="flex justify-center gap-4 mt-8">
          <Button variant="outline">Mute</Button>
          <Button variant="outline">Stop Video</Button>
          <Button variant="outline">Share Screen</Button>
          <Button className="bg-red-500 hover:bg-red-600">End Call</Button>
        </div>
      </Card>
    </div>
  )
}
