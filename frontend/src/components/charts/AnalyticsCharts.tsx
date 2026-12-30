import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import type { CategoryCount, TimeSeriesPoint } from '../../types';
import { CHART_COLORS } from '../../lib/constants';
import { Card, EmptyState } from '../ui/UiPrimitives';

export function MaterialDistributionChart({ data }: { data: CategoryCount[] }) {
  return (
    <Card>
      <h3 className="mb-4 text-base font-semibold text-slate-900">Material Distribution</h3>
      {data.length === 0 ? (
        <EmptyState
          title="No classifications yet"
          description="Upload an image or capture a camera frame to populate real material distribution data."
        />
      ) : (
        <div className="h-72 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data} margin={{ top: 8, right: 12, left: -12, bottom: 24 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="display_name" angle={-20} textAnchor="end" interval={0} tick={{ fontSize: 11 }} />
              <YAxis allowDecimals={false} tick={{ fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="count" radius={[6, 6, 0, 0]}>
                {data.map((_, idx) => (
                  <Cell key={idx} fill={CHART_COLORS[idx % CHART_COLORS.length]} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </Card>
  );
}

export function TrendChart({ title, data }: { title: string; data: TimeSeriesPoint[] }) {
  return (
    <Card>
      <h3 className="mb-4 text-base font-semibold text-slate-900">{title}</h3>
      <div className="h-72 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 8, right: 12, left: -12, bottom: 8 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="period" tick={{ fontSize: 11 }} />
            <YAxis allowDecimals={false} tick={{ fontSize: 12 }} />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="recyclable" stroke="#16a34a" strokeWidth={2} name="Recyclable" />
            <Line type="monotone" dataKey="conditional" stroke="#d97706" strokeWidth={2} name="Conditional" />
            <Line type="monotone" dataKey="non_recyclable" stroke="#dc2626" strokeWidth={2} name="Non-Recyclable" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </Card>
  );
}
