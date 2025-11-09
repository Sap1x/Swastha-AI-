import Navbar from "@/components/navbar"
import { Button } from "@/components/ui/button"
import { Card } from "@/components/ui/card"
import Link from "next/link"

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-background to-background/50">
      <Navbar />

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 py-20">
        <div className="text-center space-y-6 mb-16">
          <h1 className="text-5xl font-bold text-foreground mb-4 text-balance">AI-Powered Healthcare Consultation</h1>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto text-pretty">
            Connect with doctors, analyze symptoms with AI, and manage your health appointments all in one place.
          </p>
          <div className="flex gap-4 justify-center pt-4">
            <Link href="/login">
              <Button size="lg" className="bg-primary hover:bg-primary/90">
                Get Started
              </Button>
            </Link>
            <Button size="lg" variant="outline">
              Learn More
            </Button>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-3 gap-6 mt-20">
          {features.map((feature) => (
            <Card key={feature.id} className="p-6 hover:shadow-lg transition-shadow">
              <div className="text-3xl mb-4">{feature.icon}</div>
              <h3 className="font-semibold text-lg mb-2">{feature.title}</h3>
              <p className="text-sm text-muted-foreground">{feature.description}</p>
            </Card>
          ))}
        </div>
      </section>
    </main>
  )
}

const features = [
  {
    id: 1,
    icon: "🤖",
    title: "AI Symptom Analysis",
    description: "Get instant insights by describing your symptoms to our AI-powered analyzer.",
  },
  {
    id: 2,
    icon: "💬",
    title: "Real-Time Chat",
    description: "Connect with qualified doctors through secure, encrypted messaging.",
  },
  {
    id: 3,
    icon: "📞",
    title: "Video Consultations",
    description: "Schedule and conduct face-to-face consultations with licensed physicians.",
  },
]
