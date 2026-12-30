import { describe, expect, it } from 'vitest';
import { toCsv } from '../lib/exportHistory';
import type { ClassificationResult } from '../types';

describe('toCsv', () => {
  it('escapes quotes and formats rows properly', () => {
    const sample: ClassificationResult[] = [
      {
        id: 1,
        filename: 'bottle "1".jpg',
        source: 'upload',
        predicted_category: 'plastic',
        display_name: 'Plastic',
        recyclability: 'conditional',
        bin_color: 'blue',
        confidence: 0.85,
        is_uncertain: false,
        explanation: 'Test',
        disposal_tip: 'Rinse',
        contamination_note: 'Dry',
        top_predictions: [],
        model_version: 'v1',
        model_loaded: false,
        image_width: 100,
        image_height: 100,
        inference_ms: 1.2,
        created_at: '2026-12-30T00:00:00Z',
      },
    ];
    const csv = toCsv(sample);
    expect(csv).toContain('predicted_category');
    expect(csv).toContain('"bottle ""1"".jpg"');
  });
});
