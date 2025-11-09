"use client"
import Navbar from "@/components/navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import PatientDashboard from "@/components/dashboard/patient-dashboard"

export default function PatientDashboardPage() {
  return (
    <main className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-foreground mb-2">Patient Dashboard</h1>
          <p className="text-muted-foreground">Manage your health and consultations</p>
        </div>

        <Tabs defaultValue="overview" className="space-y-6">
          <TabsList>
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="appointments">Appointments</TabsTrigger>
            <TabsTrigger value="symptoms">AI Analysis</TabsTrigger>
          </TabsList>

          <TabsContent value="overview">
            <PatientDashboard />
          </TabsContent>

          <TabsContent value="appointments">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">Your Appointments</h2>
              <div className="space-y-4">
                {appointmentsMock.map((apt) => (
                  <div key={apt.id} className="p-4 border rounded-lg hover:bg-accent/50">
                    <div className="flex justify-between items-start">
                      <div>
                        <h3 className="font-semibold">{apt.doctorName}</h3>
                        <p className="text-sm text-muted-foreground">
                          {apt.date} at {apt.time}
                        </p>
                        <p className="text-sm text-muted-foreground">{apt.specialty}</p>
                      </div>
                      <Button variant="outline" size="sm">
                        Join Call
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            </Card>
          </TabsContent>

          <TabsContent value="symptoms">
            <Card className="p-6">
              <h2 className="text-xl font-semibold mb-4">AI Symptom Analysis</h2>
              <p className="text-muted-foreground mb-6">Describe your symptoms for AI-powered analysis</p>
              <Button className="bg-primary">Start Analysis</Button>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </main>
  )
}

const appointmentsMock = [
  {
    id: 1,
    doctorName: "Dr. Raj Kumar",
    specialty: "General Practitioner",
    date: "Nov 12, 2025",
    time: "2:30 PM",
  },
  {
    id: 2,
    doctorName: "Dr. Sarah Johnson",
    specialty: "Cardiologist",
    date: "Nov 15, 2025",
    time: "10:00 AM",
  },
]
