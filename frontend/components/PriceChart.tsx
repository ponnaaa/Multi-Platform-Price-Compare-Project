"use client";

import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { HistoryPoint } from "@/lib/types";

export function PriceChart({ history }: { history: HistoryPoint[] }) {
  return (
    <section className="overflow-hidden border-2 border-line bg-white">
      <div className="border-b-2 border-line bg-ink px-5 py-4 text-3xl font-black uppercase text-white">
        Price History · Last 30 Days
      </div>
      <div className="h-[430px] p-5">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={history}>
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <Line type="monotone" dataKey="amazon" stroke="#ff9900" strokeWidth={3} dot={false} />
            <Line type="monotone" dataKey="flipkart" stroke="#2f6fff" strokeWidth={3} dot={false} />
            <Line type="monotone" dataKey="meesho" stroke="#ff3e9d" strokeWidth={3} dot={false} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
