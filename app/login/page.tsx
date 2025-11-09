"use client"
import Link from "next/link"
import { Card } from "@/components/ui/card"
import AuthForm from "@/components/auth/auth-form"

export default function LoginPage() {
  return (
    <div className="min-h-screen bg-background flex items-center justify-center px-4">
      <Card className="w-full max-w-md p-8 shadow-lg">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-foreground mb-2">SwasthaAI</h1>
          <p className="text-muted-foreground">Sign in to your account</p>
        </div>

        <AuthForm type="login" />

        <div className="mt-6 text-center">
          <p className="text-sm text-muted-foreground">
            Don't have an account?{" "}
            <Link href="/signup" className="text-primary hover:underline font-medium">
              Sign up
            </Link>
          </p>
        </div>
      </Card>
    </div>
  )
}
