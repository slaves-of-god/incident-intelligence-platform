"use client";

import { Search } from "lucide-react";
import Link from "next/link";
import { useMemo, useState } from "react";

import { filterIncidents, sortIncidentsByRisk } from "@/lib/incident-analytics";
import type { DashboardSnapshot, Severity } from "@/types/incident";
import type { IncidentStatus } from "@/types/incident";

export function IncidentWorkbench({ incidents }: { incidents: DashboardSnapshot["incidents"] }) {
  const [query, setQuery] = useState("");
  const [severity, setSeverity] = useState<Severity | "all">("all");
  const [status, setStatus] = useState<IncidentStatus | "all">("all");
  const filtered = useMemo(
    () => sortIncidentsByRisk(filterIncidents(incidents, query, severity, status)),
    [incidents, query, severity, status]
  );

  return (
    <div className="space-y-3">
      <div className="grid gap-2 md:grid-cols-[1fr_150px_150px]">
        <label className="relative block">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" size={16} />
          <input
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            className="h-9 w-full rounded-md border border-border bg-background pl-9 pr-3 text-sm outline-none focus:ring-2 focus:ring-primary"
            placeholder="Search incidents"
          />
        </label>
        <select
          value={severity}
          onChange={(event) => setSeverity(event.target.value as Severity | "all")}
          className="h-9 rounded-md border border-border bg-background px-3 text-sm outline-none focus:ring-2 focus:ring-primary"
        >
          <option value="all">All severity</option>
          <option value="critical">Critical</option>
          <option value="high">High</option>
          <option value="medium">Medium</option>
          <option value="low">Low</option>
        </select>
        <select
          value={status}
          onChange={(event) => setStatus(event.target.value as IncidentStatus | "all")}
          className="h-9 rounded-md border border-border bg-background px-3 text-sm outline-none focus:ring-2 focus:ring-primary"
        >
          <option value="all">All status</option>
          <option value="open">Open</option>
          <option value="investigating">Investigating</option>
          <option value="mitigated">Mitigated</option>
          <option value="resolved">Resolved</option>
        </select>
      </div>
      {filtered.map((incident) => (
        <Link
          href={`/incidents/${incident.id}`}
          key={incident.id}
          className="block rounded-md border border-border p-3 transition-colors hover:bg-muted"
        >
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="font-medium">{incident.title}</h2>
            <span className="rounded-sm bg-muted px-2 py-1 text-xs uppercase">{incident.severity}</span>
          </div>
          <div className="mt-2 text-sm text-muted-foreground">
            {incident.service} - {incident.status} - {new Date(incident.startedAt).toLocaleString()}
          </div>
        </Link>
      ))}
      {filtered.length === 0 ? <div className="rounded-md border border-border p-4 text-sm text-muted-foreground">No incidents match the current filters.</div> : null}
    </div>
  );
}
