/**
 * Notification Service - Email, SMS, and push notifications
 * Uses SendGrid for email and Twilio for SMS
 */

const express = require("express")
const cors = require("cors")
require("dotenv").config()

const twilioHandler = require("./utils/twilioHandler")
const sendgridHandler = require("./utils/sendgridHandler")

const app = express()

// Middleware
app.use(cors())
app.use(express.json())

// In-memory notification store (would be database in production)
const notifications = {}

/**
 * Notification channels:
 * - email: SendGrid
 * - sms: Twilio
 * - push: Web/Mobile push (placeholder)
 */

// ============================================
// ENDPOINTS
// ============================================

app.get("/health", (req, res) => {
  res.json({ status: "ok", service: "notification-service" })
})

/**
 * Send notification
 * POST /send
 * Body: {
 *   to: "email@example.com" or "+1234567890",
 *   channel: "email" | "sms" | "push",
 *   template: "appointment_reminder" | "otp" | "prescription_ready",
 *   data: { ... template variables ... }
 * }
 */
app.post("/send", async (req, res) => {
  try {
    const { to, channel, template, data } = req.body

    if (!to || !channel || !template) {
      return res.status(400).json({ error: "Missing required fields" })
    }

    let result

    switch (channel) {
      case "email":
        result = await sendgridHandler.sendEmail(to, template, data)
        break
      case "sms":
        result = await twilioHandler.sendSMS(to, template, data)
        break
      case "push":
        result = { success: true, message: "Push notification queued" }
        break
      default:
        return res.status(400).json({ error: "Invalid channel" })
    }

    // Store notification
    const notificationId = `notif_${Date.now()}`
    notifications[notificationId] = {
      id: notificationId,
      to,
      channel,
      template,
      status: "sent",
      timestamp: new Date().toISOString(),
      result,
    }

    console.log(`[${new Date().toISOString()}] Notification sent: ${notificationId}`)

    res.json({
      success: true,
      notification_id: notificationId,
      ...result,
    })
  } catch (error) {
    console.error(`[${new Date().toISOString()}] Send notification error:`, error.message)
    res.status(500).json({ error: "Failed to send notification" })
  }
})

/**
 * Get notification by ID
 */
app.get("/notifications/:notificationId", (req, res) => {
  const { notificationId } = req.params
  const notification = notifications[notificationId]

  if (!notification) {
    return res.status(404).json({ error: "Notification not found" })
  }

  res.json(notification)
})

/**
 * Get all notifications for recipient
 */
app.get("/notifications", (req, res) => {
  const { to } = req.query

  if (!to) {
    return res.status(400).json({ error: "Missing recipient email/phone" })
  }

  const userNotifications = Object.values(notifications).filter((n) => n.to === to)

  res.json({
    recipient: to,
    count: userNotifications.length,
    notifications: userNotifications,
  })
})

/**
 * Mark notification as read
 */
app.put("/notifications/:notificationId/read", (req, res) => {
  const { notificationId } = req.params

  if (!notifications[notificationId]) {
    return res.status(404).json({ error: "Notification not found" })
  }

  notifications[notificationId].read = true
  notifications[notificationId].read_at = new Date().toISOString()

  res.json({ success: true, notification: notifications[notificationId] })
})

// ============================================
// SERVER START
// ============================================

const PORT = process.env.PORT || 3002

app.listen(PORT, () => {
  console.log(`[${new Date().toISOString()}] Notification service running on port ${PORT}`)
})
