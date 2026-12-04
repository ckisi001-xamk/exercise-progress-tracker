import React from 'react';
import type { InsightResponse } from '../api/ai';

interface InsightResultProps {
  insight: InsightResponse;
}

export const InsightResult: React.FC<InsightResultProps> = ({ insight }) => {
  const { summary, strengths, recommendations, caveats } = insight;

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        gap: '1rem',
        marginTop: '1.25rem',
      }}
    >
      {/* 1. Summary */}
      <section
        style={{
          border: '1px solid #e2e8f0',
          borderRadius: '8px',
          padding: '1.1rem',
          background: '#f8fafc',
        }}
      >
        <h3 style={{ margin: '0 0 0.5rem 0', fontSize: '1.05rem', color: '#0f172a' }}>
          Yhteenveto (Summary)
        </h3>
        <p style={{ margin: 0, color: '#334155', lineHeight: 1.55 }}>
          {summary && summary.trim() ? summary : 'No summary returned.'}
        </p>
      </section>

      {/* 2. Strengths */}
      {strengths && strengths.length > 0 && (
        <section
          style={{
            border: '1px solid #bbf7d0',
            borderRadius: '8px',
            padding: '1.1rem',
            background: '#f0fdf4',
          }}
        >
          <h3 style={{ margin: '0 0 0.5rem 0', fontSize: '1.05rem', color: '#166534' }}>
            Vahvuudet (Strengths)
          </h3>
          <ul style={{ margin: 0, paddingLeft: '1.25rem', color: '#14532d', lineHeight: 1.55 }}>
            {strengths.map((item, idx) => (
              <li key={idx} style={{ marginBottom: '0.25rem' }}>
                {item}
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* 3. Recommendations */}
      {recommendations && recommendations.length > 0 && (
        <section
          style={{
            border: '1px solid #bfdbfe',
            borderRadius: '8px',
            padding: '1.1rem',
            background: '#eff6ff',
          }}
        >
          <h3 style={{ margin: '0 0 0.5rem 0', fontSize: '1.05rem', color: '#1e40af' }}>
            Suositukset (Recommendations)
          </h3>
          <ul style={{ margin: 0, paddingLeft: '1.25rem', color: '#1e3a8a', lineHeight: 1.55 }}>
            {recommendations.map((item, idx) => (
              <li key={idx} style={{ marginBottom: '0.25rem' }}>
                {item}
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* 4. Caveats (always shown whenever returned) */}
      {caveats && caveats.length > 0 && (
        <section
          style={{
            border: '1px solid #fde68a',
            borderRadius: '8px',
            padding: '1.1rem',
            background: '#fffbeb',
          }}
        >
          <h3 style={{ margin: '0 0 0.5rem 0', fontSize: '1.05rem', color: '#92400e' }}>
            Huomioitavaa ja rajoitteet (Caveats)
          </h3>
          <ul style={{ margin: 0, paddingLeft: '1.25rem', color: '#78350f', lineHeight: 1.55 }}>
            {caveats.map((item, idx) => (
              <li key={idx} style={{ marginBottom: '0.25rem' }}>
                {item}
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
};
