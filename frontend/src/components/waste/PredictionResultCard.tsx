import { AlertTriangle, CheckCircle2, Info } from 'lucide-react';
import type { ClassificationResult } from '../../types';
import { formatPercent } from '../../lib/formatters';
import { Card, RecyclabilityBadge } from '../ui/UiPrimitives';

export function PredictionResultCard({ result }: { result: ClassificationResult }) {
  return (
    <Card className="space-y-5">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
            Predicted Material
          </p>
          <h3 className="mt-1 text-2xl font-bold text-slate-900">{result.display_name}</h3>
        </div>
        <RecyclabilityBadge status={result.recyclability} />
      </div>

      {!result.model_loaded && (
        <div className="flex items-start gap-2.5 rounded-xl border border-amber-300 bg-amber-50 p-3.5 text-sm text-amber-900">
          <Info className="mt-0.5 h-4 w-4 shrink-0" />
          <span>
            <strong>Demo Baseline Mode:</strong> No trained PyTorch checkpoint is loaded yet. Train
            and mount a model checkpoint for real ML predictions.
          </span>
        </div>
      )}

      {result.is_uncertain && result.uncertainty_reason && (
        <div className="flex items-start gap-2.5 rounded-xl border border-orange-200 bg-orange-50 p-3.5 text-sm text-orange-900">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
          <span>
            <strong>Uncertainty Warning:</strong> {result.uncertainty_reason}
          </span>
        </div>
      )}

      <div>
        <div className="mb-1 flex justify-between text-sm">
          <span className="font-medium text-slate-700">Confidence</span>
          <span className="font-semibold text-slate-900">{formatPercent(result.confidence)}</span>
        </div>
        <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-100">
          <div
            className={`h-full rounded-full transition-all ${result.is_uncertain ? 'bg-amber-500' : 'bg-eco-600'}`}
            style={{ width: `${Math.min(100, Math.round(result.confidence * 100))}%` }}
          />
        </div>
      </div>

      <p className="text-sm text-slate-600 leading-relaxed">{result.explanation}</p>

      <div className="grid gap-3 sm:grid-cols-2">
        <div className="rounded-xl bg-eco-50 p-4 text-sm">
          <div className="mb-1 flex items-center gap-1.5 font-semibold text-eco-800">
            <CheckCircle2 className="h-4 w-4" />
            Disposal Recommendation
          </div>
          <p className="text-eco-900/90">{result.disposal_tip}</p>
        </div>
        <div className="rounded-xl bg-slate-100 p-4 text-sm">
          <div className="mb-1 font-semibold text-slate-800">Contamination & Rules</div>
          <p className="text-slate-600">{result.contamination_note}</p>
        </div>
      </div>

      <div>
        <h4 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500">
          Top Predictions
        </h4>
        <div className="space-y-2">
          {result.top_predictions.map((tp) => (
            <div key={tp.category} className="flex items-center justify-between text-sm">
              <span className="font-medium text-slate-700">{tp.display_name}</span>
              <span className="font-mono text-slate-600">{formatPercent(tp.confidence)}</span>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}
