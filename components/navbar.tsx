"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"

export default function Navbar() {
  return (
    <nav className="bg-background border-b border-border sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
        <Link href="/" className="text-2xl font-bold text-primary">
          SwasthaAI
        </Link>

        <div className="flex items-center gap-6">
          <Link href="/dashboard/patient" className="text-foreground hover:text-primary transition-colors">
            Dashboard
          </Link>
          <Link href="/appointment" className="text-foreground hover:text-primary transition-colors">
            Appointments
          </Link>
          <Link href="/consult/chat" className="text-foreground hover:text-primary transition-colors">
            Chat
          </Link>
          <div className="flex gap-2">
            <Link href="/login">
              <Button variant="outline" size="sm">
                Sign In
              </Button>
            </Link>
            <Link href="/signup">
              <Button size="sm" className="bg-primary">
                Sign Up
              </Button>
            </Link>
          </div>
        </div>
      </div>
    </nav>
  )
}
