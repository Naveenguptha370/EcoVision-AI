const BIN_ITEMS = [
  { color: 'Blue', dot: 'bg-blue-600', label: 'Paper, Cardboard & Clean Plastics' },
  { color: 'Green', dot: 'bg-emerald-600', label: 'Glass Bottles & Jars' },
  { color: 'Yellow', dot: 'bg-amber-400', label: 'Metal Cans & Tins' },
  { color: 'Brown', dot: 'bg-amber-800', label: 'Organic & Compostable Waste' },
  { color: 'Purple', dot: 'bg-purple-600', label: 'Electronic Waste Drop-Off' },
  { color: 'Black', dot: 'bg-slate-800', label: 'General / Non-Recyclable Waste' },
];

export function BinColorLegend() {
  return (
    <div className="eco-card p-5">
      <h3 className="mb-3 text-sm font-semibold text-slate-900">Suggested Bin Color Guide</h3>
      <ul className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3 text-xs text-slate-600">
        {BIN_ITEMS.map((item) => (
          <li key={item.color} className="flex items-center gap-2">
            <span className={`h-3 w-3 shrink-0 rounded-full ${item.dot}`} />
            <span>
              <strong className="text-slate-800">{item.color}:</strong> {item.label}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
