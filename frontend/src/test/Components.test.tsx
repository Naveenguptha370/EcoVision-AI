import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { validateImageFile } from '../lib/fileValidation';
import { StatCard } from '../components/ui/StatCard';
import { BinColorLegend } from '../components/waste/BinColorLegend';

describe('validateImageFile', () => {
  it('accepts valid JPEG files under size limit', () => {
    expect(validateImageFile({ type: 'image/jpeg', size: 1024 }).valid).toBe(true);
  });

  it('rejects unsupported MIME types', () => {
    const res = validateImageFile({ type: 'application/pdf', size: 500 });
    expect(res.valid).toBe(false);
  });

  it('rejects empty files', () => {
    expect(validateImageFile({ type: 'image/png', size: 0 }).valid).toBe(false);
  });
});

describe('StatCard', () => {
  it('renders label and value', () => {
    render(<StatCard label="Total Analyzed" value={42} subtitle="All sources" />);
    expect(screen.getByText('Total Analyzed')).toBeInTheDocument();
    expect(screen.getByText('42')).toBeInTheDocument();
  });
});

describe('BinColorLegend', () => {
  it('renders suggested bin color entries', () => {
    render(<BinColorLegend />);
    expect(screen.getByText(/Suggested Bin Color Guide/i)).toBeInTheDocument();
    expect(screen.getByText(/Blue:/i)).toBeInTheDocument();
  });
});
