import { formatPercent } from '../../lib/formatters';

export function ConfidenceBadge({ confidence, uncertain = false }: { confidence: number; uncertain?: boolean }) {
  const cls =
    uncertain || confidence < 0.6
      ? 'bg-amber-100 text-amber-900 border-amber-200'
      : confidence >= 0.85
        ? 'bg-emerald-100 text-emerald-900 border-emerald-200'
        : 'bg-sky-100 text-sky-900 border-sky-200';

  return (
    <span className={`inline-flex items-center rounded-full border px-2.5 py-0.5 font-mono text-xs font-semibold ${cls}`}>
      {formatPercent(confidence)}
    </span>
  );
}
