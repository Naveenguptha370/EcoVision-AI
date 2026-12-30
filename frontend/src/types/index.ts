export type RecyclabilityStatus = 'recyclable' | 'non_recyclable' | 'conditional';

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: 'user' | 'admin';
  location?: string | null;
  is_active: boolean;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  expires_in_minutes: number;
}

export interface TopPrediction {
  category: string;
  display_name: string;
  confidence: number;
  recyclability: RecyclabilityStatus;
}

export interface ClassificationResult {
  id: number;
  filename: string;
  source: 'upload' | 'camera';
  predicted_category: string;
  display_name: string;
  recyclability: RecyclabilityStatus;
  bin_color: string;
  confidence: number;
  is_uncertain: boolean;
  uncertainty_reason?: string | null;
  explanation: string;
  disposal_tip: string;
  contamination_note: string;
  top_predictions: TopPrediction[];
  model_version: string;
  model_loaded: boolean;
  image_width: number;
  image_height: number;
  inference_ms: number;
  created_at: string;
}

export interface ClassificationListResponse {
  items: ClassificationResult[];
  total: number;
  limit: number;
  offset: number;
}

export interface CategoryCount {
  category: string;
  display_name: string;
  count: number;
  percentage: number;
}

export interface TimeSeriesPoint {
  period: string;
  total: number;
  recyclable: number;
  non_recyclable: number;
  conditional: number;
}

export interface AnalyticsSummary {
  total_analyzed: number;
  recyclable_count: number;
  non_recyclable_count: number;
  conditional_count: number;
  uncertain_count: number;
  average_confidence: number;
  material_distribution: CategoryCount[];
  weekly_trend: TimeSeriesPoint[];
  monthly_trend: TimeSeriesPoint[];
}

export interface RecyclingRule {
  id: number;
  category_key: string;
  region: string;
  recyclability: RecyclabilityStatus;
  bin_color: string;
  instructions: string;
  contamination_warning: string;
  environmental_fact: string;
}

export interface AdminOverview {
  total_users: number;
  active_users: number;
  total_classifications: number;
  total_feedback: number;
  uncertain_rate: number;
  model_info: Record<string, any>;
  dataset_registry: Array<Record<string, any>>;
  system_status: string;
}
