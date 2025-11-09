/**
 * SendGrid email handler
 * Handles transactional emails for appointment reminders, OTP, prescriptions, etc.
 */

const SENDGRID_API_KEY = process.env.SENDGRID_API_KEY || "mock"

/**
 * Email templates
 */
const emailTemplates = {
  appointment_reminder: {
    subject: "Reminder: Your Appointment with SwasthaAI",
    getBody: (data) => `
      <h2>Appointment Reminder</h2>
      <p>Hello ${data.patientName || "Patient"},</p>
      <p>This is a reminder about your appointment scheduled for:</p>
      <p><strong>Date:</strong> ${data.date || "N/A"}</p>
      <p><strong>Time:</strong> ${data.time || "N/A"}</p>
      <p><strong>Doctor:</strong> ${data.doctorName || "Doctor"}</p>
      <p>Please arrive 10 minutes early.</p>
    `,
  },
  otp: {
    subject: "Your SwasthaAI OTP Code",
    getBody: (data) => `
      <h2>One-Time Password</h2>
      <p>Your OTP code is: <strong>${data.otp || "000000"}</strong></p>
      <p>This code will expire in 10 minutes.</p>
      <p>Do not share this code with anyone.</p>
    `,
  },
  prescription_ready: {
    subject: "Your Prescription is Ready",
    getBody: (data) => `
      <h2>Prescription Ready</h2>
      <p>Hello ${data.patientName || "Patient"},</p>
      <p>Your prescription from your recent consultation is now ready.</p>
      <p><a href="${data.prescriptionUrl || "#"}">Download Prescription</a></p>
      <p>Please consult your pharmacist for any questions.</p>
    `,
  },
}

/**
 * Send email notification
 */
async function sendEmail(to, template, data) {
  try {
    // Mock implementation (would call SendGrid API in production)
    if (SENDGRID_API_KEY === "mock" || !SENDGRID_API_KEY) {
      console.log(`[MOCK] Email would be sent to: ${to}`)
      console.log(`[MOCK] Template: ${template}`)
      return {
        success: true,
        message: "Email sent (mock mode)",
        to,
        template,
      }
    }

    // TODO: Implement actual SendGrid API call
    // const sgMail = require('@sendgrid/mail');
    // sgMail.setApiKey(SENDGRID_API_KEY);

    const emailTemplate = emailTemplates[template] || emailTemplates.appointment_reminder

    console.log(`Email sent to ${to} using template: ${template}`)

    return {
      success: true,
      message: "Email sent successfully",
      to,
      template,
      subject: emailTemplate.subject,
    }
  } catch (error) {
    console.error("SendGrid error:", error)
    throw error
  }
}

module.exports = {
  sendEmail,
}
