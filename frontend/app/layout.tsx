import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Incident Intelligence Platform",
  description: "AI-powered observability and incident intelligence"
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

