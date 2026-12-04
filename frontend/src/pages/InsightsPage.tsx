import React, { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { generateAiInsight, type InsightPeriod, type InsightResponse } from '../api/ai';
import { InsightResult } from '../components/InsightResult';

export const InsightsPage: React.FC = () => {
  const [period, setPeriod] = useState<InsightPeriod>('week');
  const [focus, setFocus] = useState<string>('');

  const mutation = useMutation<InsightResponse, Error, { period: InsightPeriod; focus: string }>({
    mutationFn: (vars) => generateAiInsight({ period: vars.period, focus: vars.focus }),
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    mutation.mutate({ period, focus });
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem', textAlign: 'left' }}>
      <div>
        <h2 style={{ margin: 0 }}>AI-valmentaja (Insights)</h2>
        <p style={{ margin: '0.25rem 0 0 0', color: '#64748b', fontSize: '0.9rem' }}>
          Henkilökohtainen palaute ja suositukset omien harjoitussessioidesi, tavoitteidesi ja tilastojesi pohjalta.
        </p>
      </div>

      <form
        onSubmit={handleSubmit}
        style={{
          border: '1px solid #e2e8f0',
          borderRadius: '8px',
          padding: '1.25rem',
          background: '#fff',
          display: 'flex',
          flexDirection: 'column',
          gap: '1rem',
        }}
      >
        <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
          <div style={{ flex: '1 1 200px', display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
            <label htmlFor="insight-period" style={{ fontWeight: 600, fontSize: '0.9rem', color: '#0f172a' }}>
              Tarkastelujakso
            </label>
            <select
              id="insight-period"
              value={period}
              disabled={mutation.isPending}
              onChange={(e) => setPeriod(e.target.value as InsightPeriod)}
              style={{
                padding: '8px 10px',
                borderRadius: '4px',
                border: '1px solid #cbd5e1',
                fontSize: '0.95rem',
                background: '#fff',
              }}
            >
              <option value="week">Viimeiset 7 päivää (week)</option>
              <option value="month">Viimeiset 30 päivää (month)</option>
            </select>
          </div>

          <div style={{ flex: '2 1 280px', display: 'flex', flexDirection: 'column', gap: '0.35rem' }}>
            <label htmlFor="insight-focus" style={{ fontWeight: 600, fontSize: '0.9rem', color: '#0f172a' }}>
              Painopiste (valinnainen)
            </label>
            <input
              id="insight-focus"
              type="text"
              maxLength={100}
              disabled={mutation.isPending}
              value={focus}
              onChange={(e) => setFocus(e.target.value)}
              placeholder="esim. kestävyys, palautuminen, säännöllisyys"
              style={{
                padding: '8px 10px',
                borderRadius: '4px',
                border: '1px solid #cbd5e1',
                fontSize: '0.95rem',
              }}
            />
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <button
            type="submit"
            disabled={mutation.isPending}
            style={{
              padding: '9px 18px',
              backgroundColor: mutation.isPending ? '#94a3b8' : '#1a73e8',
              color: '#fff',
              border: 'none',
              borderRadius: '4px',
              cursor: mutation.isPending ? 'not-allowed' : 'pointer',
              fontWeight: 600,
              fontSize: '0.95rem',
            }}
          >
            {mutation.isPending ? 'Analysoidaan harjoituksia...' : 'Luo AI-analyysi'}
          </button>
        </div>
      </form>

      {/* S5-14: Loading state */}
      {mutation.isPending && (
        <div
          role="status"
          aria-busy="true"
          style={{
            border: '1px solid #cbd5e1',
            borderRadius: '8px',
            padding: '1.25rem',
            background: '#f8fafc',
            display: 'flex',
            alignItems: 'center',
            gap: '0.75rem',
            color: '#1e293b',
          }}
        >
          <span
            style={{
              display: 'inline-block',
              width: '18px',
              height: '18px',
              border: '3px solid #cbd5e1',
              borderTopColor: '#1a73e8',
              borderRadius: '50%',
              animation: 'spin 0.9s linear infinite',
            }}
          />
          <div>
            <strong>Paikallinen AI-malli käsittelee harjoitusdataasi...</strong>
            <div style={{ fontSize: '0.85rem', color: '#64748b' }}>
              Tämä kestää tyypillisesti 5–15 sekuntia. Voit jatkaa muiden välilehtien käyttöä vapaasti.
            </div>
          </div>
          <style>{`@keyframes spin { to { transform: rotate(360deg); } }`}</style>
        </div>
      )}

      {/* S5-14: Actionable soft-fail error state */}
      {mutation.isError && !mutation.isPending && (
        <div
          role="alert"
          style={{
            border: '1px solid #fecaca',
            borderRadius: '8px',
            padding: '1.1rem',
            background: '#fef2f2',
            color: '#991b1b',
          }}
        >
          <div style={{ fontWeight: 700, marginBottom: '0.35rem' }}>
            AI-analyysi ei ole juuri nyt saatavilla
          </div>
          <div style={{ fontSize: '0.9rem', marginBottom: '0.5rem' }}>{mutation.error.message}</div>
          <div style={{ fontSize: '0.85rem', color: '#7f1d1d' }}>
            Tarkista, että paikallinen Ollama-palvelu on käynnissä (<code>ollama serve</code>) ja malli on ladattu, ja yritä sen jälkeen uudelleen. Muut sovelluksen osat toimivat normaalisti.
          </div>
        </div>
      )}

      {/* S5-13: Four-section structured output */}
      {mutation.isSuccess && mutation.data && !mutation.isPending && (
        <InsightResult insight={mutation.data} />
      )}
    </div>
  );
};
