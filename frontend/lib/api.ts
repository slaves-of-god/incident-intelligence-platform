import type {
  DashboardSnapshot,
  DemoBootstrapSnapshot,
  IncidentDetail,
  IncidentStatus
} from "@/types/incident";

export const baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

const demoEmail = process.env.NEXT_PUBLIC_DEMO_EMAIL ?? "admin@example.com";
const demoPassword = process.env.NEXT_PUBLIC_DEMO_PASSWORD ?? "admin123";

export async function getDashboardSnapshot(): Promise<DashboardSnapshot> {
  try {
    const token = await getDemoAccessToken();
    const response = await fetch(`${baseUrl}/dashboard/summary`, {
      cache: "no-store",
      headers: { Authorization: `Bearer ${token}` }
    });
    if (!response.ok) {
      return demoDashboardSnapshot;
    }
    return response.json();
  } catch {
    return demoDashboardSnapshot;
  }
}

export async function getIncident(id: string): Promise<IncidentDetail> {
  try {
    const token = await getDemoAccessToken();
    const response = await fetch(`${baseUrl}/incidents/${id}`, {
      cache: "no-store",
      headers: { Authorization: `Bearer ${token}` }
    });
    if (!response.ok) {
      return demoIncident;
    }
    return response.json();
  } catch {
    return demoIncident;
  }
}

export async function getDemoAccessToken(): Promise<string> {
  const response = await fetch(`${baseUrl}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email: demoEmail, password: demoPassword })
  });
  if (!response.ok) {
    throw new Error("Demo login failed");
  }
  const body = (await response.json()) as { access_token: string };
  return body.access_token;
}

export async function bootstrapDemo(token: string): Promise<DemoBootstrapSnapshot> {
  const response = await fetch(`${baseUrl}/demo/bootstrap`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!response.ok) {
    throw new Error("Demo bootstrap failed");
  }
  return response.json();
}

export async function updateIncidentStatus(
  id: string,
  status: IncidentStatus,
  token: string
): Promise<IncidentDetail> {
  const response = await fetch(`${baseUrl}/incidents/${id}/status`, {
    method: "PATCH",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ status })
  });
  if (!response.ok) {
    throw new Error("Incident status update failed");
  }
  return response.json();
}

export async function createMarkdownReport(id: string, token: string): Promise<string> {
  const response = await fetch(`${baseUrl}/incidents/${id}/reports/markdown`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!response.ok) {
    throw new Error("Markdown report generation failed");
  }
  const body = (await response.json()) as { content: string };
  return body.content;
}

export async function downloadPdfReport(id: string, token: string): Promise<Blob> {
  const response = await fetch(`${baseUrl}/incidents/${id}/reports/pdf`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!response.ok) {
    throw new Error("PDF report download failed");
  }
  return response.blob();
}

export const demoDashboardSnapshot: DashboardSnapshot = {
  healthScore: 82,
  activeIncidents: 7,
  criticalAlerts: 3,
  mttrMinutes: 41,
  severityDistribution: [
    { name: "Critical", value: 3 },
    { name: "High", value: 8 },
    { name: "Medium", value: 14 },
    { name: "Low", value: 18 }
  ],
  trend: [
    { time: "00:00", anomalies: 4, errors: 12 },
    { time: "04:00", anomalies: 7, errors: 18 },
    { time: "08:00", anomalies: 18, errors: 46 },
    { time: "12:00", anomalies: 11, errors: 30 },
    { time: "16:00", anomalies: 9, errors: 24 },
    { time: "20:00", anomalies: 5, errors: 16 }
  ],
  services: [
    { name: "checkout-api", health: 61, anomalies: 28, status: "degraded" },
    { name: "payments", health: 74, anomalies: 16, status: "watch" },
    { name: "identity", health: 94, anomalies: 2, status: "healthy" },
    { name: "search", health: 88, anomalies: 5, status: "healthy" }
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

export const demoIncident: IncidentDetail = {
  id: "inc-1001",
  title: "Checkout latency spike after cache rollout",
  severity: "critical",
  status: "investigating",
  service: "checkout-api",
  rootCauseHypothesis:
    "The anomaly cluster points to elevated Redis timeouts after a cache key migration increased cardinality and saturated connection pools.",
  remediation:
    "Rollback the key migration, raise the Redis connection pool limit, and add a canary guardrail for key cardinality.",
  executiveSummary:
    "Checkout conversion was at risk for 41 minutes due to latency regressions isolated to cache access paths.",
  confidenceScore: 0.91,
  category: "dependency",
  remediationRecommendations: [
    "Rollback the cache key migration and verify Redis timeout rates return to baseline.",
    "Increase Redis connection pool limits while monitoring saturation.",
    "Add canary guardrails for cache key cardinality before the next rollout."
  ],
  evidenceSummary: "Evidence includes anomaly detection, cluster formation, and mitigation activity.",
  timeline: [
    { time: "04:48", event: "Anomaly detected", detail: "p95 latency crossed 3.1x baseline" },
    { time: "04:54", event: "Cluster formed", detail: "167 related log events grouped by trace and service" },
    { time: "05:02", event: "Hypothesis generated", detail: "Cache rollout linked to timeout burst" },
    { time: "05:19", event: "Mitigation started", detail: "Rollback initiated for checkout-api revision 8f31c" }
  ]
};
