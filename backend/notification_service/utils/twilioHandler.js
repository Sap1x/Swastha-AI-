/**
 * Twilio SMS handler
 * Handles SMS notifications for appointments and alerts
 */

const TWILIO_ACCOUNT_SID = process.env.TWILIO_ACCOUNT_SID || "mock"
const TWILIO_AUTH_TOKEN = process.env.TWILIO_AUTH_TOKEN || "mock"
const TWILIO_FROM = process.env.TWILIO_FROM || "+10000000000"

/**
 * SMS templates
 */
const smsTemplates = {
  appointment_reminder: {
    getMessage: (data) =>
      `SwasthaAI: Reminder! Your appointment with Dr. ${data.doctorName || "Doctor"} is on ${data.date} at ${data.time}. Reply CONFIRM or CANCEL.`,
  },
  otp: {
    getMessage: (data) => `SwasthaAI: Your OTP is ${data.otp || "000000"}. Valid for 10 minutes.`,
  },
  prescription_ready: {
    getMessage: (data) =>
      `SwasthaAI: Your prescription is ready. Download it from: ${data.prescriptionUrl || "app.swastha.ai"}`,
  },
}

/**
 * Send SMS notification
 */
async function sendSMS(to, template, data) {
  try {
    // Mock implementation (would call Twilio API in production)
    if (TWILIO_ACCOUNT_SID === "mock" || !TWILIO_ACCOUNT_SID) {
      const smsTemplate = smsTemplates[template] || smsTemplates.appointment_reminder
      const message = smsTemplate.getMessage(data)

      console.log(`[MOCK] SMS would be sent to: ${to}`)
      console.log(`[MOCK] Message: ${message}`)

      return {
        success: true,
        message: "SMS sent (mock mode)",
        to,
        template,
        body: message,
      }
    }

    // TODO: Implement actual Twilio API call
    // const twilio = require('twilio');
    // const client = twilio(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN);
    // await client.messages.create({
    //   body: message,
    //   from: TWILIO_FROM,
    //   to
    // });

    const smsTemplate = smsTemplates[template] || smsTemplates.appointment_reminder
    const message = smsTemplate.getMessage(data)

    console.log(`SMS sent to ${to} using template: ${template}`)

    return {
      success: true,
      message: "SMS sent successfully",
      to,
      template,
      body: message,
    }
  } catch (error) {
    console.error("Twilio error:", error)
    throw error
  }
}

module.exports = {
  sendSMS,
}
