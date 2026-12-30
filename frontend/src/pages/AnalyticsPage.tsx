import { useEffect, useState } from 'react';
import { api } from '../lib/api';
import { formatPercent } from '../lib/formatters';
import type { AnalyticsSummary } from '../types';
import { Card, ErrorBanner, Spinner } from '../components/ui/UiPrimitives';
import { MaterialDistributionChart, TrendChart } from '../components/charts/AnalyticsCharts';

export function AnalyticsPage() {
  const [data, setData] = useState<AnalyticsSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api
      .analytics()
      .then(setData)
      .catch((err) => setError(err instanceof Error ? err.message : 'Failed to load analytics.'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <Spinner label="Aggregating analytics..." />;
  if (error || !data) return <ErrorBanner message={error || 'No analytics data available.'} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Analytics</h1>
        <p className="text-sm text-slate-600">Aggregated directly from real classifications stored in the database.</p>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        <Card>
          <p className="text-xs font-medium text-slate-500">Average Confidence</p>
          <p className="mt-1 text-2xl font-bold text-slate-900">{formatPercent(data.average_confidence)}</p>
        </Card>
        <Card>
          <p className="text-xs font-medium text-slate-500">Uncertain Predictions</p>
          <p className="mt-1 text-2xl font-bold text-amber-600">{data.uncertain_count}</p>
        </Card>
        <Card>
          <p className="text-xs font-medium text-slate-500">Total Analyzed</p>
          <p className="mt-1 text-2xl font-bold text-eco-700">{data.total_analyzed}</p>
        </Card>
      </div>

      <MaterialDistributionChart data={data.material_distribution} />
      <div className="grid gap-6 lg:grid-cols-2">
        <TrendChart title="Weekly Trend (Last 7 Days)" data={data.weekly_trend} />
        <TrendChart title="Monthly Trend (Last 6 Months)" data={data.monthly_trend} />
      </div>
    </div>
  );
}
