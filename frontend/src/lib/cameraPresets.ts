export type CameraQuality = 'sd' | 'hd';

export function buildCameraConstraints(
  facingMode: 'environment' | 'user' = 'environment',
  quality: CameraQuality = 'hd',
): MediaStreamConstraints {
  const dims =
    quality === 'hd' ? { width: { ideal: 1280 }, height: { ideal: 720 } } : { width: { ideal: 640 }, height: { ideal: 480 } };
  return {
    video: {
      facingMode: { ideal: facingMode },
      ...dims,
    },
    audio: false,
  };
}
