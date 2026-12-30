import { Link } from 'react-router-dom';
import { CheckCircle2, Circle } from 'lucide-react';
import { Card } from '../ui/UiPrimitives';

interface Props {
  hasAccount: boolean;
  hasClassifications: boolean;
}

export function GettingStartedChecklist({ hasAccount, hasClassifications }: Props) {
  const steps = [
    { done: hasAccount, label: 'Create an account to save history', to: '/register' },
    { done: hasClassifications, label: 'Classify your first waste image', to: '/detect' },
    { done: false, label: 'Review local recycling guidelines', to: '/education' },
  ];

  return (
    <Card className="space-y-3">
      <h3 className="text-sm font-semibold text-slate-900">Quick Start Checklist</h3>
      <ul className="space-y-2 text-sm">
        {steps.map((step) => (
          <li key={step.label} className="flex items-center gap-2">
            {step.done ? (
              <CheckCircle2 className="h-4 w-4 text-eco-600 shrink-0" />
            ) : (
              <Circle className="h-4 w-4 text-slate-300 shrink-0" />
            )}
            <Link to={step.to} className="text-slate-700 hover:text-eco-700 hover:underline">
              {step.label}
            </Link>
          </li>
        ))}
      </ul>
    </Card>
  );
}
