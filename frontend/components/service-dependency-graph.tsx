import type { DashboardSnapshot } from "@/types/incident";
import { buildServiceDependencies } from "@/lib/incident-analytics";

function statusColor(status: string) {
  if (status === "degraded") {
    return "border-red-300 bg-red-50 text-red-900";
  }
  if (status === "watch") {
    return "border-amber-300 bg-amber-50 text-amber-900";
  }
  return "border-emerald-300 bg-emerald-50 text-emerald-900";
}

export function ServiceDependencyGraph({ services }: { services: DashboardSnapshot["services"] }) {
  const dependencies = buildServiceDependencies(services);

  return (
    <div className="grid gap-3 md:grid-cols-2">
      {dependencies.map((node) => (
        <div key={node.service} className={`rounded-lg border p-3 ${statusColor(node.status)}`}>
          <div className="flex items-center justify-between gap-3">
            <div className="font-medium">{node.service}</div>
            <div className="text-xs uppercase">{node.status}</div>
          </div>
          <div className="mt-1 text-xs">{node.health}% health</div>
          <div className="mt-3 flex flex-wrap gap-2">
            {node.dependencies.map((dependency) => (
              <span key={dependency} className="rounded-full border border-current px-2 py-1 text-xs">
                {dependency}
              </span>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}
