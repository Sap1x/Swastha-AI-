"use client"

import { useEffect, useState } from "react"
import { Navbar } from "@/components/Navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import Link from "next/link"

export default function DoctorDashboard() {
  const [stats, setStats] = useState({
    patients: 0,
    appointments: 0,
    consultations: 0,
  })

  useEffect(() => {
    // Mock data - would fetch from API
    setStats({
      patients: 48,
      appointments: 6,
      consultations: 12,
    })
  }, [])

  return (
    <>
      <Navbar />
      <main className="min-h-screen bg-background px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-3xl font-bold mb-8">Doctor Dashboard</h1>

          {/* Stats */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <Card className="p-6">
              <div className="text-4xl font-bold text-primary mb-2">{stats.patients}</div>
              <p className="text-foreground/70">Total Patients</p>
            </Card>
            <Card className="p-6">
              <div className="text-4xl font-bold text-accent mb-2">{stats.appointments}</div>
              <p className="text-foreground/70">Today's Appointments</p>
            </Card>
            <Card className="p-6">
              <div className="text-4xl font-bold text-success mb-2">{stats.consultations}</div>
              <p className="text-foreground/70">Pending Consultations</p>
            </Card>
          </div>

          {/* Quick Actions */}
          <div className="grid md:grid-cols-2 gap-6">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Actions</h2>
              <div className="space-y-3">
                <Link href="/consult/chat">
                  <Button className="w-full justify-start">View Patient Consultations</Button>
                </Link>
                <Link href="/appointment">
                  <Button className="w-full justify-start bg-transparent" variant="outline">
                    Manage Appointments
                  </Button>
                </Link>
                <Link href="/profile">
                  <Button className="w-full justify-start bg-transparent" variant="outline">
                    Update Profile
                  </Button>
                </Link>
              </div>
            </Card>

            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Today's Schedule</h2>
              <div className="space-y-2 text-sm">
                <p className="text-foreground/70">6 appointments scheduled</p>
                <p className="text-foreground/50">Next appointment in 2 hours</p>
              </div>
            </Card>
          </div>
        </div>
      </main>
    </>
  )
}
