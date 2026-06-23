"use client";

import { Download, FileText } from "lucide-react";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Button } from "@/components/ui/button";
import {
  createMarkdownReport,
  downloadPdfReport,
  getDemoAccessToken,
  updateIncidentStatus
} from "@/lib/api";
import type { IncidentStatus } from "@/types/incident";

const statuses: IncidentStatus[] = ["open", "investigating", "mitigated", "resolved"];

export function IncidentActions({ incidentId, status }: { incidentId: string; status: IncidentStatus }) {
  const router = useRouter();
  const [message, setMessage] = useState<string | null>(null);
  const [isBusy, setIsBusy] = useState(false);

  async function withToken(action: (token: string) => Promise<void>) {
    setIsBusy(true);
    setMessage(null);
    try {
      const token = await getDemoAccessToken();
      await action(token);
    } catch {
      setMessage("Action failed. Is the API running?");
    } finally {
      setIsBusy(false);
    }
  }

  function saveBlob(blob: Blob, filename: string) {
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = filename;
    anchor.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="flex flex-col gap-2 md:items-end">
      <div className="flex flex-wrap gap-2">
        <Button
          variant="secondary"
          disabled={isBusy}
          onClick={() =>
            withToken(async (token) => {
              const content = await createMarkdownReport(incidentId, token);
              saveBlob(new Blob([content], { type: "text/markdown" }), `incident-${incidentId}.md`);
              setMessage("Markdown report generated");
            })
          }
        >
          <FileText size={16} />
          Markdown
        </Button>
        <Button
          disabled={isBusy}
          onClick={() =>
            withToken(async (token) => {
              const content = await downloadPdfReport(incidentId, token);
              saveBlob(content, `incident-${incidentId}.pdf`);
              setMessage("PDF report downloaded");
            })
          }
        >
          <Download size={16} />
          PDF
        </Button>
        <select
          value={status}
          disabled={isBusy}
          onChange={(event) =>
            withToken(async (token) => {
              await updateIncidentStatus(incidentId, event.target.value as IncidentStatus, token);
              setMessage("Status updated");
              router.refresh();
            })
          }
          className="h-9 rounded-md border border-border bg-background px-3 text-sm outline-none focus:ring-2 focus:ring-primary"
        >
          {statuses.map((item) => (
            <option value={item} key={item}>
              {item}
            </option>
          ))}
        </select>
      </div>
      {message ? <div className="text-xs text-muted-foreground">{message}</div> : null}
    </div>
  );
}

