import type { ClassificationResult } from '../types';

function csvCell(value: unknown): string {
  const str = String(value ?? '');
  return `"${str.replace(/"/g, '""')}"`;
}

export function toCsv(items: ClassificationResult[]): string {
  const headers = [
    'id',
    'filename',
    'source',
    'predicted_category',
    'recyclability',
    'confidence',
    'is_uncertain',
    'model_version',
    'created_at',
  ];
  const rows = items.map((item) =>
    [
      item.id,
      item.filename,
      item.source,
      item.predicted_category,
      item.recyclability,
      item.confidence,
      item.is_uncertain,
      item.model_version,
      item.created_at,
    ]
      .map(csvCell)
      .join(','),
  );
  return [headers.join(','), ...rows].join('\n');
}

export function downloadFile(content: string, filename: string, mimeType: string): void {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}
