import Link from "next/link"
import { Navbar } from "@/components/Navbar"
import { Button } from "@/components/ui/button"
import { Card } from "@/components/ui/card"

export default function Home() {
  return (
    <>
      <Navbar />
      <main className="min-h-screen">
        {/* Hero Section */}
        <section className="px-4 py-20 bg-gradient-to-br from-primary/10 to-accent/10">
          <div className="max-w-6xl mx-auto text-center">
            <h1 className="text-4xl md:text-5xl font-bold text-balance mb-6">
              AI-Powered Healthcare at Your Fingertips
            </h1>
            <p className="text-lg text-foreground/70 text-balance mb-8 max-w-2xl mx-auto">
              Get instant AI symptom analysis, connect with qualified doctors, and manage your health all in one secure
              platform.
            </p>
            <div className="flex gap-4 justify-center flex-wrap">
              <Link href="/login">
                <Button size="lg">Get Started</Button>
              </Link>
              <Link href="#features">
                <Button size="lg" variant="outline">
                  Learn More
                </Button>
              </Link>
            </div>
          </div>
        </section>

        {/* Features Section */}
        <section id="features" className="px-4 py-20">
          <div className="max-w-6xl mx-auto">
            <h2 className="text-3xl font-bold text-center mb-12">Key Features</h2>
            <div className="grid md:grid-cols-3 gap-6">
              {[
                {
                  title: "AI Symptom Analysis",
                  description: "Advanced AI analyzes your symptoms and suggests appropriate specialists",
                  icon: "🔬",
                },
                {
                  title: "Real-time Consultations",
                  description: "Chat and video call with qualified doctors instantly",
                  icon: "💬",
                },
                {
                  title: "Secure & HIPAA-Compliant",
                  description: "Your health data is encrypted and protected",
                  icon: "🔒",
                },
                {
                  title: "Appointment Scheduling",
                  description: "Book appointments with doctors at your convenience",
                  icon: "📅",
                },
                {
                  title: "Digital Prescriptions",
                  description: "Receive prescriptions directly on your device",
                  icon: "💊",
                },
                {
                  title: "Health Notifications",
                  description: "Get reminders and updates about your consultations",
                  icon: "🔔",
                },
              ].map((feature, idx) => (
                <Card key={idx} className="p-6 hover:shadow-lg transition-shadow">
                  <div className="text-3xl mb-4">{feature.icon}</div>
                  <h3 className="font-semibold mb-2">{feature.title}</h3>
                  <p className="text-sm text-foreground/70">{feature.description}</p>
                </Card>
              ))}
            </div>
          </div>
        </section>

        {/* CTA Section */}
        <section className="px-4 py-20 bg-primary text-white">
          <div className="max-w-4xl mx-auto text-center">
            <h2 className="text-3xl font-bold mb-6">Ready to Transform Your Healthcare?</h2>
            <p className="text-lg opacity-90 mb-8">Join thousands of patients and doctors using SwasthaAI today</p>
            <Link href="/signup">
              <Button size="lg" variant="secondary">
                Start Your Journey
              </Button>
            </Link>
          </div>
        </section>
      </main>
    </>
  )
}
