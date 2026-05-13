export const metadata = {
  title: "CodeGenesis Q",
  description: "AI Multi-Agent Software Factory"
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body style={{ margin: 0, background: "#0a0a0a", color: "white" }}>
        {children}
      </body>
    </html>
  )
}
