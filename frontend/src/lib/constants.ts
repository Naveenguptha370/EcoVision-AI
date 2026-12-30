export const CATEGORY_LABELS: Record<string, string> = {
  plastic: 'Plastic',
  paper: 'Paper',
  cardboard: 'Cardboard',
  glass: 'Glass',
  metal: 'Metal',
  organic_waste: 'Organic Waste',
  electronic_waste: 'Electronic Waste',
  general_waste: 'General Waste',
  other_recyclable: 'Other Recyclable',
  other_non_recyclable: 'Other Non-Recyclable',
};

export const RECYCLABILITY_STYLES: Record<string, { label: string; className: string }> = {
  recyclable: {
    label: 'Recyclable',
    className: 'bg-emerald-100 text-emerald-800 border-emerald-200',
  },
  conditional: {
    label: 'Conditional / Check Locally',
    className: 'bg-amber-100 text-amber-800 border-amber-200',
  },
  non_recyclable: {
    label: 'Non-Recyclable',
    className: 'bg-rose-100 text-rose-800 border-rose-200',
  },
};

export const CHART_COLORS = [
  '#16a34a',
  '#0284c7',
  '#d97706',
  '#7c3aed',
  '#0d9488',
  '#dc2626',
  '#4f46e5',
  '#64748b',
  '#ea580c',
  '#059669',
];
