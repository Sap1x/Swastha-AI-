"use client"

import Navbar from "@/components/navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"

export default function DoctorDashboardPage() {
  return (
    <main className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-foreground mb-2">Doctor Dashboard</h1>
          <p className="text-muted-foreground">Manage appointments and consultations</p>
        </div>

        <Tabs defaultValue="schedule" className="space-y-6">
          <TabsList>
            <TabsTrigger value="schedule">Schedule</TabsTrigger>
            <TabsTrigger value="patients">Patients</TabsTrigger>
            <TabsTrigger value="prescriptions">Prescriptions</TabsTrigger>
          </TabsList>

          <TabsContent value="schedule">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Today's Schedule</h2>
              <div className="space-y-4">
                {doctorScheduleMock.map((slot) => (
                  <div key={slot.id} className="p-4 border rounded-lg hover:bg-accent/50">
                    <div className="flex justify-between items-start">
                      <div>
                        <h3 className="font-semibold">{slot.patientName}</h3>
                        <p className="text-sm text-muted-foreground">{slot.time}</p>
                        <p className="text-sm text-muted-foreground">{slot.consultationType}</p>
                      </div>
                      <Button variant="outline" size="sm">
                        Start Consultation
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            </Card>
          </TabsContent>

          <TabsContent value="patients">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">My Patients</h2>
              <p className="text-muted-foreground">Patient list will appear here</p>
            </Card>
          </TabsContent>

          <TabsContent value="prescriptions">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Prescriptions</h2>
              <Button className="bg-primary">Create Prescription</Button>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </main>
  )
}

const doctorScheduleMock = [
  {
    id: 1,
    patientName: "John Doe",
    time: "9:00 AM",
    consultationType: "Chat Consultation",
  },
  {
    id: 2,
    patientName: "Emily Smith",
    time: "10:30 AM",
    consultationType: "Video Call",
  },
  {
    id: 3,
    patientName: "Michael Brown",
    time: "1:00 PM",
    consultationType: "Chat Consultation",
  },
]
