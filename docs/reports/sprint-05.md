# Sprint 5 report — AI insights with Ollama

Copy this file to `docs/reports/sprint-05.md` in **your** repo and fill the blanks. Keep it a process log: no pasted source, no secrets, no API keys, no `.env` values.

| Field | Your answer |
| ----- | ----------- |
| **Dates** | 14.11.2026 |
| **Names** | Kimmo Silvennoinen |
| **Repo URL** | https://github.com/ckisi001-xamk/exercise-progress-tracker |
| **Branch** | main |

Tickets: [sprint-05-tickets.md](../tickets/sprint-05-tickets.md) · Index: [../README.md](../README.md)

## Sprint goal

From the tickets: give users personalized feedback from local AI, with a clean path to a future cloud LLM. You are done when Ollama + history yields structured insight fields; downtime/timeout fails softly; a `CloudProvider` stub exists and `AI_PROVIDER` selects the provider; the Insights page renders results from **only** the logged-in user’s data; classmate-facing pull docs exist.

In your words (2–3 sentences): did you meet that, and what is still rough?

## Tickets

For **each** ticket fill **Status** and **PR / commit**.

Fill **Demonstration** only where this template includes that section. Follow the numbered steps exactly. Store images under `docs/reports/images/sprint-05/` using the suggested filename. Crop tokens and raw prompts (especially prompts that embed personal training history).

For **every** ticket: set **Used AI?** to `Yes` or `No` (coding assistants such as Cursor, ChatGPT, Copilot—not product Insights via Ollama alone). Write the sprint-level **AI usage** reflection at the end of this report (not under each ticket).

Skip stretch tickets you did not do. Stretch: Status, PR, and Used AI? for each stretch you did; add a Demonstration only where listed below. S5-11 remains Stretch—fill it only if you did that ticket.

### S5-01 — Install Ollama locally (Must)

- **Status:** Done
- **PR / commit:** 8da9d1a
- **Demonstration:**
  1. **Do this:** On the host, run `ollama --version` and/or call the local tags/API (for example `http://localhost:11434`). Confirm a model is available if you already pulled one (`ollama list`).
  2. **Capture:** Terminal or browser screenshot of version/tags responding.
  3. **Must show:** Ollama installed and reachable (version and/or API/tags). You do **not** need the full model download progress bar.
  4. **Must not show:** Unrelated secrets; crop huge download logs if they clutter the proof.
  5. **Save as:** `docs/reports/images/sprint-05/s5-01-ollama.png`
  6. **Caption (1–2 sentences):** Ollama (v0.40.16) asennettu paikallisesti Windows-työasemalle, kevyt demomalli (llama3.2:3b) ladattu ja paikallinen HTTP-rajapinta (portti 11434) varmistettu toimivaksi.
- **Used AI?** Yes

### S5-02 — AIProvider protocol (Must)

- **Status:** Done
- **PR / commit:** d46b7d5
- **Used AI?** Yes

### S5-03 — Ollama provider (Must)

- **Status:** Done
- **PR / commit:** 4e2b012
- **Demonstration:**
  1. **Do this:** With Ollama up, run a successful generate/chat via your provider (small script, temporary call, or later `POST /ai/insights`).
  2. **Capture:** Screenshot of a successful response (terminal or `/docs`).
  3. **Must show:** Local Ollama returned a model response through your code path.
  4. **Must not show:** Full prompts that dump another user’s data; crop or redact long histories. No API keys (none required for local Ollama).
  5. **Save as:** `docs/reports/images/sprint-05/s5-03-ollama-provider.png`
  6. **Caption (1–2 sentences): `OllamaProvider` toteutettu `httpx`-asiakkaalla ja todennettu onnistunut kutsu Docker-kontista paikallisen Ollaman `llama3.2:3b`-mallia vasten rakenteisella JSON-vastauksella.
- **Used AI?** Yes

### S5-04 — Cloud provider stub (Must)

- **Status:** Done
- **PR / commit:** 462566f
- **Used AI?** Yes

### S5-05 — Provider factory and env (Must)

- **Status:** Done
- **PR / commit:** 6081559
- **Used AI?** Yes

### S5-06 — Optional Ollama Compose profile (Should)

