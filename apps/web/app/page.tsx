"use client"

import { useState } from "react"

export default function Home() {

  const [logs, setLogs] = useState<string[]>([])
  const [downloadLink, setDownloadLink] = useState("")

  const start = () => {

    setLogs([])

    const ws = new WebSocket("ws://localhost:8000/ws/run")

    ws.onopen = () => {
      ws.send("My AI generated project")
    }

    ws.onmessage = (event) => {

      const msg = event.data
      setLogs(prev => [...prev, msg])

      if (msg.includes("ZIP READY")) {
        const path = msg.split("ZIP READY: ")[1]
        setDownloadLink(path)
      }
    }
  }

  return (
    <div style={{
      padding: 40,
      background: "#0a0a0a",
      color: "white",
      minHeight: "100vh"
    }}>

      <h1>CodeGenesis Q — Export Engine</h1>

      <button onClick={start} style={{
        padding: 10,
        background: "#4f46e5",
        color: "white"
      }}>
        Generate & Export Project
      </button>

      {downloadLink && (
        <div style={{ marginTop: 20 }}>
          <h3>📦 Project Ready</h3>
          <p>{downloadLink}</p>
        </div>
      )}

      <div style={{
        marginTop: 30,
        border: "1px solid #333",
        padding: 20,
        height: 400,
        overflowY: "auto"
      }}>
        {logs.map((l, i) => (
          <p key={i}>{l}</p>
        ))}
      </div>

    </div>
  )
}
