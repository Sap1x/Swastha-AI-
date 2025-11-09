"use client"

import { useState } from "react"
import { Navbar } from "@/components/Navbar"
import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function AppointmentPage() {
  const [selectedDate, setSelectedDate] = useState("")
  const [selectedTime, setSelectedTime] = useState("")

  const handleBookAppointment = async () => {
    if (!selectedDate || !selectedTime) {
      alert("Please select date and time")
      return
    }

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_GATEWAY_URL}/appointments`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          date: selectedDate,
          time: selectedTime,
        }),
      })

      if (response.ok) {
        alert("Appointment booked successfully!")
      }
    } catch (error) {
      console.error("Booking failed:", error)
    }
  }

  return (
    <>
      <Navbar />
      <main className="min-h-screen bg-background px-4 py-8">
        <div className="max-w-2xl mx-auto">
          <h1 className="text-3xl font-bold mb-8">Book Appointment</h1>

          <Card className="p-6">
            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium mb-2">Select Date</label>
                <Input type="date" value={selectedDate} onChange={(e) => setSelectedDate(e.target.value)} />
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Select Time</label>
                <select
                  value={selectedTime}
                  onChange={(e) => setSelectedTime(e.target.value)}
                  className="w-full p-2 border border-primary/20 rounded-lg"
                >
                  <option value="">Choose a time</option>
                  {["09:00", "10:00", "11:00", "14:00", "15:00", "16:00"].map((time) => (
                    <option key={time} value={time}>
                      {time}
                    </option>
                  ))}
                </select>
              </div>

              <Button onClick={handleBookAppointment} className="w-full">
                Book Appointment
              </Button>
            </div>
          </Card>
        </div>
      </main>
    </>
  )
}
