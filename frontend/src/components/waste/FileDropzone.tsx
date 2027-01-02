import { useState, type DragEvent } from 'react';
import { UploadCloud } from 'lucide-react';

interface FileDropzoneProps {
  onFileSelected: (file: File) => void;
  accept?: string;
}

export function FileDropzone({
  onFileSelected,
  accept = 'image/jpeg,image/png,image/webp',
}: FileDropzoneProps) {
  const [dragging, setDragging] = useState(false);

  const handleDrop = (e: DragEvent<HTMLLabelElement>) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files?.[0];
    if (file) onFileSelected(file);
  };

  return (
    <label
      onDragOver={(e) => {
        e.preventDefault();
        setDragging(true);
      }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
      className={`flex cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed px-6 py-10 text-center transition ${
        dragging ? 'border-eco-600 bg-eco-50' : 'border-slate-300 bg-slate-50 hover:border-eco-500'
      }`}
    >
      <UploadCloud className="mb-3 h-10 w-10 text-eco-600" />
      <span className="text-sm font-semibold text-slate-800">
        Drag & drop a waste image here, or click to browse
      </span>
      <span className="mt-1 text-xs text-slate-500">JPEG, PNG, or WebP up to 10 MB</span>
      <input
        type="file"
        accept={accept}
        className="hidden"
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) onFileSelected(f);
        }}
      />
    </label>
  );
}
