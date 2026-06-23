import { Activity, AlertTriangle, Clock, ShieldCheck } from "lucide-react";

import { AnomalyTrendChart, SeverityDistributionChart } from "@/components/dashboard-charts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { DemoBootstrapButton } from "@/components/demo-bootstrap-button";
import { IncidentWorkbench } from "@/components/incident-workbench";
import { ServiceDependencyGraph } from "@/components/service-dependency-graph";
import { summarizeIncidentTrends } from "@/lib/incident-analytics";
import { getDashboardSnapshot } from "@/lib/api";

export default async function DashboardPage() {
  const snapshot = await getDashboardSnapshot();
  const trendSummary = summarizeIncidentTrends(snapshot);

  return (
    <main className="min-h-screen">
      <section className="border-b border-border bg-card">
        <div className="mx-auto flex max-w-7xl flex-col gap-4 px-5 py-5 md:flex-row md:items-center md:justify-between">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.18em] text-muted-foreground">
              Production Observability
            </p>
            <h1 className="mt-1 text-2xl font-semibold">Incident Intelligence Platform</h1>
          </div>
          <div className="flex flex-col gap-3 md:items-end">
            <div className="grid grid-cols-2 gap-2 text-sm md:grid-cols-4">
              <Metric icon={<ShieldCheck size={16} />} label="Health" value={`${snapshot.healthScore}%`} />
              <Metric icon={<AlertTriangle size={16} />} label="Incidents" value={snapshot.activeIncidents} />
              <Metric icon={<Activity size={16} />} label="Critical" value={snapshot.criticalAlerts} />
              <Metric icon={<Clock size={16} />} label="MTTR" value={`${snapshot.mttrMinutes}m`} />
            </div>
            <DemoBootstrapButton />
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-4 px-5 py-5 lg:grid-cols-[1.6fr_1fr]">
        <Card>
          <CardHeader>
            <CardTitle>Anomaly and Error Trend</CardTitle>
          </CardHeader>
          <CardContent className="h-72">
            <AnomalyTrendChart data={snapshot.trend} />
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Severity Distribution</CardTitle>
          </CardHeader>
          <CardContent className="h-72">
            <SeverityDistributionChart data={snapshot.severityDistribution} />
          </CardContent>
        </Card>
      </section>

      <section className="mx-auto grid max-w-7xl gap-4 px-5 pb-5 lg:grid-cols-[1fr_1.4fr]">
        <Card>
          <CardHeader>
            <CardTitle>Incident Trend Analytics</CardTitle>
          </CardHeader>
          <CardContent className="grid gap-3 text-sm">
            <TrendMetric label="Anomalies" value={trendSummary.totalAnomalies} />
            <TrendMetric label="Errors" value={trendSummary.totalErrors} />
            <TrendMetric label="Critical Share" value={`${trendSummary.criticalShare}%`} />
            <TrendMetric label="Riskiest Service" value={trendSummary.riskiestService} />
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Service Dependency Graph</CardTitle>
          </CardHeader>
          <CardContent>
            <ServiceDependencyGraph services={snapshot.services} />
          </CardContent>
        </Card>
      </section>

      <section className="mx-auto grid max-w-7xl gap-4 px-5 pb-8 lg:grid-cols-[1fr_1.2fr]">
        <Card>
          <CardHeader>
            <CardTitle>Service Health</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {snapshot.services.map((service) => (
              <div key={service.name} className="rounded-md border border-border p-3">
                <div className="flex items-center justify-between gap-3">
                  <span className="font-medium">{service.name}</span>
                  <span className="text-xs uppercase text-muted-foreground">{service.status}</span>
                </div>
                <div className="mt-3 h-2 rounded-full bg-muted">
                  <div className="h-2 rounded-full bg-primary" style={{ width: `${service.health}%` }} />
                </div>
                <div className="mt-2 text-xs text-muted-foreground">
                  {service.health}% health, {service.anomalies} anomalies
                </div>
              </div>
            ))}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Correlated Incidents</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <IncidentWorkbench incidents={snapshot.incidents} />
          </CardContent>
        </Card>
      </section>
    </main>
  );
}

function TrendMetric({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="flex items-center justify-between rounded-md border border-border px-3 py-2">
      <span className="text-muted-foreground">{label}</span>
      <span className="font-semibold">{value}</span>
    </div>
  );
}

function Metric({
  icon,
  label,
  value
}: {
  icon: React.ReactNode;
  label: string;
  value: string | number;
}) {
  return (
    <div className="rounded-md border border-border bg-background px-3 py-2">
      <div className="flex items-center gap-2 text-muted-foreground">
        {icon}
        <span>{label}</span>
      </div>
      <div className="mt-1 text-xl font-semibold">{value}</div>
    </div>
  );
}