- **Status:** Done
- **PR / commit:** ad81ea1
- **Demonstration:**
  1. **Do this:** If you implemented the profile, start Compose with the `ollama` profile and show the service running. If you **skipped** this Should ticket, write `Skipped` in the caption and omit the image.
  2. **Capture:** `docker compose ps` (or equivalent) showing the ollama service—or note skipped.
  3. **Must show:** Profile running **or** an explicit skip note.
  4. **Must not show:** Secrets in Compose env output.
  5. **Save as:** `docs/reports/images/sprint-05/s5-06-compose-ollama.png` (omit if skipped)
  6. **Caption (1–2 sentences):** Valinnainen `ollama`-palvelu lisätty `docker-compose.yml`-tiedostoon `ollama`-profiilin taakse ja yhteys `api`-kontista (`http://ollama:11434`) todennettu toimivaksi.
- **Used AI?** Yes

### S5-07 — Context builder (Must)

- **Status:** Done
- **PR / commit:** 6553bd8
- **Used AI?** Yes

### S5-08 — AI insights endpoint (Must)

- **Status:** Done
- **PR / commit:** af2b5ae
- **Demonstration:**
  1. **Do this:** With Ollama up and session history for the logged-in user, call `POST /ai/insights` in `/docs`.
  2. **Capture:** Screenshot of a successful response in `/docs`.
  3. **Must show:** Authenticated success path for `/ai/insights` with Ollama available.
  4. **Must not show:** Full JWT; crop Authorize. Prefer not to paste huge raw prompts.
  5. **Save as:** `docs/reports/images/sprint-05/s5-08-insights-api.png`
  6. **Caption (1–2 sentences):** Autentikoitu POST /ai/insights -päätepiste toteutettu ja todennettu Swagger UI:ssa (/docs). Päätepiste rakentaa kirjautuneen käyttäjän oman treenikontekstin ja palauttaa 200 OK -vastauksen ilman 500-virheitä.
- **Used AI?** Yes

### S5-09 — Structured response parsing (Must)

- **Status:** Done
- **PR / commit:** fefcda7
- **Demonstration:**
  1. **Do this:** From `/ai/insights` (or the Insights UI), show a parsed payload that includes `summary`, `strengths`, `recommendations`, and `caveats`.
  2. **Capture:** Screenshot of the JSON or UI sections naming all four fields.
  3. **Must show:** All four structured fields present (not a single undifferentiated blob of prose only).
  4. **Must not show:** Tokens or another user’s insights.
  5. **Save as:** `docs/reports/images/sprint-05/s5-09-structured.png`
  6. **Caption (1–2 sentences):** Mallin raakavastaus normalisoidaan InsightResponse-skeeman mukaisiin neljään kenttään (summary, strengths, recommendations, caveats). Päätepiste palauttaa kelvollisen ja tasarakenteisen JSON-objektin suoraan käyttöliittymää varten.
- **Used AI?** Yes

### S5-10 — Timeouts and soft failure (Must)

- **Status:** Done
- **PR / commit:** fefcda7
- **Demonstration:**
  1. **Do this:** Stop Ollama (or force a timeout). Call Insights (`/docs` or UI) and confirm a clear error. Then open Sessions and/or Progress and confirm they still load.
  2. **Capture:** Screenshot of the Insights error **and** Sessions or Progress still working.
  3. **Must show:** Soft failure on Insights; rest of the app remains usable.
  4. **Must not show:** Tokens or raw stack traces with secrets.
  5. **Save as:** `docs/reports/images/sprint-05/s5-10-soft-fail.png`
  6. **Caption (1–2 sentences):** Kun paikallinen Ollama-palvelu suljetaan, POST /ai/insights palauttaa hallitusti HTTP-tilakoodin 503 Service Unavailable selkeällä ohjeistavalla virheviestillä kaatamatta muuta sovellusta.
- **Used AI?** Yes

### S5-11 — Optional AiInsight cache (Stretch)

Fill this block only if you did the cache stretch (otherwise skip).

- **Status:** Done
- **PR / commit:** 29bc9b5
- **Demonstration:**
  1. **Do this:** Show reuse of a cached insight vs a forced refresh (UI toggle, second identical request, or documented behavior).
  2. **Capture:** Screenshot proving cache hit vs refresh.
  3. **Must show:** Cache behavior distinguishable from a cold generate.
  4. **Must not show:** Tokens.
  5. **Save as:** `docs/reports/images/sprint-05/s5-11-cache.png`
  6. **Caption (1–2 sentences):** Lisätty käyttäjäkohtainen TTL-välimuisti (5 min) ja pyyntörajoitin (max 5/min) POST /ai/insights -päätepisteelle. Toistuva pyyntö samoilla parametreilla palautuu välittömästi välimuistista (x-ai-cache: HIT) ilman ylimääräistä mallikutsua.
- **Used AI?** Yes

### S5-12 — Insights page (Must)

