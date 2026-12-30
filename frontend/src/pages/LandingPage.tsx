import { Link } from 'react-router-dom';
import { ArrowRight, Camera, BarChart3, ShieldCheck, BookOpen, Upload, Leaf } from 'lucide-react';
import { Card } from '../components/ui/UiPrimitives';

const FEATURES = [
  {
    icon: Upload,
    title: 'AI Image Classification',
    description: 'Upload photos to identify waste across 10 material categories with confidence scores and uncertainty warnings.',
  },
  {
    icon: Camera,
    title: 'Real-Time Camera Detection',
    description: 'Use your webcam or mobile camera with pause/resume controls and instant disposal guidance.',
  },
  {
    icon: BarChart3,
    title: 'Real-Data Analytics',
    description: 'Track recyclable, conditional, and non-recyclable items over weekly and monthly trends.',
  },
  {
    icon: BookOpen,
    title: 'Recycling Education',
    description: 'Material-specific segregation tips, contamination warnings, and environmental facts.',
  },
  {
    icon: ShieldCheck,
    title: 'Role-Based Security',
    description: 'Secure PBKDF2 password hashing, JWT authentication, and RBAC-protected admin monitoring.',
  },
  {
    icon: Leaf,
    title: 'Transparent & Honest AI',
    description: 'Clearly separates material identity from recyclability and warns when predictions are uncertain.',
  },
];

export function LandingPage() {
  return (
    <div className="space-y-16">
      <section className="rounded-3xl bg-gradient-to-br from-eco-800 via-eco-700 to-emerald-600 px-6 py-16 text-white sm:px-12">
        <div className="max-w-3xl space-y-6">
          <span className="inline-flex items-center gap-2 rounded-full bg-white/15 px-3.5 py-1 text-xs font-semibold uppercase tracking-wide">
            <Leaf className="h-3.5 w-3.5" /> Smart Waste Management Platform
          </span>
          <h1 className="text-4xl font-extrabold tracking-tight sm:text-5xl">
            EcoVision AI — Classify Waste Smarter, Recycle Better
          </h1>
          <p className="text-lg text-emerald-50/95 leading-relaxed">
            Automatically identify waste materials, inspect recyclability caveats, and track your
            actual waste-sorting progress with a modern full-stack computer vision platform.
          </p>
          <div className="flex flex-wrap gap-3 pt-2">
            <Link
              to="/detect"
              className="inline-flex items-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-bold text-eco-800 hover:bg-emerald-50"
            >
              Classify an Image <ArrowRight className="h-4 w-4" />
            </Link>
            <Link
              to="/camera"
              className="inline-flex items-center gap-2 rounded-xl border border-white/40 bg-white/10 px-5 py-3 text-sm font-semibold text-white hover:bg-white/20"
            >
              <Camera className="h-4 w-4" /> Open Live Camera
            </Link>
          </div>
        </div>
      </section>

      <section className="space-y-6">
        <div className="max-w-2xl">
          <h2 className="text-2xl font-bold text-slate-900">Built for Real-World Segregation</h2>
          <p className="mt-1 text-slate-600">
            Designed for households, schools, recycling centers, and environmental organizations.
          </p>
        </div>
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {FEATURES.map(({ icon: Icon, title, description }) => (
            <Card key={title} className="space-y-3 hover:border-eco-200 transition">
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-eco-50 text-eco-700">
                <Icon className="h-5 w-5" />
              </div>
              <h3 className="text-base font-semibold text-slate-900">{title}</h3>
              <p className="text-sm text-slate-600 leading-relaxed">{description}</p>
            </Card>
          ))}
        </div>
      </section>
    </div>
  );
}
