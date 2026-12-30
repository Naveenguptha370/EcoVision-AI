import { Card } from '../components/ui/UiPrimitives';

export function AboutPage() {
  return (
    <div className="mx-auto max-w-4xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">About EcoVision AI</h1>
        <p className="text-sm text-slate-600">Project mission, architecture, and honest limitations.</p>
      </div>

      <Card className="space-y-3">
        <h2 className="text-lg font-semibold text-slate-900">Mission</h2>
        <p className="text-sm text-slate-600 leading-relaxed">
          EcoVision AI helps households, educational institutions, recycling centers, and environmental
          organizations improve waste segregation by combining computer vision with clear,
          uncertainty-aware recyclability guidance.
        </p>
      </Card>

      <Card className="space-y-3">
        <h2 className="text-lg font-semibold text-slate-900">Technology Stack</h2>
        <ul className="list-disc pl-5 text-sm text-slate-600 space-y-1">
          <li><strong>Machine Learning:</strong> PyTorch, torchvision (MobileNetV2 / EfficientNet-B0 / ResNet18), OpenCV, scikit-learn, Matplotlib.</li>
          <li><strong>Backend:</strong> FastAPI, SQLAlchemy (SQLite/PostgreSQL), Pydantic, JWT + PBKDF2 security.</li>
          <li><strong>Frontend:</strong> React 18, TypeScript, Vite, Tailwind CSS, Recharts, Lucide Icons.</li>
          <li><strong>DevOps:</strong> Docker, Docker Compose, GitHub Actions CI/CD, Pytest, Vitest.</li>
        </ul>
      </Card>

      <Card className="space-y-3">
        <h2 className="text-lg font-semibold text-slate-900">Limitations & Ethics</h2>
        <p className="text-sm text-slate-600 leading-relaxed">
          No computer vision model achieves perfect waste classification. Recyclability depends on
          local municipal rules, contamination (such as food grease), and composite packaging. Always
          follow local recycling guidelines when the system flags an uncertain or conditional item.
        </p>
      </Card>
    </div>
  );
}
