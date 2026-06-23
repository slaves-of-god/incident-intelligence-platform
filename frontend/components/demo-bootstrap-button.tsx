"use client";

import { PlayCircle } from "lucide-react";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Button } from "@/components/ui/button";
import { bootstrapDemo, getDemoAccessToken } from "@/lib/api";

export function DemoBootstrapButton() {
  const router = useRouter();
  const [isRunning, setIsRunning] = useState(false);
  const [message, setMessage] = useState<string | null>(null);

  async function runDemo() {
    setIsRunning(true);
    setMessage(null);
    try {
      const token = await getDemoAccessToken();
      const snapshot = await bootstrapDemo(token);
      setMessage(
        `${snapshot.acceptedLogs} logs, ${snapshot.analyzedEvents} analyzed, ${snapshot.createdIncidents} incidents`
      );
      router.refresh();
    } catch {
      setMessage("Demo bootstrap failed. Is the API running?");
    } finally {
      setIsRunning(false);
    }
  }

  return (
    <div className="flex flex-col items-start gap-2 sm:items-end">
      <Button onClick={runDemo} disabled={isRunning}>
        <PlayCircle size={16} />
        {isRunning ? "Running" : "Run Demo"}
      </Button>
      {message ? <div className="text-xs text-muted-foreground">{message}</div> : null}
    </div>
  );
}

