import { useState } from 'react';
import { ThumbsUp, ThumbsDown } from 'lucide-react';
import { api } from '../../lib/api';

export function FeedbackButtons({ classificationId }: { classificationId: number }) {
  const [submitted, setSubmitted] = useState<'yes' | 'no' | null>(null);
  const [busy, setBusy] = useState(false);

  const send = async (isCorrect: boolean) => {
    setBusy(true);
    try {
      await api.submitFeedback(classificationId, { is_correct: isCorrect });
      setSubmitted(isCorrect ? 'yes' : 'no');
    } finally {
      setBusy(false);
    }
  };

  if (submitted) {
    return (
      <p className="text-xs font-medium text-eco-700">
        Thank you for your feedback! ({submitted === 'yes' ? 'Marked accurate' : 'Marked inaccurate'})
      </p>
    );
  }

  return (
    <div className="flex items-center gap-2 text-xs text-slate-600">
      <span>Was this prediction helpful?</span>
      <button
        type="button"
        disabled={busy}
        onClick={() => void send(true)}
        className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 hover:bg-emerald-50 hover:text-emerald-700"
      >
        <ThumbsUp className="h-3.5 w-3.5" /> Yes
      </button>
      <button
        type="button"
        disabled={busy}
        onClick={() => void send(false)}
        className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-1 hover:bg-rose-50 hover:text-rose-700"
      >
        <ThumbsDown className="h-3.5 w-3.5" /> No
      </button>
    </div>
  );
}
