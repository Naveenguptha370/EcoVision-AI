import { useEffect, useState } from 'react';
import { api } from '../lib/api';
import { formatCategory } from '../lib/formatters';
import type { RecyclingRule } from '../types';
import { Card, ErrorBanner, RecyclabilityBadge, Spinner } from '../components/ui/UiPrimitives';

export function EducationPage() {
  const [rules, setRules] = useState<RecyclingRule[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api
      .educationRules()
      .then(setRules)
      .catch((err) => setError(err instanceof Error ? err.message : 'Failed to load recycling guide.'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <Spinner label="Loading recycling education guide..." />;
  if (error) return <ErrorBanner message={error} />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Recycling Education & Segregation Guide</h1>
        <p className="text-sm text-slate-600">Material-specific instructions, contamination notes, and environmental facts.</p>
      </div>

      <div className="grid gap-5 sm:grid-cols-2">
        {rules.map((rule) => (
          <Card key={rule.id} className="space-y-3">
            <div className="flex items-start justify-between gap-2">
              <h2 className="text-lg font-bold text-slate-900">{formatCategory(rule.category_key)}</h2>
              <RecyclabilityBadge status={rule.recyclability} />
            </div>
            <p className="text-xs font-medium uppercase tracking-wide text-slate-500">
              Region: {rule.region} · Suggested Bin: {rule.bin_color}
            </p>
            <p className="text-sm text-slate-700"><strong>How to dispose:</strong> {rule.instructions}</p>
            <p className="text-sm text-amber-800 bg-amber-50 rounded-xl p-3">
              <strong>Contamination note:</strong> {rule.contamination_warning}
            </p>
            <p className="text-xs text-slate-500 italic">{rule.environmental_fact}</p>
          </Card>
        ))}
      </div>
    </div>
  );
}
