import { useState, type ChangeEvent } from 'react';
import { UploadCloud, Sparkles } from 'lucide-react';
import { api } from '../lib/api';
import type { ClassificationResult } from '../types';
import { Button, Card, ErrorBanner, Spinner } from '../components/ui/UiPrimitives';
import { PredictionResultCard } from '../components/waste/PredictionResultCard';

export function DetectImagePage() {
  const [file, setFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [result, setResult] = useState<ClassificationResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    setError('');
    setResult(null);
    const chosen = e.target.files?.[0] || null;
    if (!chosen) return;
    if (!['image/jpeg', 'image/png', 'image/webp'].includes(chosen.type)) {
      setError('Please select a JPEG, PNG, or WebP image.');
      return;
    }
    setFile(chosen);
    setPreviewUrl(URL.createObjectURL(chosen));
  };

  const handleClassify = async () => {
    if (!file) return;
    setError('');
    setLoading(true);
    try {
      const res = await api.classifyImage(file);
      setResult(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Classification failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Waste Image Detection</h1>
        <p className="text-sm text-slate-600">Upload a clear photo of a single waste item for material classification.</p>
      </div>

      {error && <ErrorBanner message={error} />}

      <div className="grid gap-6 lg:grid-cols-2">
        <Card className="space-y-5">
          <label className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed border-slate-300 bg-slate-50 px-6 py-10 text-center hover:border-eco-500 transition">
            <UploadCloud className="mb-3 h-10 w-10 text-eco-600" />
            <span className="text-sm font-semibold text-slate-800">Click to select an image</span>
            <span className="mt-1 text-xs text-slate-500">JPEG, PNG, or WebP (max 10 MB)</span>
            <input type="file" accept="image/jpeg,image/png,image/webp" className="hidden" onChange={handleFileChange} />
          </label>

          {previewUrl && (
            <div className="overflow-hidden rounded-xl border border-slate-200 bg-slate-900/5">
              <img src={previewUrl} alt="Selected waste preview" className="max-h-72 w-full object-contain" />
            </div>
          )}

          <Button onClick={handleClassify} disabled={!file || loading} className="w-full">
            <Sparkles className="h-4 w-4" />
            {loading ? 'Analyzing...' : 'Classify Waste Item'}
          </Button>
        </Card>

        <div>
          {loading && <Spinner label="Running preprocessing and inference..." />}
          {!loading && result && <PredictionResultCard result={result} />}
          {!loading && !result && (
            <Card className="flex h-full min-h-[260px] flex-col items-center justify-center text-center text-slate-500">
              <p className="text-sm font-medium text-slate-700">Prediction results will appear here</p>
              <p className="mt-1 max-w-xs text-xs">
                EcoVision AI shows the material category, recyclability guidance, confidence meter, and uncertainty warnings.
              </p>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
