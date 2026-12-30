import { Cell, Legend, Pie, PieChart, ResponsiveContainer, Tooltip } from 'recharts';
import { Card, EmptyState } from '../ui/UiPrimitives';

interface Props {
  recyclable: number;
  conditional: number;
  nonRecyclable: number;
}

export function RecyclabilityPieChart({ recyclable, conditional, nonRecyclable }: Props) {
  const total = recyclable + conditional + nonRecyclable;
  const data = [
    { name: 'Recyclable', value: recyclable, color: '#16a34a' },
    { name: 'Conditional', value: conditional, color: '#d97706' },
    { name: 'Non-Recyclable', value: nonRecyclable, color: '#dc2626' },
  ].filter((d) => d.value > 0);

  return (
    <Card>
      <h3 className="mb-4 text-base font-semibold text-slate-900">Recyclability Split</h3>
      {total === 0 ? (
        <EmptyState
          title="No items classified"
          description="Recyclability distribution appears once real classifications are stored."
        />
      ) : (
        <div className="h-64 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie data={data} dataKey="value" nameKey="name" innerRadius={50} outerRadius={85}>
                {data.map((entry) => (
                  <Cell key={entry.name} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
      )}
    </Card>
  );
}
