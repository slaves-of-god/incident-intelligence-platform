import { ArrowLeft, Download, FileText } from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { getIncident } from "@/lib/api";

export default async function IncidentPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const incident = await getIncident(id);

  return (
    <main className="min-h-screen">
      <section className="border-b border-border bg-card">
        <div className="mx-auto flex max-w-5xl flex-col gap-4 px-5 py-5">
          <Button asChild variant="ghost" className="w-fit">
            <Link href="/dashboard">
              <ArrowLeft size={16} />
              Dashboard
            </Link>
          </Button>
          <div className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
            <div>
              <div className="text-sm uppercase text-muted-foreground">
                {incident.service} - {incident.severity} - {incident.status}
              </div>
              <h1 className="mt-1 text-2xl font-semibold">{incident.title}</h1>
            </div>
            <div className="flex gap-2">
              <Button variant="secondary">
                <FileText size={16} />
                Markdown
              </Button>
              <Button>
                <Download size={16} />
                PDF
              </Button>
            </div>
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-5xl gap-4 px-5 py-5 md:grid-cols-3">
        <Insight title="Executive Summary" text={incident.executiveSummary} />
        <Insight title="Root-Cause Hypothesis" text={incident.rootCauseHypothesis} />
        <Insight title="Suggested Remediation" text={incident.remediation} />
      </section>

      <section className="mx-auto max-w-5xl px-5 pb-8">
        <Card>
          <CardHeader>
            <CardTitle>Incident Timeline</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            {incident.timeline.map((item) => (
              <div key={`${item.time}-${item.event}`} className="grid gap-2 border-l-2 border-primary pl-4 md:grid-cols-[80px_1fr]">
                <div className="text-sm font-semibold">{item.time}</div>
                <div>
                  <div className="font-medium">{item.event}</div>
                  <div className="text-sm text-muted-foreground">{item.detail}</div>
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      </section>
    </main>
  );
}

function Insight({ title, text }: { title: string; text: string }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>
        <p className="text-sm leading-6 text-muted-foreground">{text}</p>
      </CardContent>
    </Card>
  );
}

