"use client"

import { useEffect, useState } from "react"
import { Navbar } from "@/components/Navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import Link from "next/link"

export default function PatientDashboard() {
  const [stats, setStats] = useState({
    consultations: 0,
    appointments: 0,
    prescriptions: 0,
  })

  useEffect(() => {
    // Mock data - would fetch from API
    setStats({
      consultations: 3,
      appointments: 2,
      prescriptions: 5,
    })
  }, [])

  return (
    <>
      <Navbar />
      <main className="min-h-screen bg-background px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-3xl font-bold mb-8">Patient Dashboard</h1>

          {/* Stats */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <Card className="p-6">
              <div className="text-4xl font-bold text-primary mb-2">{stats.consultations}</div>
              <p className="text-foreground/70">Total Consultations</p>
            </Card>
            <Card className="p-6">
              <div className="text-4xl font-bold text-accent mb-2">{stats.appointments}</div>
              <p className="text-foreground/70">Upcoming Appointments</p>
            </Card>
            <Card className="p-6">
              <div className="text-4xl font-bold text-success mb-2">{stats.prescriptions}</div>
              <p className="text-foreground/70">Active Prescriptions</p>
            </Card>
          </div>

          {/* Quick Actions */}
          <div className="grid md:grid-cols-2 gap-6">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Quick Actions</h2>
              <div className="space-y-3">
                <Link href="/consult/chat">
                  <Button className="w-full justify-start">Start AI Symptom Analysis</Button>
                </Link>
                <Link href="/appointment">
                  <Button className="w-full justify-start bg-transparent" variant="outline">
                    Book Appointment
                  </Button>
                </Link>
                <Link href="/profile">
                  <Button className="w-full justify-start bg-transparent" variant="outline">
                    View Profile
                  </Button>
                </Link>
              </div>
            </Card>

            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Recent Consultations</h2>
              <div className="space-y-2 text-sm">
                <p className="text-foreground/70">You have 3 recent consultations</p>
                <p className="text-foreground/50">Last consultation: 2 days ago</p>
              </div>
            </Card>
          </div>
        </div>
      </main>
    </>
  )
}
