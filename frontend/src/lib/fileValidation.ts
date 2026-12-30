export const ALLOWED_IMAGE_MIME_TYPES = ['image/jpeg', 'image/png', 'image/webp'] as const;
export const DEFAULT_MAX_BYTES = 10 * 1024 * 1024;

export interface ValidationResult {
  valid: boolean;
  error?: string;
}

export function validateImageFile(
  file: Pick<File, 'type' | 'size'>,
  maxBytes: number = DEFAULT_MAX_BYTES,
): ValidationResult {
  if (!ALLOWED_IMAGE_MIME_TYPES.includes(file.type as (typeof ALLOWED_IMAGE_MIME_TYPES)[number])) {
    return {
      valid: false,
      error: 'Unsupported file type. Please upload a JPEG, PNG, or WebP image.',
    };
  }
  if (file.size === 0) {
    return { valid: false, error: 'Selected image file is empty.' };
  }
  if (file.size > maxBytes) {
    const mb = Math.round(maxBytes / (1024 * 1024));
    return { valid: false, error: `Image exceeds the ${mb} MB size limit.` };
  }
  return { valid: true };
}
