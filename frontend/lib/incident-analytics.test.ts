import { describe, expect, it } from "vitest";

import {
  buildServiceDependencies,
  filterIncidents,
  sortIncidentsByRisk,
  summarizeIncidentTrends
} from "./incident-analytics";
import type { DashboardSnapshot } from "../types/incident";

const snapshot: DashboardSnapshot = {
  healthScore: 82,
  activeIncidents: 2,
  criticalAlerts: 1,
  mttrMinutes: 41,
  severityDistribution: [
    { name: "Critical", value: 1 },
    { name: "High", value: 1 }
  ],
  trend: [
    { time: "00:00", anomalies: 4, errors: 12 },
    { time: "04:00", anomalies: 7, errors: 18 }
  ],
  services: [
    { name: "checkout-api", health: 61, anomalies: 28, status: "degraded" },
    { name: "payments", health: 74, anomalies: 16, status: "watch" }
  ],
  incidents: [
    {
      id: "inc-1001",
      title: "Checkout latency spike after cache rollout",
      severity: "critical",
      status: "investigating",
      service: "checkout-api",
      startedAt: "2026-06-22T04:48:00Z"
    },
    {
      id: "inc-1002",
      title: "Payment gateway error budget burn",
      severity: "high",
      status: "open",
      service: "payments",
      startedAt: "2026-06-22T06:10:00Z"
    }
  ]
};

describe("incident analytics", () => {
  it("filters incidents by text, severity, and status", () => {
    const result = filterIncidents(snapshot.incidents, "checkout", "critical", "investigating");

    expect(result).toHaveLength(1);
    expect(result[0].service).toBe("checkout-api");
  });

  it("sorts incidents by recruiter-visible operational risk", () => {
    const result = sortIncidentsByRisk(snapshot.incidents);

    expect(result[0].severity).toBe("critical");
  });

  it("summarizes trend analytics for dashboard cards", () => {
    const result = summarizeIncidentTrends(snapshot);

    expect(result.totalAnomalies).toBeGreaterThan(0);
    expect(result.riskiestService).toBe("checkout-api");
  });

  it("builds service dependency graph nodes", () => {
    const result = buildServiceDependencies(snapshot.services);

    expect(result[0].dependencies).toContain("payments");
  });
});
