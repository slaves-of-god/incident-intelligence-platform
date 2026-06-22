import { Activity, AlertTriangle, Clock, ShieldCheck } from "lucide-react";
import Link from "next/link";
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { getDashboardSnapshot } from "@/lib/api";

const severityColors: Record<string, string> = {
  Critical: "#dc2626",
  High: "#ea580c",
  Medium: "#d97706",
  Low: "#0f766e"
};

export default async function DashboardPage() {
  const snapshot = await getDashboardSnapshot();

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
          <div className="grid grid-cols-2 gap-2 text-sm md:grid-cols-4">
            <Metric icon={<ShieldCheck size={16} />} label="Health" value={`${snapshot.healthScore}%`} />
            <Metric icon={<AlertTriangle size={16} />} label="Incidents" value={snapshot.activeIncidents} />
            <Metric icon={<Activity size={16} />} label="Critical" value={snapshot.criticalAlerts} />
            <Metric icon={<Clock size={16} />} label="MTTR" value={`${snapshot.mttrMinutes}m`} />
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-4 px-5 py-5 lg:grid-cols-[1.6fr_1fr]">
        <Card>
          <CardHeader>
            <CardTitle>Anomaly and Error Trend</CardTitle>
          </CardHeader>
          <CardContent className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={snapshot.trend}>
                <CartesianGrid strokeDasharray="3 3" stroke="#d7dee8" />
                <XAxis dataKey="time" tickLine={false} axisLine={false} />
                <YAxis tickLine={false} axisLine={false} />
                <Tooltip />
                <Area type="monotone" dataKey="errors" stroke="#0f766e" fill="#99f6e4" />
                <Area type="monotone" dataKey="anomalies" stroke="#dc2626" fill="#fecaca" />
              </AreaChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Severity Distribution</CardTitle>
          </CardHeader>
          <CardContent className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={snapshot.severityDistribution}>
                <CartesianGrid strokeDasharray="3 3" stroke="#d7dee8" />
                <XAxis dataKey="name" tickLine={false} axisLine={false} />
                <YAxis tickLine={false} axisLine={false} />
                <Tooltip />
                <Bar dataKey="value" radius={[6, 6, 0, 0]}>
                  {snapshot.severityDistribution.map((entry) => (
                    <Cell key={entry.name} fill={severityColors[entry.name]} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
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
            {snapshot.incidents.map((incident) => (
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
          </CardContent>
        </Card>
      </section>
    </main>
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

