import { useEffect, useRef } from 'react';

export interface OverlayBox {
  label: string;
  confidence: number;
  x1: number;
  y1: number;
  x2: number;
  y2: number;
}

interface Props {
  boxes: OverlayBox[];
  sourceWidth: number;
  sourceHeight: number;
}

export function BoundingBoxOverlay({ boxes, sourceWidth, sourceHeight }: Props) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    canvas.width = sourceWidth;
    canvas.height = sourceHeight;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    ctx.clearRect(0, 0, sourceWidth, sourceHeight);
    ctx.lineWidth = 3;
    ctx.font = 'bold 14px sans-serif';

    for (const box of boxes) {
      const w = box.x2 - box.x1;
      const h = box.y2 - box.y1;
      ctx.strokeStyle = '#22c55e';
      ctx.strokeRect(box.x1, box.y1, w, h);

      const text = `${box.label} (${Math.round(box.confidence * 100)}%)`;
      const tw = ctx.measureText(text).width + 12;
      ctx.fillStyle = '#16a34a';
      ctx.fillRect(box.x1, Math.max(0, box.y1 - 24), tw, 24);
      ctx.fillStyle = '#ffffff';
      ctx.fillText(text, box.x1 + 6, Math.max(16, box.y1 - 7));
    }
  }, [boxes, sourceWidth, sourceHeight]);

  return (
    <canvas
      ref={canvasRef}
      aria-label="Detected waste bounding boxes"
      className="pointer-events-none absolute inset-0 h-full w-full"
    />
  );
}
