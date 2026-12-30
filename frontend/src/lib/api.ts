import type {
  AdminOverview,
  AnalyticsSummary,
  ClassificationListResponse,
  ClassificationResult,
  RecyclingRule,
  TokenResponse,
  User,
} from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';
const TOKEN_KEY = 'ecovision_access_token';

export function getStoredToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setStoredToken(token: string | null): void {
  if (token) {
    localStorage.setItem(TOKEN_KEY, token);
  } else {
    localStorage.removeItem(TOKEN_KEY);
  }
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getStoredToken();
  const headers = new Headers(options.headers || {});
  if (token) {
    headers.set('Authorization', `Bearer ${token}`);
  }
  if (!(options.body instanceof FormData) && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!res.ok) {
    let message = `Request failed (${res.status})`;
    try {
      const data = await res.json();
      message = data?.detail || data?.error?.message || message;
    } catch {
      // ignore non-JSON body
    }
    throw new Error(message);
  }
  return res.json() as Promise<T>;
}

export const api = {
  health: () => request<{ status: string; model_loaded: boolean; model_status: string }>('/health'),
  register: (payload: { email: string; full_name: string; password: string; location?: string }) =>
    request<User>('/auth/register', { method: 'POST', body: JSON.stringify(payload) }),
  login: (payload: { email: string; password: string }) =>
    request<TokenResponse>('/auth/login', { method: 'POST', body: JSON.stringify(payload) }),
  me: () => request<User>('/users/me'),
  updateMe: (payload: { full_name?: string; location?: string }) =>
    request<User>('/users/me', { method: 'PATCH', body: JSON.stringify(payload) }),
  classifyImage: (file: File) => {
    const fd = new FormData();
    fd.append('file', file);
    return request<ClassificationResult>('/classifications/predict', { method: 'POST', body: fd });
  },
  classifyCameraFrame: (blob: Blob) => {
    const fd = new FormData();
    fd.append('file', blob, 'camera_frame.jpg');
    return request<ClassificationResult>('/classifications/camera', { method: 'POST', body: fd });
  },
  deleteClassification: (id: number) =>
    request<{ message: string }>(`/classifications/${id}`, { method: 'DELETE' }),
  submitFeedback: (
    id: number,
    payload: { is_correct: boolean; corrected_category?: string; comment?: string },
  ) => request(`/classifications/${id}/feedback`, { method: 'POST', body: JSON.stringify(payload) }),
  history: (params?: { category?: string; recyclability?: string; limit?: number; offset?: number }) => {
    const sp = new URLSearchParams();
    if (params?.category) sp.set('category', params.category);
    if (params?.recyclability) sp.set('recyclability', params.recyclability);
    if (params?.limit) sp.set('limit', String(params.limit));
    if (params?.offset) sp.set('offset', String(params.offset));
    const qs = sp.toString();
    return request<ClassificationListResponse>(`/history${qs ? `?${qs}` : ''}`);
  },
  analytics: () => request<AnalyticsSummary>('/analytics/summary'),
  educationRules: (category?: string, region?: string) => {
    const sp = new URLSearchParams();
    if (category) sp.set('category', category);
    if (region) sp.set('region', region);
    const qs = sp.toString();
    return request<RecyclingRule[]>(`/education/rules${qs ? `?${qs}` : ''}`);
  },
  modelInfo: () => request<Record<string, any>>('/model/info'),
  adminOverview: () => request<AdminOverview>('/admin/overview'),
  adminUsers: () => request<User[]>('/admin/users'),
  adminUpdateUser: (id: number, payload: { role?: 'user' | 'admin'; is_active?: boolean }) =>
    request<User>(`/admin/users/${id}`, { method: 'PATCH', body: JSON.stringify(payload) }),
};