- **Status:** Done
- **PR / commit:** 305e1d2
- **Demonstration:**
  1. **Do this:** While logged out, confirm Insights is gated. Log in and open the Insights page.
  2. **Capture:** Screenshot of the auth-gated Insights page for the logged-in user.
  3. **Must show:** Insights route available only when authenticated.
  4. **Must not show:** Tokens.
  5. **Save as:** `docs/reports/images/sprint-05/s5-12-insights-page.png`
  6. **Caption (1–2 sentences):** Uloskirjautuneena käyttäjä ohjataan kirjautumisnäkymään eikä AI-valmentaja ole saavutettavissa. Sisäänkirjautumisen jälkeen suojattu AI-valmentaja (Insights) -näkymä avautuu ja mahdollistaa tarkastelujakson sekä painopisteen valinnan.
- **Used AI?** Yes

### S5-13 — Render structured insight (Must)

- **Status:** Done
- **PR / commit:** 796d06d
- **Demonstration:**
  1. **Do this:** Generate an insight on the Insights page so all four fields render.
  2. **Capture:** Screenshot of the page with `summary`, `strengths`, `recommendations`, and `caveats` visible.
  3. **Must show:** All four fields on the page (labels or clear sections).
  4. **Must not show:** Tokens; crop unrelated PII if needed.
  5. **Save as:** `docs/reports/images/sprint-05/s5-13-insights.png`
  6. **Caption (1–2 sentences):** AI-analyysin tulos renderöidään neljänä erillisenä, selkeästi otsikoituna osiona (`Yhteenveto`, `Vahvuudet`, `Suositukset` ja `Huomioitavaa ja rajoitteet`), ja listamuotoiset kentät näytetään luettelomerkeillä.
- **Used AI?** Yes

### S5-14 — Loading and error UX (Must)

- **Status:** Done
- **PR / commit:** 305e1d2
- **Demonstration:**
  1. **Do this:** Trigger a request and capture the loading state. Then capture the downtime/timeout error state on the Insights page (Ollama stopped).
  2. **Capture:** Two screenshots (loading + error).
  3. **Must show:** Distinct loading UX and a friendly error on the page (not a blank crash).
  4. **Must not show:** Tokens or raw exception dumps with secrets.
  5. **Save as:** `docs/reports/images/sprint-05/s5-14-loading-error.png`
  6. **Caption (1–2 sentences):** Pyynnön aikana käyttöliittymä lukitsee lomakkeen ja näyttää latausindikaattorin. Kun paikallinen Ollama-palvelu on pois päältä, käyttäjälle näytetään selkeä, toimintaohjeinen virheilmoitus ja lähetyspainike vapautuu uutta yritystä varten ilman käyttöliittymän kaatumista.
- **Used AI?** Yes

### S5-15 — Ollama setup docs (Must)

- **Status:** Done
- **PR / commit:** fb0e2fe
- **Demonstration:**
  1. **Do this:** Open the classmate-facing docs for installing Ollama, pulling a model, and setting URLs/env (`AI_PROVIDER`, Ollama base URL).
  2. **Capture:** Screenshot of that documentation section.
  3. **Must show:** Steps a classmate can follow without reading your source (`ollama pull`, ports/URLs).
  4. **Must not show:** Paid API keys (none should be required).
  5. **Save as:** `docs/reports/images/sprint-05/s5-15-ollama-docs.png`
  6. **Caption (1–2 sentences):** Laadittu käyttäjä- ja opiskelijaystävällinen asennus- ja käyttöohje (docs/ollama.md), joka on linkitetty projektin pää-README.md-tiedostosta ja kattaa mallin latauksen (ollama pull llama3.2:3b), ympäristömuuttujat sekä onnistumis- ja virhetilanteiden demonstroinnin.
- **Used AI?** Yes

### S5-16 — Dashboard CTA to Insights (Should)

- **Status:** Done
- **PR / commit:** e9750f5
- **Demonstration:** (only if you did this ticket)
  1. **Do this:** Open Dashboard and use the link/CTA to Insights; confirm navigation works.
  2. **Capture:** Screenshot of the CTA and the Insights page after click.
  3. **Must show:** Dashboard entry point to Insights.
  4. **Must not show:** Tokens.
  5. **Save as:** `docs/reports/images/sprint-05/s5-16-cta.png`
  6. **Caption (1–2 sentences):** Kojelaudalle (Dashboard) lisätty suora toimintakehote (AI-valmentaja (Insights) →), joka ohjaa kirjautuneen käyttäjän AI-valmentaja-näkymään tekemättä automaattista mallikutsua sivun latautuessa.
- **Used AI?** Yes

