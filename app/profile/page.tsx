"use client"

import Navbar from "@/components/navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function ProfilePage() {
  return (
    <main className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-2xl mx-auto px-4 py-8">
        <h1 className="text-4xl font-bold text-foreground mb-8">Profile</h1>

        <Card className="p-6 space-y-6">
          <div>
            <label className="block text-sm font-medium mb-2">Full Name</label>
            <Input defaultValue="John Doe" />
          </div>
          <div>
            <label className="block text-sm font-medium mb-2">Email</label>
            <Input type="email" defaultValue="john@example.com" />
          </div>
          <div>
            <label className="block text-sm font-medium mb-2">Phone</label>
            <Input defaultValue="+1 (555) 123-4567" />
          </div>
          <div>
            <label className="block text-sm font-medium mb-2">Medical History</label>
            <textarea
              className="w-full px-3 py-2 border rounded-md bg-background"
              rows={4}
              placeholder="Add your medical history..."
            />
          </div>
          <div className="flex gap-4">
            <Button className="bg-primary">Save Changes</Button>
            <Button variant="outline">Cancel</Button>
          </div>
        </Card>
      </div>
    </main>
  )
}
