import { useEffect, useRef, useState } from 'react';
import { Camera, Pause, Play, VideoOff } from 'lucide-react';
import { api } from '../lib/api';
import type { ClassificationResult } from '../types';
import { Button, Card, ErrorBanner } from '../components/ui/UiPrimitives';
import { BoundingBoxOverlay, type OverlayBox } from '../components/waste/BoundingBoxOverlay';
import { PredictionResultCard } from '../components/waste/PredictionResultCard';

export function LiveCameraPage() {
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const streamRef = useRef<MediaStream | null>(null);

  const [active, setActive] = useState(false);
  const [paused, setPaused] = useState(false);
  const [capturing, setCapturing] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState<ClassificationResult | null>(null);
  const [boxes, setBoxes] = useState<OverlayBox[]>([]);

  const stopCamera = () => {
    streamRef.current?.getTracks().forEach((t) => t.stop());
    streamRef.current = null;
    if (videoRef.current) videoRef.current.srcObject = null;
    setActive(false);
    setPaused(false);
  };

  const startCamera = async () => {
    setError('');
    if (!navigator.mediaDevices?.getUserMedia) {
      setError('Camera API is not supported in this browser or requires HTTPS.');
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: { ideal: 'environment' } },
        audio: false,
      });
      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        await videoRef.current.play();
      }
      setActive(true);
      setPaused(false);
    } catch (err) {
      setError(
        err instanceof Error
          ? `Camera permission error: ${err.message}`
          : 'Unable to access camera. Please grant browser permission.',
      );
    }
  };

  const togglePause = () => {
    if (!videoRef.current) return;
    if (paused) {
      void videoRef.current.play();
      setPaused(false);
    } else {
      videoRef.current.pause();
      setPaused(true);
    }
  };

  const captureAndClassify = async () => {
    const video = videoRef.current;
    const canvas = canvasRef.current;
    if (!video || !canvas || !active) return;

    setCapturing(true);
    setError('');
    try {
      canvas.width = video.videoWidth || 640;
      canvas.height = video.videoHeight || 480;
      const ctx = canvas.getContext('2d');
      if (!ctx) throw new Error('Unable to acquire canvas context.');
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

      const blob = await new Promise<Blob | null>((resolve) =>
        canvas.toBlob(resolve, 'image/jpeg', 0.9),
      );
      if (!blob) throw new Error('Failed to capture frame.');
      const res = await api.classifyCameraFrame(blob);
      setResult(res);
      setBoxes([
        {
          label: res.display_name,
          confidence: res.confidence,
          x1: Math.round(canvas.width * 0.1),
          y1: Math.round(canvas.height * 0.1),
          x2: Math.round(canvas.width * 0.9),
          y2: Math.round(canvas.height * 0.9),
        },
      ]);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Frame classification failed.');
    } finally {
      setCapturing(false);
    }
  };

  useEffect(() => () => stopCamera(), []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Real-Time Camera Detection</h1>
        <p className="text-sm text-slate-600">Enable your camera, pause if needed, and capture frames to classify waste.</p>
      </div>

      {error && <ErrorBanner message={error} />}

      <div className="grid gap-6 lg:grid-cols-2">
        <Card className="space-y-4">
          <div className="relative overflow-hidden rounded-xl bg-slate-900 aspect-video flex items-center justify-center">
            <video ref={videoRef} playsInline muted className={`h-full w-full object-cover ${active ? '' : 'hidden'}`} />
            {active && <BoundingBoxOverlay boxes={boxes} sourceWidth={640} sourceHeight={480} />}
            {!active && (
              <div className="text-center text-slate-400">
                <Camera className="mx-auto mb-2 h-10 w-10" />
                <p className="text-sm">Camera is currently off</p>
              </div>
            )}
          </div>
          <canvas ref={canvasRef} className="hidden" />
          <div className="flex flex-wrap gap-2">
            {!active ? (
              <Button onClick={startCamera} className="flex-1">
                <Camera className="h-4 w-4" /> Enable Camera
              </Button>
            ) : (
              <>
                <Button onClick={captureAndClassify} disabled={capturing} className="flex-1">
                  <Camera className="h-4 w-4" /> {capturing ? 'Classifying...' : 'Capture & Classify'}
                </Button>
                <Button variant="secondary" onClick={togglePause}>
                  {paused ? <Play className="h-4 w-4" /> : <Pause className="h-4 w-4" />}
                  {paused ? 'Resume' : 'Pause'}
                </Button>
                <Button variant="danger" onClick={stopCamera}>
                  <VideoOff className="h-4 w-4" /> Stop
                </Button>
              </>
            )}
          </div>
        </Card>

        <div>
          {result ? (
            <PredictionResultCard result={result} />
          ) : (
            <Card className="flex h-full min-h-[260px] flex-col items-center justify-center text-center text-slate-500">
              <p className="text-sm font-medium text-slate-700">Live prediction output</p>
              <p className="mt-1 max-w-xs text-xs">
                Single-image classification is currently active. Bounding-box detection can be connected via a trained YOLO model.
              </p>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
