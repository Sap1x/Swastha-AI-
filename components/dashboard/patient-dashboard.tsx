"use client"

import { Card } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function PatientDashboard() {
  return (
    <div className="space-y-6">
      <div className="grid md:grid-cols-3 gap-4">
        <Card className="p-6">
          <div className="text-3xl font-bold text-primary mb-2">2</div>
          <p className="text-muted-foreground">Upcoming Appointments</p>
        </Card>
        <Card className="p-6">
          <div className="text-3xl font-bold text-accent mb-2">5</div>
          <p className="text-muted-foreground">Chat Messages</p>
        </Card>
        <Card className="p-6">
          <div className="text-3xl font-bold text-primary mb-2">1</div>
          <p className="text-muted-foreground">Pending Prescriptions</p>
        </Card>
      </div>

      <Card className="p-6">
        <h2 className="text-xl font-semibold mb-4">Quick Actions</h2>
        <div className="grid md:grid-cols-2 gap-4">
          <Button className="bg-primary">Analyze Symptoms</Button>
          <Button variant="outline">Message Doctor</Button>
          <Button variant="outline">Schedule Video Call</Button>
          <Button variant="outline">View Prescriptions</Button>
        </div>
      </Card>

      <Card className="p-6">
        <h2 className="text-xl font-semibold mb-4">Recent AI Analysis</h2>
        <p className="text-muted-foreground">No recent analysis. Start a new analysis to see results.</p>
      </Card>
    </div>
  )
}
