/**
 * Consultation Service - Real-time chat and WebRTC video calls
 * Uses Socket.io for WebSocket communication
 */

const express = require("express")
const http = require("http")
const socketIo = require("socket.io")
const cors = require("cors")
require("dotenv").config()
const logger = require("./utils/logger")

const app = express()
const server = http.createServer(app)
const io = socketIo(server, {
  cors: {
    origin: "*",
    methods: ["GET", "POST"],
  },
})

// Middleware
app.use(cors())
app.use(express.json())

// In-memory storage (would be Redis/PostgreSQL in production)
const activeSessions = new Map()
const chatMessages = new Map()

// ============================================
// SOCKET.IO EVENT HANDLERS
// ============================================

io.on("connection", (socket) => {
  logger.info(`Client connected: ${socket.id}`)

  // Chat events
  socket.on("chat:join", (data) => {
    const { sessionId, userId, userRole } = data

    if (!activeSessions.has(sessionId)) {
      activeSessions.set(sessionId, { participants: [] })
      chatMessages.set(sessionId, [])
    }

    const session = activeSessions.get(sessionId)
    session.participants.push({ socketId: socket.id, userId, userRole })
    socket.join(sessionId)

    io.to(sessionId).emit("chat:user-joined", {
      userId,
      userRole,
      timestamp: new Date().toISOString(),
    })

    logger.info(`User ${userId} joined session ${sessionId}`)
  })

  socket.on("message:send", (data) => {
    const { sessionId, message, userId } = data

    const msg = {
      id: `msg_${Date.now()}`,
      userId,
      message,
      timestamp: new Date().toISOString(),
    }

    if (chatMessages.has(sessionId)) {
      chatMessages.get(sessionId).push(msg)
    }

    io.to(sessionId).emit("message:receive", msg)
    logger.info(`Message in session ${sessionId}: ${message.substring(0, 50)}`)
  })

  // Video call events
  socket.on("call:init", (data) => {
    const { sessionId, fromUserId, toUserId } = data

    io.to(sessionId).emit("call:incoming", {
      fromUserId,
      toUserId,
      offer: data.offer,
      timestamp: new Date().toISOString(),
    })

    logger.info(`Call initiated from ${fromUserId} to ${toUserId}`)
  })

  socket.on("call:answer", (data) => {
    const { sessionId, toUserId } = data

    io.to(sessionId).emit("call:answered", {
      answer: data.answer,
      timestamp: new Date().toISOString(),
    })

    logger.info(`Call answered in session ${sessionId}`)
  })

  socket.on("ice:candidate", (data) => {
    const { sessionId, candidate } = data

    io.to(sessionId).emit("ice:candidate", {
      candidate,
      timestamp: new Date().toISOString(),
    })
  })

  socket.on("call:end", (data) => {
    const { sessionId } = data

    io.to(sessionId).emit("call:ended", {
      timestamp: new Date().toISOString(),
    })

    logger.info(`Call ended in session ${sessionId}`)
  })

  socket.on("disconnect", () => {
    logger.info(`Client disconnected: ${socket.id}`)
  })
})

// ============================================
// REST ENDPOINTS
// ============================================

app.get("/health", (req, res) => {
  res.json({ status: "ok", service: "consultation-service" })
})

app.get("/sessions/:sessionId/messages", (req, res) => {
  const { sessionId } = req.params
  const messages = chatMessages.get(sessionId) || []
  res.json({ sessionId, messages })
})

app.post("/sessions/:sessionId/prescription", (req, res) => {
  const { sessionId } = req.params
  const { prescription } = req.body

  logger.info(`Prescription uploaded for session ${sessionId}`)

  res.json({
    message: "Prescription uploaded",
    sessionId,
    prescription,
    url: `https://prescriptions.swastha.ai/${sessionId}/${Date.now()}.pdf`,
  })
})

app.get("/sessions/:sessionId", (req, res) => {
  const { sessionId } = req.params
  const session = activeSessions.get(sessionId)

  if (!session) {
    return res.status(404).json({ error: "Session not found" })
  }

  res.json({
    sessionId,
    participants: session.participants,
    messagesCount: (chatMessages.get(sessionId) || []).length,
  })
})

// ============================================
// SERVER START
// ============================================

const PORT = process.env.PORT || 3001

server.listen(PORT, () => {
  logger.info(`Consultation service running on port ${PORT}`)
})
