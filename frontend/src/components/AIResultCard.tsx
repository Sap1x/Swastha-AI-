"use client"

import { Card } from "@/components/ui/card"

interface AIResultProps {
  result: {
    symptoms: string
    predicted_conditions: string[]
    recommended_specialist: string
    confidence: number
    explanations: string[]
  }
}

export function AIResultCard({ result }: AIResultProps) {
  return (
    <Card className="p-6 border-accent/30 bg-accent/5 mb-6">
      <h2 className="text-xl font-semibold mb-4 text-accent">AI Analysis Results</h2>

      <div className="space-y-4">
        <div>
          <p className="text-sm font-medium text-foreground/70">Possible Conditions</p>
          <div className="flex flex-wrap gap-2 mt-2">
            {result.predicted_conditions.map((condition, idx) => (
              <span key={idx} className="bg-accent/20 text-accent px-3 py-1 rounded-full text-sm">
                {condition}
              </span>
            ))}
          </div>
        </div>

        <div>
          <p className="text-sm font-medium text-foreground/70">Recommended Specialist</p>
          <p className="font-semibold">{result.recommended_specialist}</p>
        </div>

        <div>
          <p className="text-sm font-medium text-foreground/70">Confidence Score</p>
          <div className="w-full bg-background rounded-full h-2 mt-2">
            <div
              className="bg-accent h-2 rounded-full"
              style={{ width: `${Math.min(result.confidence * 100, 100)}%` }}
            />
          </div>
          <p className="text-sm mt-1">{Math.round(result.confidence * 100)}%</p>
        </div>

        {result.explanations.length > 0 && (
          <div>
            <p className="text-sm font-medium text-foreground/70 mb-2">Explanations</p>
            <ul className="space-y-1">
              {result.explanations.map((exp, idx) => (
                <li key={idx} className="text-sm text-foreground/70">
                  • {exp}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </Card>
  )
}