### Stretch (only if you did them)

For each stretch below that you completed: Status, PR / commit, Used AI? Add Demonstration for [S5-S1](../tickets/sprint-05-tickets.md#s5-s1--sse-streaming) (streaming UI) and [S5-S2](../tickets/sprint-05-tickets.md#s5-s2--model-picker). If you already filled S5-11 above, do not duplicate it here.

#### S5-S1 — SSE streaming (if done)

- **Status:** Skipped
- **PR / commit:**
- **Demonstration:**
  1. **Do this:** Show streaming Insights UI updating as tokens arrive (or equivalent SSE demo).
  2. **Capture:** Screenshot or short sequence of streaming output.
  3. **Must show:** Streaming behavior distinct from a single final payload.
  4. **Must not show:** Tokens (JWT) or huge unredacted prompts.
  5. **Save as:** `docs/reports/images/sprint-05/s5-s1-streaming.png`
  6. **Caption (1–2 sentences):**
- **Used AI?** Yes / No

#### S5-S2 — Model picker (if done)

- **Status:** Skipped
- **PR / commit:**
- **Demonstration:**
  1. **Do this:** Open the model picker; select a model; generate an insight.
  2. **Capture:** Screenshot of the picker and resulting insight.
  3. **Must show:** Model selection affecting the Insights request.
  4. **Must not show:** Tokens.
  5. **Save as:** `docs/reports/images/sprint-05/s5-s2-model-picker.png`
  6. **Caption (1–2 sentences):**
- **Used AI?** Yes / No

## How we worked

Sprint 5 is **three weeks**.

- **Week 1** (Ollama install, provider protocol, factory): Asennettiin Ollama paikallisesti (`llama3.2:3b`), määriteltiin vendor-agnostinen `AIProvider`-protokolla, toteutettiin `OllamaProvider` (`httpx` + `/api/chat`), `CloudProvider`-tynkä, ympäristöpohjainen provider-factory sekä valinnainen Docker Compose `ollama`-profiili.
- **Week 2** (context, `/ai/insights`, structured parse, soft failure): Toteutettiin käyttäjäkohtainen kontekstinrakentaja (`sessions`, `goals`, `stats`) yksikkötesteineen, autentikoitu `POST /ai/insights` -päätepiste, nelikenttäinen JSON-normalisointi, `503 Service Unavailable` -virheenkäsittely sekä käyttäjäkohtainen TTL-välimuisti ja pyyntörajoitin.
- **Week 3** (Insights UI + setup docs): Toteutettiin suojattu `AI-valmentaja (Insights)` -näkymä, neliosainen tulosesitys (`InsightResult`), lataus- ja virhetilojen UX, Kojelaudan CTA-painike sekä käyttöohje `docs/ollama.md` linkitettynä `README.md`-tiedostosta.
- Who did what: Yksilötyö; toteutin koko arkkitehtuurin, testauksen ja dokumentaation vaiheittain tikettijärjestyksessä.
- One blocker and how you unblocked it: Docker-kontin sisältä `localhost:11434` ei osoittanut Windows-hostin Ollamaan, ja pitkät mallivastaukset ylittivät lyhyen aikakatkaisun; ratkaistiin ohjaamalla `OLLAMA_BASE_URL` osoitteeseen `http://host.docker.internal:11434` ja nostamalla `OLLAMA_TIMEOUT_SECONDS` arvoon `90.0`.

## Decisions

Two to four technical choices with why (for example timeout value, how you pack context, stub vs fake coaching).

1.**Vendor-agnostinen `AIProvider`-protokolla + rehellinen `CloudProvider`-tynkä:** Reitittimet riippuvat vain `AIProvider`-rajapinnasta ja `get_ai_provider()`-tehtaasta. `CloudProvider` nostaa selkeän `AIProviderNotConfiguredError`-virheen sen sijaan, että se tuottaisi keksittyä valmennustekstiä.
2.**Käyttäjäkohtainen ja kokorajoitettu konteksti (`actual_value` ensisijaisena):** Kontekstinrakentaja hakee datan aina kirjautuneen käyttäjän omalla `user_id`:llä, suosii toteutuneita (`actual_value`) mittauksia suunniteltujen (`planned_value`) sijaan, rajaa sessioiden määrän (max 20) sekä muistiinpanojen pituuden ja jättää aikatauluttamattomat luonnokset viikkoanalyysin ulkopuolelle.
3. **Pehmeä virheenkäsittely (`503`) ja TTL-välimuisti:** Yhteysvirheet ja aikakatkaisut muunnetaan `503 Service Unavailable` -tilakoodiksi, jolloin muut reitit (`/sessions`, `/stats`, `/health`) toimivat keskeytyksettä. Lisäksi käyttäjäkohtainen 5 minuutin TTL-välimuisti (`X-AI-Cache: HIT/MISS`) estää turhat raskaat mallikutsut toistuvilla parametreilla.

## What we learned

Note what you actually used. Tools this sprint: Ollama, `AIProvider` protocol, httpx (or equivalent), Compose profiles (optional), structured JSON insights.

- What clicked: Selkeä kerrosarkkitehtuuri (`api/ai.py` -> `services/ai/` -> `context.py` + `AIProvider`) piti HTTP-reitittimen ohuena ja mahdollisti kontekstinrakentajan yksikkötestaamisen puhtaana funktiona ilman tietokantaa.
- One thing you would do differently: Kirjaisin testikäyttäjälle heti sprintin alussa muutaman monipuolisen toteutuneen harjoitussession, jotta mallin tuottamat vahvuudet ja trendianalyysit näkyivät heti ensimmäisistä API-testeistä lähtien.

## Carry-over

Deferred Must/Should, stretch leftovers. Next is optional [Sprint 6 tickets](../tickets/sprint-06-tickets.md) (tests, security, deployment) or course handoff—say which you plan.

Kaikki Sprintin 5 Must- ja Should-tiketit sekä S5-11 on toteutettu ja todennettu; vapaaehtoiset lisätiketit (`S5-S1` SSE streaming ja `S5-S2` Model picker) jätettiin pois. Seuraavaksi vuorossa on valinnainen Sprint 6 (laajempi automaattitestaus, tietoturvakatselmus ja julkaisudokumentaatio) tai kurssin loppupalautus.

## AI usage (sprint-level reflection)

Mark **Used AI?** under each ticket above (`Yes` / `No`). Do **not** write per-ticket reflections there.

Here, cover your **overall** AI use during this sprint (Cursor, ChatGPT, Copilot, local coding assistants, etc.). Product Insights via Ollama in Sprint 5 does **not** count unless you also used an AI assistant to write code.

If you marked **No** on every ticket, write a short note that you did not use AI coding assistants this sprint (you may still answer verification / independence questions briefly).

- **Where AI helped most this sprint** (themes, ticket IDs, or areas—not a ticket-by-ticket dump): AI-avustajaa hyödynnettiin erityisesti `AIProvider`-protokollan ja `OllamaProvider`-luokan rakentamisessa (`S5-02`–`S5-05`), käyttäjäkohtaisen kontekstinrakentajan ja yksikkötestin suunnittelussa (`S5-07`), JSON-vastauksen normalisoinnissa (`S5-09`) sekä React-komponenttien (`InsightsPage`, `InsightResult`) ja dokumentaation (`docs/ollama.md`) laatimisessa (`S5-12`–`S5-16`).
- **What I typically accepted from AI suggestions:** Kerrosarkkitehtuurin tiedostorakenne, Pydantic-skeemojen validointisäännöt, `httpx`-aikakatkaisujen poikkeuskäsittely ja neliosaisen käyttöliittymäkomponentin rakenne.
- **What I typically rejected or reworked, and why:** Säädin ympäristömuuttujat ja Docker-verkkosoitteet (`host.docker.internal:11434` vs. `--profile ollama` -profiilin porttimappaus `11435:11434`) sekä `localStorage`-token-avaimen (`access_token`) vastaamaan oman projektini aiempien sprinttien toteutusta.
- **How I verified AI-assisted work** (tests, `/docs`, manual demos, reviews): Ajoin kontissa kontekstinrakentajan yksikkötestin, testasin kaikki päätepisteet ja virhetilanteet Swagger UI:ssa (`/docs`) sekä kävin läpi koko polun selaimessa (`localhost:5173`) sekä Ollama käynnissä että sammutettuna.
- **What I can now explain or do independently** that I relied on AI for earlier: Osaan nyt rakentaa FastAPI-sovellukseen vendor-agnostisen AI-palvelukerroksen, pakata käyttäjäkohtaisen kontekstin hallitusti paikalliselle kielimallille ja toteuttaa pehmeän virheenkäsittelyn (`503` + UI fallback) ilman, että AI-palvelun häiriö kaataa muuta sovellusta.
- **Anything I would do differently with AI next sprint:** Pyytäisin heti alkuun erillisen pienen seed-skriptin testidatalle, jotta demo- ja kuvankaappausvaiheessa on valmiiksi rikas harjoitushistoria.

Do not paste secrets, full JWTs, or `.env` values.

