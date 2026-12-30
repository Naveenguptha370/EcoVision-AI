import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Upload, Camera, CheckCircle2, AlertCircle, XCircle, Activity } from 'lucide-react';
import { api } from '../lib/api';
import { formatDate, formatPercent } from '../lib/formatters';
import type { AnalyticsSummary, ClassificationResult } from '../types';
import { Card, EmptyState, ErrorBanner, RecyclabilityBadge, Spinner } from '../components/ui/UiPrimitives';
import { MaterialDistributionChart } from '../components/charts/AnalyticsCharts';

export function DashboardPage() {
  const [summary, setSummary] = useState<AnalyticsSummary | null>(null);
  const [recent, setRecent] = useState<ClassificationResult[]>([]);
  const [modelInfo, setModelInfo] = useState<Record<string, any> | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([api.analytics(), api.history({ limit: 5 }), api.modelInfo()])
      .then(([s, h, m]) => {
        setSummary(s);
        setRecent(h.items);
        setModelInfo(m);
      })
      .catch((err) => setError(err instanceof Error ? err.message : 'Failed to load dashboard.'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <Spinner label="Loading dashboard metrics..." />;
  if (error) return <ErrorBanner message={error} />;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Dashboard</h1>
          <p className="text-sm text-slate-600">Live overview from stored classification records.</p>
        </div>
        <div className="flex gap-2">
          <Link to="/detect" className="inline-flex items-center gap-2 rounded-xl bg-eco-600 px-4 py-2 text-sm font-semibold text-white hover:bg-eco-700">
            <Upload className="h-4 w-4" /> Detect Image
          </Link>
          <Link to="/camera" className="inline-flex items-center gap-2 rounded-xl border border-slate-200 bg-white px-4 py-2 text-sm font-semibold text-slate-700 hover:bg-slate-50">
            <Camera className="h-4 w-4" /> Live Camera
          </Link>
        </div>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="flex items-center gap-4">
          <Activity className="h-8 w-8 text-sky-600" />
          <div>
            <p className="text-xs font-medium text-slate-500">Total Analyzed</p>
            <p className="text-2xl font-bold text-slate-900">{summary?.total_analyzed ?? 0}</p>
          </div>
        </Card>
        <Card className="flex items-center gap-4">
          <CheckCircle2 className="h-8 w-8 text-emerald-600" />
          <div>
            <p className="text-xs font-medium text-slate-500">Recyclable</p>
            <p className="text-2xl font-bold text-slate-900">{summary?.recyclable_count ?? 0}</p>
          </div>
        </Card>
        <Card className="flex items-center gap-4">
          <AlertCircle className="h-8 w-8 text-amber-500" />
          <div>
            <p className="text-xs font-medium text-slate-500">Conditional</p>
            <p className="text-2xl font-bold text-slate-900">{summary?.conditional_count ?? 0}</p>
          </div>
        </Card>
        <Card className="flex items-center gap-4">
          <XCircle className="h-8 w-8 text-rose-600" />
          <div>
            <p className="text-xs font-medium text-slate-500">Non-Recyclable</p>
            <p className="text-2xl font-bold text-slate-900">{summary?.non_recyclable_count ?? 0}</p>
          </div>
        </Card>
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <MaterialDistributionChart data={summary?.material_distribution ?? []} />
        </div>
        <Card className="space-y-3">
          <h3 className="text-base font-semibold text-slate-900">Model Status</h3>
          <p className="text-sm text-slate-600">
            Architecture: <strong className="font-mono">{modelInfo?.architecture ?? 'N/A'}</strong>
          </p>
          <p className="text-sm text-slate-600">
            Version: <strong className="font-mono">{modelInfo?.model_version ?? 'N/A'}</strong>
          </p>
          <p className="text-sm text-slate-600">
            Weights Loaded:{' '}
            <strong className={modelInfo?.model_loaded ? 'text-emerald-700' : 'text-amber-700'}>
              {modelInfo?.model_loaded ? 'Yes (Trained PyTorch)' : 'No (Baseline Demo Mode)'}
            </strong>
          </p>
          <p className="rounded-xl bg-slate-50 p-3 text-xs text-slate-500">
            {modelInfo?.metrics_note || 'Train a model checkpoint using the ml/ pipeline to generate verified evaluation metrics.'}
          </p>
        </Card>
      </div>

      <Card className="space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-base font-semibold text-slate-900">Recent Predictions</h3>
          <Link to="/history" className="text-sm font-semibold text-eco-700 hover:underline">View all</Link>
        </div>
        {recent.length === 0 ? (
          <EmptyState
            title="No predictions recorded yet"
            description="Classify your first waste item to see live history here."
            action={<Link to="/detect" className="text-sm font-semibold text-eco-700 hover:underline">Upload an image</Link>}
          />
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="border-b border-slate-200 text-xs uppercase text-slate-500">
                <tr>
                  <th className="py-2 pr-4">Material</th>
                  <th className="py-2 pr-4">Recyclability</th>
                  <th className="py-2 pr-4">Confidence</th>
                  <th className="py-2 pr-4">Source</th>
                  <th className="py-2">Date</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {recent.map((item) => (
                  <tr key={item.id}>
                    <td className="py-3 pr-4 font-medium text-slate-900">{item.display_name}</td>
                    <td className="py-3 pr-4"><RecyclabilityBadge status={item.recyclability} /></td>
                    <td className="py-3 pr-4 font-mono">{formatPercent(item.confidence)}</td>
                    <td className="py-3 pr-4 capitalize text-slate-600">{item.source}</td>
                    <td className="py-3 text-slate-500">{formatDate(item.created_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>
    </div>
  );
}
