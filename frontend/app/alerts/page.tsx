import { RequireAuth } from "@/components/RequireAuth";

export default function AlertsPage() {
  return (
    <RequireAuth>
      <div className="p-10 text-3xl font-bold">
        🔔 Your Alerts Page (Protected)
      </div>
    </RequireAuth>
  );
}