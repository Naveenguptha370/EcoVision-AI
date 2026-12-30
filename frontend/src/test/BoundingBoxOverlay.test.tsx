import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { BoundingBoxOverlay } from '../components/waste/BoundingBoxOverlay';

describe('BoundingBoxOverlay', () => {
  it('renders an accessible overlay canvas', () => {
    render(
      <BoundingBoxOverlay
        boxes={[{ label: 'Plastic', confidence: 0.88, x1: 10, y1: 10, x2: 100, y2: 100 }]}
        sourceWidth={640}
        sourceHeight={480}
      />,
    );
    expect(screen.getByLabelText(/Detected waste bounding boxes/i)).toBeInTheDocument();
  });
});
