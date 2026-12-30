import { ChevronLeft, ChevronRight } from 'lucide-react';
import { Button } from './UiPrimitives';

interface PaginationBarProps {
  total: number;
  limit: number;
  offset: number;
  onChangeOffset: (nextOffset: number) => void;
}

export function PaginationBar({ total, limit, offset, onChangeOffset }: PaginationBarProps) {
  const page = Math.floor(offset / Math.max(limit, 1)) + 1;
  const totalPages = Math.max(1, Math.ceil(total / Math.max(limit, 1)));
  const hasPrev = offset > 0;
  const hasNext = offset + limit < total;

  return (
    <nav aria-label="Pagination" className="flex items-center justify-between gap-4 pt-2">
      <span className="text-xs text-slate-500">
        Page {page} of {totalPages} ({total} total)
      </span>
      <div className="flex gap-2">
        <Button
          variant="secondary"
          disabled={!hasPrev}
          onClick={() => onChangeOffset(Math.max(0, offset - limit))}
        >
          <ChevronLeft className="h-4 w-4" /> Previous
        </Button>
        <Button
          variant="secondary"
          disabled={!hasNext}
          onClick={() => onChangeOffset(offset + limit)}
        >
          Next <ChevronRight className="h-4 w-4" />
        </Button>
      </div>
    </nav>
  );
}
