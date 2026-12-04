import { API_BASE_URL } from './client';

export type InsightPeriod = 'week' | 'month';

export interface InsightRequest {
  period: InsightPeriod;
  focus?: string | null;
}

export interface InsightResponse {
  summary: string;
  strengths: string[];
  recommendations: string[];
  caveats: string[];
}

export async function generateAiInsight(payload: InsightRequest): Promise<InsightResponse> {
  const token = localStorage.getItem('access_token');
  const response = await fetch(`${API_BASE_URL}/ai/insights`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
      Accept: 'application/json',
    },
    body: JSON.stringify({
      period: payload.period,
      focus: payload.focus && payload.focus.trim() ? payload.focus.trim() : null,
    }),
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({}));
    const detail =
      typeof errorBody?.detail === 'string'
        ? errorBody.detail
        : `AI-analyysin luonti epäonnistui (HTTP ${response.status}).`;
    throw new Error(detail);
  }

  return response.json();
}
