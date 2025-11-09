"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"
import { useRouter } from "next/navigation"

export function Navbar() {
  const router = useRouter()

  const handleLogout = () => {
    localStorage.removeItem("accessToken")
    localStorage.removeItem("userRole")
    router.push("/")
  }

  return (
    <nav className="bg-white shadow-sm border-b border-primary/10">
      <div className="max-w-6xl mx-auto px-4 py-4 flex justify-between items-center">
        <Link href="/" className="text-2xl font-bold text-primary">
          SwasthaAI
        </Link>

        <div className="flex gap-4 items-center">
          <Link href="/dashboard/patient" className="text-foreground hover:text-primary">
            Dashboard
          </Link>
          <Link href="/consult/chat" className="text-foreground hover:text-primary">
            Consult
          </Link>
          <Button variant="outline" onClick={handleLogout} size="sm">
            Logout
          </Button>
        </div>
      </div>
    </nav>
  )
}
