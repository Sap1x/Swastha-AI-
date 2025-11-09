import type React from "react"
import type { Metadata } from "next"
import { Geist } from "next/font/google"
import "./globals.css"

const geist = Geist({ subsets: ["latin"] })

export const metadata: Metadata = {
  title: "SwasthaAI – Healthcare Consultation",
  description: "AI-powered healthcare consultation platform with secure authentication and real-time consultations",
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={`${geist.className} bg-background text-foreground`}>
        <div className="min-h-screen">{children}</div>
      </body>
    </html>
  )
}
