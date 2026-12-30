import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { LandingPage } from '../pages/LandingPage';
import { formatCategory, formatPercent } from '../lib/formatters';

describe('formatters', () => {
  it('formats percent accurately', () => {
    expect(formatPercent(0.842)).toBe('84.2%');
  });

  it('formats snake_case categories', () => {
    expect(formatCategory('electronic_waste')).toBe('Electronic Waste');
  });
});

describe('LandingPage', () => {
  it('renders EcoVision AI hero heading and primary CTAs', () => {
    render(
      <MemoryRouter>
        <LandingPage />
      </MemoryRouter>,
    );
    expect(screen.getByText(/EcoVision AI — Classify Waste Smarter/i)).toBeInTheDocument();
    expect(screen.getByText(/Classify an Image/i)).toBeInTheDocument();
  });
});
