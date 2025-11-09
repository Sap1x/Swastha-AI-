"use client"

import Navbar from "@/components/navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function AppointmentPage() {
  return (
    <main className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-foreground mb-2">Book Appointment</h1>
          <p className="text-muted-foreground">Schedule a consultation with a doctor</p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Form Section */}
          <Card className="p-6">
            <h2 className="text-xl font-semibold mb-6">Appointment Details</h2>
            <form className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-2">Select Doctor</label>
                <Input placeholder="Search doctors..." />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">Select Date</label>
                <Input type="date" />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">Select Time</label>
                <Input type="time" />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">Consultation Type</label>
                <select className="w-full px-3 py-2 border rounded-md bg-background">
                  <option>Chat</option>
                  <option>Video Call</option>
                  <option>In-Person</option>
                </select>
              </div>
              <Button className="w-full bg-primary">Book Appointment</Button>
            </form>
          </Card>

          {/* Available Doctors */}
          <Card className="p-6">
            <h2 className="text-xl font-semibold mb-6">Available Doctors</h2>
            <div className="space-y-4">
              {doctorsMock.map((doctor) => (
                <div key={doctor.id} className="p-4 border rounded-lg hover:bg-accent/50 cursor-pointer">
                  <h3 className="font-semibold">{doctor.name}</h3>
                  <p className="text-sm text-muted-foreground">{doctor.specialty}</p>
                  <p className="text-xs text-muted-foreground mt-2">{doctor.availability} available</p>
                </div>
              ))}
            </div>
          </Card>
        </div>
      </div>
    </main>
  )
}

const doctorsMock = [
  { id: 1, name: "Dr. Raj Kumar", specialty: "General Practitioner", availability: "15 slots" },
  { id: 2, name: "Dr. Sarah Johnson", specialty: "Cardiologist", availability: "8 slots" },
  { id: 3, name: "Dr. Arun Patel", specialty: "Neurologist", availability: "12 slots" },
]
