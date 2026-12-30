import { useEffect, useState } from 'react';
import { Download } from 'lucide-react';
import { api } from '../lib/api';
import { CATEGORY_LABELS } from '../lib/constants';
import { downloadFile, toCsv } from '../lib/exportHistory';
import { formatDate, formatPercent } from '../lib/formatters';
import type { ClassificationResult } from '../types';
import { Button, Card, EmptyState, ErrorBanner, RecyclabilityBadge, Spinner } from '../components/ui/UiPrimitives';

export function HistoryPage() {
  const [items, setItems] = useState<ClassificationResult[]>([]);
  const [total, setTotal] = useState(0);
  const [category, setCategory] = useState('');
  const [recyclability, setRecyclability] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    setLoading(true);
    api
      .history({
        category: category || undefined,
        recyclability: recyclability || undefined,
        limit: 50,
      })
      .then((res) => {
        setItems(res.items);
        setTotal(res.total);
      })
      .catch((err) => setError(err instanceof Error ? err.message : 'Failed to load history.'))
      .finally(() => setLoading(false));
  }, [category, recyclability]);

  const handleExportCsv = () => {
    downloadFile(toCsv(items), 'ecovision-history.csv', 'text/csv;charset=utf-8;');
  };

  const handleExportJson = () => {
    downloadFile(JSON.stringify(items, null, 2), 'ecovision-history.json', 'application/json');
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 dark:text-slate-100">Classification History</h1>
          <p className="text-sm text-slate-600 dark:text-slate-400">{total} stored record(s).</p>
        </div>
        <div className="flex flex-wrap gap-2">
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800 dark:text-slate-100"
          >
            <option value="">All Categories</option>
            {Object.entries(CATEGORY_LABELS).map(([k, v]) => (
              <option key={k} value={k}>{v}</option>
            ))}
          </select>
          <select
            value={recyclability}
            onChange={(e) => setRecyclability(e.target.value)}
            className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800 dark:text-slate-100"
          >
            <option value="">All Recyclability</option>
            <option value="recyclable">Recyclable</option>
            <option value="conditional">Conditional</option>
            <option value="non_recyclable">Non-Recyclable</option>
          </select>
          <Button variant="secondary" disabled={items.length === 0} onClick={handleExportCsv}>
            <Download className="h-4 w-4" /> CSV
          </Button>
          <Button variant="secondary" disabled={items.length === 0} onClick={handleExportJson}>
            <Download className="h-4 w-4" /> JSON
          </Button>
        </div>
      </div>

      {error && <ErrorBanner message={error} />}
      {loading ? (
        <Spinner />
      ) : items.length === 0 ? (
        <EmptyState title="No records match" description="Try adjusting your filters or classify a new waste image." />
      ) : (
        <Card className="overflow-x-auto p-0">
          <table className="w-full text-left text-sm">
            <thead className="border-b border-slate-200 bg-slate-50 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-4 py-3">File</th>
                <th className="px-4 py-3">Material</th>
                <th className="px-4 py-3">Recyclability</th>
                <th className="px-4 py-3">Confidence</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Date</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {items.map((item) => (
                <tr key={item.id}>
                  <td className="px-4 py-3 text-slate-700">{item.filename}</td>
                  <td className="px-4 py-3 font-medium text-slate-900">{item.display_name}</td>
                  <td className="px-4 py-3"><RecyclabilityBadge status={item.recyclability} /></td>
                  <td className="px-4 py-3 font-mono">{formatPercent(item.confidence)}</td>
                  <td className="px-4 py-3 text-xs">{item.is_uncertain ? 'Uncertain' : 'Confident'}</td>
                  <td className="px-4 py-3 text-slate-500">{formatDate(item.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </Card>
      )}
    </div>
  );
}
