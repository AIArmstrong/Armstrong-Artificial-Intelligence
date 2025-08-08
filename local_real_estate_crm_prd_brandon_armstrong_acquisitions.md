# Local Real Estate CRM — Product Requirements Document (PRD)

**Project Name:** ArmCRM (Local-First Real Estate CRM)

**Owner:** Brandon / Armstrong Acquisitions\
**Version:** v0.1 (PRD)\
**Last Updated:** 2025-08-08

---

## 0) Fast Overview

A local-first, single-tenant CRM tailored for a real estate operator (wholesale, fix & flip, and industrial CRE). The system replicates the core experience of Go High Level (GHL)—pipelines, communications, automations, dashboards—without SaaS fees, with full control over data, integrations (Textgrid, email, Google Sheets, n8n), and offline-friendly operation. Not intended for resale.

---

## 1) Initial Outline (Executive Summary)

1. **Goals & Non‑Goals**
2. **Personas & Use Cases**
3. **Core Capabilities**
   - Dashboard & Data Integration (Google Sheets + docs)
   - Communications (SMS, voice, email; Textgrid integration)
   - Workflow Automation & API (n8n-native; REST/Event API)
   - Pipeline, Contacts, Properties, Activities
4. **Local Deployment Strategy (Pros/Cons)**
5. **System Architecture**
   - App modules, services, tech stack, data model/ERD, events
6. **Detailed Requirements** (Functional + Non‑Functional)
7. **Security, Compliance & Data Governance**
8. **KPIs, Metrics & Reporting**
9. **Release Plan / Phases** (MVP → v1.0 → v1.1)
10. **Testing, QA & Acceptance Criteria**
11. **Risks, Assumptions, Open Questions**
12. **Appendices** (API endpoints, config, example workflows)

---

## 2) Goals & Non‑Goals

### 2.1 Goals

- Provide an **operator-grade** CRM that consolidates lead management, property tracking, pipeline movement, and communications into one local app.
- Integrate **Textgrid** for SMS and calling with a purchased local number; log and record comms.
- Provide **email** send/receive (SMTP/IMAP) and templates.
- Offer **dashboards** and **KPI tracking** for acquisitions, dispositions, and operations.
- Support **workflow automations** and robust **API access**; integrate tightly with **n8n**.
- Run **locally in Docker** with reproducible infra; no SaaS fees.
- Be **extensible** to AI copilots (analysis, suggested replies, pricing helpers) without coupling.

### 2.2 Non‑Goals

- Not multi-tenant; not a commercial SaaS product.
- No marketing landing-page/funnel builder in v1 (focus is operations + comms).
- No complex multi-user RBAC in MVP (single-user with optional light roles).
- No MLS data ingestion in v1 (can be added via n8n later).

---

## 3) Personas & Primary Use Cases

### 3.1 Personas

- **Operator (Brandon):** Daily deal hunter, sends/receives texts and calls, negotiates, tracks KPIs, reviews pipeline, triages tasks. Needs speed and reliability offline/online.
- **Dispo Assistant (optional future):** Manages buyers list, blast texts/emails, tracks offers.
- **Field Runner (optional future):** Uploads photos/notes; minimal UI.

### 3.2 Representative Use Cases

- **Inbound SMS → Lead Creation → Pipeline:** A seller texts the Textgrid number; system creates/updates Contact + Lead, logs message, triggers n8n enrichment, auto-assigns initial pipeline stage, creates follow-up task.
- **Outbound SMS/Email Campaign:** Select a segment, send personalized templates with opt-out handling; track responses and conversions.
- **Call Handling:** Place/receive calls from within the CRM; capture recordings & notes; missed call triggers voicemail + auto-SMS.
- **Property Workflow:** Track comp data, repair estimates, MAO, offers, and contract status; push summaries to Google Sheets for reporting.
- **KPI Dashboard:** Daily new leads, contact rate, appointment set rate, offers sent, contracts won, days-to-close, marketing spend/lead.

---

## 4) Core Capabilities (Feature Summary)

1. **Dashboard & Data Integration**

   - Custom dashboards (drag-drop widgets).
   - Google Sheets bi-directional sync for select tables (Leads, KPIs, Dispo lists).
   - CSV import/export.
   - Document links per record (Drive docs, images, contracts).

2. **Communications**

   - **Textgrid SMS** (1:1, bulk with rate limits, STOP/START handling).
   - **Textgrid Voice** (click-to-call, inbound screen-pop, call recording, voicemail).
   - **Email** (SMTP send, IMAP read; templates, signatures, attachments).
   - Unified **Activity Timeline** (SMS, calls, emails, tasks) per Contact/Lead/Property.

3. **Workflow Automation & API**

   - Native event bus (Contact.Created, SMS.Received, Call.Missed, Stage.Changed, etc.).
   - **n8n integration**: outbound webhooks; inbound trigger endpoints; job status callbacks.
   - **REST API** for all core entities; **webhooks** for external tools.

4. **CRM Objects & Ops**

   - **Contacts** (people), **Accounts** (organizations), **Properties**, **Leads/Opportunities** (with Pipeline Stages), **Tasks/Reminders**, **Notes**, **Files**, **Campaigns**.
   - **Pipelines** (Acquisitions, Dispositions) with customizable stages and WIP limits.
   - **Offer Calculator** (ARV, rehab, MAO, margin presets).

5. **Local-First Deployment**

   - Single-machine Docker Compose with Postgres, Redis, API, Web, n8n, and supporting services.
   - Backups, logging, monitoring; secret management via .env.

---

## 5) Local Deployment: Pros & Cons vs Prebuilt Platform

### 5.1 Pros (Local)

- **Zero SaaS fees** and no per-seat/per-number penalties.
- **Full data control** (PII, call recordings, notes, comps).
- **Latency & reliability** independent of a third party’s downtime.
- **Deep customization** (schemas, automations, AI helpers) without vendor limits.
- **Integrations** (n8n, custom scripts) without walled gardens.

### 5.2 Cons (Local)

- **Setup complexity** (Docker, env, networking, SSL if remote access desired).
- **Maintenance** (upgrades, backups, monitoring, spam/abuse guardrails).
- **Deliverability management** (A2P 10DLC registration, email DKIM/SPF).
- **Security on you** (OS hardening, secrets, firewall).

> **Positioning:** ArmCRM is a personal production tool; we accept the ops burden to gain control and save recurring cost.

---

## 6) System Architecture

### 6.1 High-Level Diagram (textual)

```
[Web App (Next.js/React)]  <->  [API (FastAPI)]  <->  [Postgres]
                                     |             
                                   [Redis]
                                     |
                                [Event Bus]
                                     |
                            [n8n (Docker service)]
                                     |
   [Textgrid SMS/Voice Webhooks]  <->  [Webhook Gateway]
                                     |
                   [Email SMTP/IMAP Service (Mailpit for dev)]
                                     |
                       [File Store (local disk/MinIO optional)]
```

### 6.2 Recommended Stack

- **Frontend:** Next.js (React, TypeScript), Vite dev tools ok.
- **API:** FastAPI (Python) w/ Pydantic models; or NestJS if Node preferred.
- **DB:** Postgres (primary), Redis (caching, queues, rate-limits).
- **Automations:** n8n container, connected via webhook + API key.
- **Telephony:** Textgrid Programmable SMS/Voice (single purchased number).
- **Email:** SMTP (e.g., Postfix relay/SendGrid) + IMAP (existing mailbox).
- **Search:** Optional Meilisearch/OpenSearch for fast global search.
- **Auth:** Local username/password + 2FA (TOTP); optional Keycloak (future).
- **Packaging:** Docker Compose (dev/prod), Traefik reverse proxy (if exposing UI remotely), Certbot/Traefik for TLS.

### 6.3 Services (Docker Compose)

- `web`: Next.js static + server routes.
- `api`: FastAPI app (Gunicorn/Uvicorn).
- `db`: Postgres 16 + daily pg\_dump backups (cron container).
- `redis`: Redis for queues, caching, rate limiting.
- `n8n`: Automation engine.
- `mail`: Dev-only Mailpit/Mailhog; prod uses external SMTP.
- `proxy`: Traefik (optional) for reverse proxy + TLS.
- `minio` (optional) for file/object storage.

### 6.4 Data Model (ERD — key entities)

- **User**(id, email, password\_hash, totp\_secret, role)
- **Contact**(id, first\_name, last\_name, phones[], emails[], address\_json, tags[], source, owner\_id)
- **Account**(id, name, type: buyer/title/vendor, phones[], emails[])
- **Property**(id, address, lat, lng, beds, baths, sqft, lot\_sqft, year\_built, photos[], notes, arv, rehab\_estimate, mao, status)
- **Lead/Opportunity**(id, contact\_id, property\_id, pipeline\_id, stage\_id, value, probability, offer\_price, close\_date\_est, source, labels[])
- **Pipeline**(id, name, type: acquisitions|dispositions)
- **Stage**(id, pipeline\_id, name, order, wip\_limit)
- **Activity**(id, type: sms|email|call|note|task, actor, payload\_json, created\_at)
- **SMSMessage**(id, contact\_id, body, direction, textgrid\_sid, status, error, sent\_at)
- **CallLog**(id, contact\_id, direction, textgrid\_sid, recording\_url, duration, disposition, created\_at)
- **EmailMessage**(id, contact\_id, subject, body\_html, direction, message\_id, thread\_id, sent\_at)
- **Task**(id, assignee\_id, due\_at, status, title, description, snooze\_until)
- **Campaign**(id, name, channel, segment\_query, template\_id, status)
- **Template**(id, channel, name, subject, body, variables[])
- **WebhookSubscription**(id, event, target\_url, secret)
- **KPI**(id, date, metric, value)
- **Dashboard**(id, name, layout\_json)
- **Workflow**(id, name, trigger, spec\_json) — optional if not purely via n8n

Indexes on phone/email, address, created\_at for fast filtering.

### 6.5 Events (Internal Bus)

- `Contact.Created`, `Contact.Updated`
- `Lead.Created`, `Lead.StageChanged`
- `Property.Created/Updated`
- `SMS.Received`, `SMS.Sent`, `SMS.DeliveryFailed`
- `Call.Incoming`, `Call.Missed`, `Call.Completed`
- `Email.Received`, `Email.Sent`
- `Task.DueSoon`, `Task.Overdue`\
  All events stream to n8n (webhook) and can be subscribed via WebSocket for live UI updates.

---

## 7) Detailed Functional Requirements

### 7.1 Dashboard & Data Integration

**R‑7.1.1** Customizable dashboard with widgets:

- KPI counters (Leads Today, Contact Rate %, Appointments Set, Offers Out, Contracts Won, Avg Days to Close).
- Pipeline summary per stage (count, \$ value).
- Activity feed (last 20 interactions).
- Tasks due today/overdue.
- Marketing spend vs lead volume (from a Google Sheet).

**R‑7.1.2** Widget framework:

- Add/remove/reorder widgets; persist layout per user.
- Widget types: Counter, Chart (line/bar/pie), Table, Embed (URL/Doc), Notes.

**R‑7.1.3** Google Sheets Integration:

- Connect via service account JSON (stored encrypted).
- Mappings: Sheet ↔ Table (e.g., `Leads`, `KPIs`, `Buyers`).
- Sync modes: **pull-only** (read from Sheets), **push-only**, **bi‑directional** with conflict resolution (last-write-wins + audit log).
- Manual sync button + scheduled sync (cron).

**R‑7.1.4** CSV Import/Export:

- Map columns to entity fields; preview & dedupe by phone/email.

**R‑7.1.5** Document Links:

- Attach Drive links or local files to Contacts/Properties; open in new tab.

### 7.2 Communications

**R‑7.2.1 SMS**

- Send/receive 1:1 SMS from Contact view.
- Bulk SMS from Segment with rate limiting + throttle controls.
- Handle STOP/START/HELP keywords; store opt-out status.
- Delivery status + error surfacing.
- Shortcode support not required; use long code (A2P 10DLC registration assumed).
- Templates w/ merge vars: `{{first_name}}`, `{{property.address}}`, etc.

**R‑7.2.2 Voice**

- Inbound call screen-pop with contact match by caller ID.
- Click-to-call via Textgrid; configurable caller ID (your purchased number).
- Call recording (toggle), duration, disposition (Connected, No Answer, Voicemail, Bad Number).
- Missed call → voicemail greeting → transcription (if enabled) → auto-SMS ("Sorry we missed you").

**R‑7.2.3 Email**

- Connect existing mailbox (IMAP read, SMTP send).
- Folders/labels mirroring (read-only for IMAP unless move implemented).
- HTML templates, signatures, attachments, basic tracking (open via pixel optional).
- Threading by `Message-ID`/`In-Reply-To` where possible.

**R‑7.2.4 Unified Timeline**

- Per Contact/Property/Lead show chronological timeline of SMS, calls, emails, notes, tasks, file changes.

### 7.3 CRM Objects & Operations

**R‑7.3.1 Contacts & Accounts**

- Create, dedupe by phone/email; tags; source; notes; custom fields.

**R‑7.3.2 Properties**

- Core fields + photos; comp notes; ARV, rehab estimate, MAO (calculator).
- Status flow: New → Analyzing → Offer Sent → Under Contract → Closed / Dead.

**R‑7.3.3 Leads / Pipeline**

- Multiple pipelines (Acq, Dispo) with custom stages + WIP limits.
- Drag-and-drop Kanban; stage SLAs (e.g., "contact within 24h").
- Auto-advance rules via n8n (e.g., reply received → move to Engaged).

**R‑7.3.4 Tasks & Reminders**

- Quick-add tasks; due date/time; snooze; notifications.
- Saved views: Today, Overdue, Upcoming, By Pipeline.

**R‑7.3.5 Campaigns**

- Build a segment (filters on tags, last activity, stage, property zip).
- Choose channel (SMS or Email), template, schedule, throttle.
- Result tracking (delivered, replies, conversions).

**R‑7.3.6 Offer Calculator**

- Configurable formula: `MAO = ARV * factor - rehab - fees - margin`.
- Presets per property type (SFR, small multifamily, light industrial).
- One-click generate Offer note; attach to Lead.

### 7.4 Automations, API & n8n

**R‑7.4.1 Events & Webhooks**

- Internal events emitted for key actions (see §6.5).
- Webhook subscriptions per event with secret signing (HMAC SHA-256).

**R‑7.4.2 n8n Integration**

- Outbound: POST event payloads to n8n webhook.
- Inbound: secure endpoints for n8n to create/update objects, send messages, move stages.
- Example flows:
  - **Lead Enrichment:** On `Contact.Created`, look up owner records, append property tax data, tag lead.
  - **Missed Call Recovery:** On `Call.Missed`, send SMS + create task + schedule follow-up call.
  - **Morning Digest:** 07:30 daily, compile KPIs and email to Operator.

**R‑7.4.3 REST API**

- CRUD on Contacts, Properties, Leads, Activities, Tasks, Templates, Campaigns.
- Pagination, filtering, sorting; API keys scoped per service.
- Rate limits (per key) and audit log of writes.

### 7.5 Admin & Settings

- Textgrid config (SID, token, phone number, A2P brand/campaign IDs).
- Email config (SMTP host, port, TLS, username, app password).
- Google service account upload (encrypted at rest).
- Pipeline/Stage editor; custom fields; tag dictionary.
- Backups: schedule + destination (local path); restore UI.
- Export all data (JSON/CSV) on demand.

---

## 8) Non‑Functional Requirements

- **Performance:**
  - <200ms p95 API for common queries on <100k contacts; <1s dashboard load.
  - Bulk SMS: throttle to provider limits (configurable); queue-based sending.
- **Reliability:**
  - Idempotent webhooks; retry with exponential backoff.
  - Graceful restart; survive network hiccups.
  - Daily automated backups; 30-day retention.
- **Security:**
  - HTTPS when exposed; strong password + TOTP; secrets in `.env` not in repo.
  - Encrypt service account & tokens at rest (libsodium/age).
  - Role-lite (Admin, Operator) even if single-user now.
- **Privacy/Compliance considerations (operational):**
  - Honor SMS opt-out; content policies; avoid sensitive data in free-text.
  - Prepare for A2P 10DLC registration (brand/campaign) for US SMS routing.
  - Email deliverability: DKIM/SPF/DMARC on sending domain.
- **Operability:**
  - Structured logs (JSON) to file; optional Loki/Grafana.
  - Health endpoints (`/healthz`, `/readiness`).
  - Versioned migrations (Alembic/Prisma).
- **Extensibility:**
  - Plugin points: new dashboard widgets, new event listeners, custom calc modules.

---

## 9) KPIs, Metrics & Reporting

- **Lead Funnel:** new leads/day, contact rate %, reply rate %, appointment set %, offer sent %, contract close %.
- **Speed to Lead:** avg time from inbound message to first response.
- **Activity Volume:** SMS sent/received, calls placed/received, emails sent.
- **Deal Metrics:** avg ARV, avg rehab, MAO accuracy (offer vs outcome), days from first contact → contract → close.
- **Marketing ROI:** cost/lead, cost/contract; spend by channel.
- **Data Quality:** dedupe rate, missing key fields.

Reports exportable as CSV; schedule email of weekly summary.

---

## 10) Release Plan / Phases

### MVP (4–6 weeks)

- Core entities (Contacts, Properties, Leads, Pipelines/Stages, Activities, Tasks).
- Textgrid SMS 1:1 + inbound; basic email send; unified timeline.
- Google Sheets one-way pull for KPIs; dashboard with 4–6 widgets.
- n8n outbound events; inbound CRUD endpoints.
- Docker Compose stack + backups + auth + export all data.

### v1.0 (2–4 weeks after MVP)

- Bulk SMS with throttling + opt-out management.
- Voice: click-to-call, inbound handling, recordings, missed-call flow.
- Bi-directional Sheets sync; CSV import.
- Campaigns module; Offer Calculator; pipeline Kanban; SLA timers.

### v1.1 (iterative)

- Email IMAP read + threading.
- Search (Meilisearch).
- AI assists (suggested replies, sentiment, comp summary) as optional plugin.
- Monitoring dashboard (Grafana) + alerting.

---

## 11) Testing, QA & Acceptance Criteria

### 11.1 Test Matrix (samples)

- **Comms:** send SMS to test number → receive reply → both messages appear on timeline; STOP sets opt-out; delivery errors surface.
- **Calls:** inbound rings softphone UI; answer/decline; missed call creates task + sends auto-SMS.
- **Pipelines:** drag card to next stage; SLA timer resets; event emitted to n8n.
- **Sheets:** change KPI in Sheet → dashboard updates on next sync; conflicts resolved by policy.
- **API:** create contact via API → appears in UI; webhook subscribers receive signed event.

### 11.2 Acceptance Criteria (MVP)

- Able to add a Contact + Property; create Lead; move across stages.
- Send/receive SMS from app using Textgrid number.
- Dashboard loads with KPIs and pipeline summary.
- n8n receives `Lead.Created` and can update Lead via API.
- Daily backups produce restorable dumps.

---

## 12) Security, Compliance & Data Governance

- **Authentication:** local credentials + TOTP; lockout on repeated failures.
- **Authorization:** simple roles; audit log on writes and outbound comms.
- **PII Handling:** minimal storage; redact sensitive values in logs.
- **Transport Security:** TLS via Traefik/Let’s Encrypt for remote access; local-only allowed.
- **Comms Compliance:** SMS opt-in/out handling; store consent metadata; obtain A2P 10DLC brand/campaign approval as needed.
- **Email:** maintain domain authentication (SPF/DKIM/DMARC) for deliverability.
- **Backups & Retention:** encrypted restorable backups; policy-based purge for old recordings.

---

## 13) Risks, Assumptions, Open Questions

**Risks**

- Textgrid deliverability throttling if A2P setup incomplete.
- Email deliverability issues without proper DNS auth.
- Local machine failure without tested restores.

**Assumptions**

- Single user primary; occasional assistant later.
- One Textgrid long code is sufficient initially.
- Google Workspace available for Sheets & Drive.

**Open Questions**

- Do we want softphone in-browser (WebRTC) now or use call-forwarding to mobile?
- Which email provider/domain will be used for outbound reliability?
- How much offline capability is required (full PWA vs. basic cache)?

---

## 14) Appendices

### 14.1 Sample REST Endpoints

- `POST /api/contacts` → create contact
- `GET /api/contacts?phone=...` → search
- `POST /api/sms/send` → {contact\_id, body}
- `POST /api/leads` → create lead
- `PATCH /api/leads/{id}` → update stage
- `POST /api/webhooks/subscribe` → register subscriber
- `GET /api/kpis?date_from=&date_to=` → dashboard data

### 14.2 Webhook / Event Payload (example)

```json
{
  "event": "Lead.Created",
  "ts": "2025-08-08T14:05:00Z",
  "data": {
    "lead": {"id": "ld_123", "contact_id": "ct_456", "pipeline_id": "acq", "stage": "New"}
  },
  "signature": "<HMAC>"
}
```

### 14.3 Example n8n Flows

- **Lead Enrichment:** Trigger: `Contact.Created` → HTTP node to county records → update property tax info → tag lead "Owner Verified".
- **Morning KPI Digest:** 07:30 cron → call `/api/kpis` → format email → SMTP node to Operator.
- **Missed Call Playbook:** Trigger: `Call.Missed` → SMS node → Task create via API → delay 2h → second SMS.

### 14.4 .env Configuration (illustrative)

```
APP_ENV=prod
POSTGRES_URL=postgres://armcrm:***@db:5432/armcrm
REDIS_URL=redis://redis:6379/0
JWT_SECRET=***
TOTP_ISSUER=ArmCRM
TEXTGRID_ACCOUNT_SID=AC***
TEXTGRID_AUTH_TOKEN=***
TEXTGRID_NUMBER=+1XXXYYYZZZZ
SMTP_HOST=smtp.send.example
SMTP_USER=brandon@example.com
SMTP_PASS=***
IMAP_HOST=imap.example
GOOGLE_SERVICE_ACCOUNT_JSON_PATH=/secrets/gsheets.json
N8N_WEBHOOK_URL=https://n8n.local/webhook/armcrm-events
```

### 14.5 UI Sketch (Text)

- **Left Nav:** Dashboard, Contacts, Properties, Leads (Kanban), Activities, Campaigns, Tasks, Settings.
- **Top Bar:** Global search, Quick-add, Notifications.
- **Record Page Layout:** Left column (details, tags, custom fields); right column (timeline, tasks, files, related records).
- **Comms Tray:** Docked panel to send SMS/email; call control widget.

### 14.6 Offer Calculator Presets (example)

- **SFR:** MAO = ARV \* 0.70 − Rehab − 12k fees − Margin(10k).
- **Light Industrial:** MAO = ARV \* 0.80 − Rehab − 2% fees − Margin(\$X configurable).

---

## 15) Acceptance Test Script (Condensed)

1. Configure Textgrid/SMTP/Sheets in Settings.
2. Import 50 contacts via CSV; dedupe runs; 50 created.
3. Receive inbound SMS from test phone; Contact auto-creates; timeline shows message.
4. Send reply from CRM; delivery status updates.
5. Create Property; run Offer Calculator; attach to Lead; move across 3 stages.
6. n8n receives `Lead.Created` and updates tag; CRM reflects tag within 2s.
7. Dashboard widgets render correct counts and KPI chart for last 7 days.
8. Backup job runs; restore into fresh DB validates data parity.

---

## 16) Build Checklist (MVP)

-

---

### End of PRD

---

## 17) Technical Addendum — Implementation Guide + Code Templates (Developer‑Ready)

> **Design North Star:** "Stark HUD" aesthetics without the clutter — ultra‑lightweight, 120fps feel, instant nav, zero jank. GPU‑accelerated transforms, minimal repaints, optimistic UI. All code below is copy‑pasteable scaffolding.

### 17.1 Frontend Architecture

- **Framework:** Next.js (App Router) + TypeScript.
- **Styling:** TailwindCSS + shadcn/ui primitives; CSS variables for theme tokens; no CSS heavy filters.
- **Animation:** Framer Motion (spring transitions only; 120–200ms). Avoid box‑shadow animations.
- **Charts:** Recharts (lightweight) for KPIs; custom Canvas radial gauges.
- **State:** Zustand for UI/app state; TanStack Query for data fetching/cache.
- **Realtime:** WebSocket (native) or SSE for events (`SMS.Received`, `Call.Missed`, etc.).
- **Accessibility:** Headless UI patterns; focus ring + keyboard shortcuts (cmd/ctrl+k, g+d, g+l, g+c).

**Folder layout**

```
app/
  layout.tsx
  page.tsx                # Dashboard
  contacts/
    page.tsx
  leads/
    page.tsx              # Kanban
  settings/
    page.tsx
components/
  hud/
    RadialGauge.tsx
    KpiCard.tsx
    PipelineMini.tsx
  chat/
    ChatDock.tsx          # Texting UI
    MessageBubble.tsx
  common/
    TopBar.tsx
    QuickSwitcher.tsx
lib/
  api.ts                  # fetch wrapper
  ws.ts                   # websocket client
store/
  ui.ts                   # zustand store
  session.ts
styles/
  globals.css
```

### 17.2 HUD Theme & Tokens (Tailwind CSS)

Add to `globals.css` (or Tailwind config) — neon teal/cyan on deep slate, subtle bloom only.

```css
:root{
  --hud-bg:#0b0f14;           /* deep slate */
  --hud-panel:#0f1620;        /* panels */
  --hud-edge:#101926;         /* borders */
  --hud-accent:#19e3ff;       /* neon cyan */
  --hud-accent-2:#00ffa8;     /* aqua green */
  --hud-text:#d6e3f0;
  --hud-dim:#8aa0b4;
}
.bg-hud{ background: radial-gradient(1200px 600px at 60% 10%,#0d141d 0%,var(--hud-bg) 40%,#06080b 100%); }
.hud-card{ background: linear-gradient(180deg, rgba(16,25,38,.85) 0%, rgba(12,18,28,.85) 100%); border:1px solid #142235; }
.hud-glow{ box-shadow: 0 0 18px rgba(25,227,255,.18), inset 0 0 0 1px rgba(25,227,255,.06);} 
.hud-prim{ color:var(--hud-accent); }
.hud-grid{ background-image: linear-gradient(#122130 1px,transparent 1px),linear-gradient(90deg,#122130 1px,transparent 1px); background-size: 28px 28px; }
```

### 17.3 Dashboard (Next.js App Router) — skeleton

```tsx
// app/page.tsx
import { KpiCard } from "@/components/hud/KpiCard";
import PipelineMini from "@/components/hud/PipelineMini";
import RadialGauge from "@/components/hud/RadialGauge";
import { Suspense } from "react";

export default function Dashboard(){
  return (
    <main className="bg-hud min-h-screen text-[var(--hud-text)]">
      <div className="mx-auto max-w-7xl p-6 grid grid-cols-12 gap-4">
        <section className="col-span-12 grid grid-cols-12 gap-4">
          <KpiCard title="Leads Today" metricKey="leads_today" />
          <KpiCard title="Contact Rate" metricKey="contact_rate" suffix="%" />
          <KpiCard title="Offers Out" metricKey="offers_out" />
          <KpiCard title="Contracts Won" metricKey="contracts_won" />
        </section>
        <section className="col-span-8 hud-card hud-glow rounded-2xl p-4">
          <Suspense fallback={<div className="animate-pulse h-72"/>}>
            <PipelineMini />
          </Suspense>
        </section>
        <section className="col-span-4 hud-card rounded-2xl p-4 flex items-center justify-center">
          <RadialGauge value={82} label="Energy" subtitle="System Load" />
        </section>
      </div>
    </main>
  );
}
```

**KPI card with TanStack Query (fast, cached)**

```tsx
// components/hud/KpiCard.tsx
"use client";
import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { fetcher } from "@/lib/api";

export function KpiCard({title, metricKey, suffix}:{title:string; metricKey:string; suffix?:string}){
  const { data } = useQuery({ queryKey: ["kpi", metricKey], queryFn: () => fetcher(`/api/kpis/${metricKey}`), staleTime: 30_000 });
  const value = data?.value ?? 0;
  return (
    <motion.div layout className="col-span-3 hud-card rounded-2xl p-4 hud-glow">
      <div className="text-sm text-[var(--hud-dim)]">{title}</div>
      <div className="text-4xl font-semibold hud-prim">{value}{suffix ?? ""}</div>
    </motion.div>
  );
}
```

**Radial Gauge (Canvas, performant)**

```tsx
// components/hud/RadialGauge.tsx
"use client";
import { useEffect, useRef } from "react";
export default function RadialGauge({value,label,subtitle}:{value:number;label:string;subtitle?:string}){
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(()=>{
    const c = ref.current!; const ctx = c.getContext("2d")!; const dpr = window.devicePixelRatio||1; c.width=240*dpr; c.height=240*dpr; c.style.width="240px"; c.style.height="240px"; ctx.scale(dpr,dpr);
    ctx.clearRect(0,0,240,240); ctx.translate(120,120);
    // base ring
    ctx.strokeStyle = "#0d2a3f"; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(0,0,90,0,Math.PI*2); ctx.stroke();
    // progress
    const end = (Math.PI*2)*(value/100) - Math.PI/2; ctx.strokeStyle="#19e3ff"; ctx.lineWidth=10; ctx.beginPath(); ctx.arc(0,0,90,-Math.PI/2,end); ctx.stroke();
    // tick marks
    ctx.strokeStyle="#14324a"; for(let i=0;i<60;i++){ const a=i*(Math.PI*2/60)-Math.PI/2; const r1=95,r2=100; ctx.beginPath(); ctx.moveTo(r1*Math.cos(a),r1*Math.sin(a)); ctx.lineTo(r2*Math.cos(a),r2*Math.sin(a)); ctx.stroke(); }
    ctx.setTransform(1,0,0,1,0,0); // reset
  },[value]);
  return (
    <div className="text-center">
      <canvas ref={ref} className="hud-glow rounded-full"/>
      <div className="mt-2 text-sm text-[var(--hud-dim)]">{subtitle}</div>
      <div className="text-lg hud-prim font-medium -mt-1">{label}</div>
    </div>
  );
}
```

### 17.4 Texting Interface (Chat Dock)

**UX:** docked bottom-right panel, hotkey `t`, slide‑in 180ms. Threaded per Contact. Optimistic send, delivery states, STOP/START guardrails.

```tsx
// components/chat/ChatDock.tsx
"use client";
import { useEffect, useRef, useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { fetcher, poster } from "@/lib/api";
import { MessageBubble } from "./MessageBubble";

export default function ChatDock({contactId}:{contactId:string}){
  const qc = useQueryClient();
  const { data } = useQuery({ queryKey:["sms","thread",contactId], queryFn:() => fetcher(`/api/sms/thread?contact_id=${contactId}`), refetchInterval: 5000 });
  const [text,setText] = useState("");
  const send = useMutation({
    mutationFn: (body:string)=> poster(`/api/sms/send`,{contact_id:contactId, body}),
    onMutate: async (body)=>{
      await qc.cancelQueries({queryKey:["sms","thread",contactId]});
      const prev = qc.getQueryData<any>(["sms","thread",contactId]);
      qc.setQueryData(["sms","thread",contactId], (old:any)=>({ ...old, messages:[...(old?.messages||[]), { id:"tmp-"+Date.now(), body, direction:"out", status:"queued", sent_at:new Date().toISOString() }] }));
      return {prev};
    },
    onError: (_e,_v,ctx)=> ctx?.prev && qc.setQueryData(["sms","thread",contactId],ctx.prev),
    onSettled: ()=> qc.invalidateQueries({queryKey:["sms","thread",contactId]}),
  });
  return (
    <div className="fixed right-4 bottom-4 w-[380px] rounded-2xl hud-card hud-glow shadow-xl flex flex-col">
      <div className="px-4 py-3 border-b border-[#142235] flex items-center justify-between">
        <div className="font-medium hud-prim">Messages</div>
      </div>
      <div className="p-3 h-80 overflow-y-auto space-y-2">
        {(data?.messages||[]).map((m:any)=> <MessageBubble key={m.id} msg={m}/>) }
      </div>
      <form className="p-3 border-t border-[#142235] flex gap-2" onSubmit={e=>{e.preventDefault(); if(text.trim()) send.mutate(text.trim()); setText("");}}>
        <input className="flex-1 bg-transparent outline-none text-sm placeholder-[var(--hud-dim)]" value={text} onChange={e=>setText(e.target.value)} placeholder="Type a message…"/>
        <button className="px-3 py-1 rounded-md border border-cyan-400 text-cyan-300 hover:bg-cyan-500/10" disabled={send.isPending}>Send</button>
      </form>
    </div>
  );
}
```

```tsx
// components/chat/MessageBubble.tsx
export function MessageBubble({msg}:{msg:any}){
  const mine = msg.direction === "out";
  return (
    <div className={`flex ${mine?"justify-end":"justify-start"}`}>
      <div className={`max-w-[80%] px-3 py-2 rounded-xl text-sm ${mine?"bg-[#103144] text-cyan-100":"bg-[#0f1b28] text-[var(--hud-text)]"}`}>
        <div>{msg.body}</div>
        <div className="text-[10px] opacity-60 mt-1">{new Date(msg.sent_at).toLocaleTimeString()} {mine && msg.status?`· ${msg.status}`:""}</div>
      </div>
    </div>
  );
}
```

**API helper**

```ts
// lib/api.ts
export async function fetcher(url:string){ const r = await fetch(url,{credentials:"include"}); if(!r.ok) throw new Error(await r.text()); return r.json(); }
export async function poster(url:string, body:any){ const r = await fetch(url,{method:"POST", headers:{"Content-Type":"application/json"}, credentials:"include", body: JSON.stringify(body)}); if(!r.ok) throw new Error(await r.text()); return r.json(); }
```

### 17.5 Backend (FastAPI) — SMS, Webhooks, Realtime

**Provider abstraction**

```py
# app/providers/textgrid.py
import httpx, os

BASE_URL = os.getenv("TEXTGRID_BASE_URL", "https://api.textgrid.example/v1")
ACCOUNT_SID = os.getenv("TEXTGRID_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TEXTGRID_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TEXTGRID_NUMBER")

class TextgridClient:
    def __init__(self):
        self.auth = (ACCOUNT_SID, AUTH_TOKEN)
        self.client = httpx.AsyncClient(timeout=10)

    async def send_sms(self, to: str, body: str) -> dict:
        payload = {"from": FROM_NUMBER, "to": to, "body": body}
        # TODO: confirm exact endpoint/fields with Textgrid docs
        r = await self.client.post(f"{BASE_URL}/messages", json=payload, auth=self.auth)
        r.raise_for_status()
        return r.json()
```

**Router for sending SMS**

```py
# app/routes/sms.py
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.providers.textgrid import TextgridClient
from app.db import create_sms_message

router = APIRouter(prefix="/api/sms", tags=["sms"])

class SendSMS(BaseModel):
    contact_id: str
    body: str

@router.post("/send")
async def send(payload: SendSMS, tg: TextgridClient = Depends(TextgridClient)):
    contact = await get_contact(payload.contact_id)
    if not contact or not contact.phone:
        raise HTTPException(400, "Contact has no phone")
    res = await tg.send_sms(contact.phone, payload.body)
    msg = await create_sms_message(contact_id=payload.contact_id, body=payload.body,
                                   direction="out", provider_sid=res.get("sid"), status=res.get("status","queued"))
    await publish_event("SMS.Sent", {"message_id": str(msg.id)})
    return {"ok": True, "id": str(msg.id)}
```

**Webhook for incoming SMS**

```py
# app/routes/webhooks_textgrid.py
from fastapi import APIRouter, Request
from app.db import upsert_contact_by_phone, create_sms_message
from app.realtime import publish_event

router = APIRouter(prefix="/api/webhooks/textgrid", tags=["webhooks"]) 

@router.post("/sms")
async def inbound_sms(req: Request):
    payload = await req.json()
    # TODO: verify signature per Textgrid docs (HMAC with AUTH_TOKEN typically)
    from_ = payload.get("from"); body = payload.get("body"); sid = payload.get("sid")
    contact = await upsert_contact_by_phone(from_)
    msg = await create_sms_message(contact_id=contact.id, body=body, direction="in", provider_sid=sid, status="received")
    await publish_event("SMS.Received", {"contact_id": str(contact.id), "message_id": str(msg.id)})
    return {"ok": True}
```

**Realtime events (Redis pub/sub + WebSocket)**

```py
# app/realtime.py
import json, asyncio, aioredis
from fastapi import APIRouter, WebSocket

router = APIRouter()
redis = None

async def _redis():
    global redis
    if not redis:
        redis = await aioredis.from_url("redis://redis:6379/0")
    return redis

async def publish_event(event: str, data: dict):
    r = await _redis()
    await r.publish("events", json.dumps({"event": event, "data": data}))

@router.websocket("/ws")
async def ws(ws: WebSocket):
    await ws.accept()
    r = await _redis()
    psub = r.pubsub(); await psub.subscribe("events")
    try:
        async for msg in psub.listen():
            if msg["type"] == "message":
                await ws.send_text(msg["data"].decode())
    finally:
        await psub.unsubscribe("events")
```

### 17.6 Database (SQLAlchemy)

```py
# app/models.py
from sqlalchemy.orm import declarative_base, mapped_column, Mapped
from sqlalchemy import String, Text, DateTime
from datetime import datetime
import uuid

Base = declarative_base()

def uid(): return str(uuid.uuid4())

class Contact(Base):
    __tablename__ = "contacts"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    first_name: Mapped[str|None] = mapped_column(String(80))
    last_name:  Mapped[str|None] = mapped_column(String(80))
    phone:      Mapped[str|None] = mapped_column(String(24), index=True)
    email:      Mapped[str|None] = mapped_column(String(160), index=True)

class SMSMessage(Base):
    __tablename__ = "sms_messages"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    contact_id: Mapped[str] = mapped_column(String, index=True)
    body: Mapped[str] = mapped_column(Text)
    direction: Mapped[str] = mapped_column(String(3))  # 'in' | 'out'
    provider_sid: Mapped[str|None] = mapped_column(String(64))
    status: Mapped[str|None] = mapped_column(String(24))
    sent_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
```

### 17.7 Docker Compose (prod‑lean)

```yml
version: "3.9"
services:
  web:
    build: ./web
    env_file: .env
    depends_on: [api]
  api:
    build: ./api
    env_file: .env
    depends_on: [db, redis]
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: armcrm
      POSTGRES_PASSWORD: armcrm
      POSTGRES_DB: armcrm
    volumes: ["pgdata:/var/lib/postgresql/data"]
  redis:
    image: redis:7
  n8n:
    image: n8nio/n8n:latest
    env_file: .env
  proxy:
    image: traefik:v3
    command: ["--providers.docker=true","--entrypoints.web.address=:80","--entrypoints.websecure.address=:443","--certificatesresolvers.le.acme.tlschallenge=true","--certificatesresolvers.le.acme.email=ops@example.com","--certificatesresolvers.le.acme.storage=/letsencrypt/acme.json"]
    ports: ["80:80","443:443"]
    volumes: ["/var/run/docker.sock:/var/run/docker.sock:ro","letsencrypt:/letsencrypt"]
volumes:
  pgdata:
  letsencrypt:
```

### 17.8 Performance Budget & Tuning

- **Nav/Transitions:** 120–200ms spring; only transform/opacity. Avoid layout‑thrashing properties.
- **TTI:** < 1s on M2/Chrome with warm cache; < 2s cold.
- **API:** p95 < 200ms; index by phone/email; use `LIMIT 50` on list views.
- **Bundles:** Route‑splitting; no moment.js; prefer dayjs.
- **Images:** `next/image` with AVIF/WebP; lazy load below fold.
- **WebSocket:** keep single connection; fan out client‑side.

### 17.9 Keyboard Map (power‑user)

- `Cmd/Ctrl + K`: quick switcher.
- `G D`: Dashboard, `G C`: Contacts, `G L`: Leads, `G S`: Settings.
- `T`: toggle Chat Dock, `N`: quick add task/contact.

### 17.10 Example OpenAPI (excerpt)

```yaml
paths:
  /api/sms/send:
    post:
      summary: Send SMS via Textgrid
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [contact_id, body]
              properties:
                contact_id: { type: string }
                body: { type: string, maxLength: 1600 }
      responses:
        '200': { description: OK }
```

### 17.11 E2E Test (Playwright) — send SMS path

```ts
import { test, expect } from '@playwright/test';

test('send sms from chat dock', async ({ page }) => {
  await page.goto('http://localhost:3000/contacts/ct_123');
  await page.keyboard.press('t');
  await page.getByPlaceholder('Type a message…').fill('Test from Playwright');
  await page.getByRole('button', {name: 'Send'}).click();
  await expect(page.locator('text=queued')).toBeVisible();
});
```

### 17.12 n8n: Missed‑Call Recovery Flow (high‑level)

- **Trigger:** Webhook `/n8n/call-missed` (from `Call.Missed` event).
- **Nodes:** Delay (2m) → HTTP `POST /api/sms/send` with template → Create Task via `POST /api/tasks` → If reply within 2h, close task.

### 17.13 Ops Runbook (essentials)

- Rotate `TEXTGRID_AUTH_TOKEN` quarterly; restart `api`.
- Nightly `pg_dump` to encrypted volume; keep 30 days.
- Alert on WebSocket disconnect storm (>10 in 60s) → restart `api`.

---

*End Technical Addendum*

---

## 18) AI/LLM & Agent Orchestration — "Jarvis Layer"

### 18.0 Objectives
- Embed an **autonomous-but-gated AI layer** that reads CRM events (SMS/Email/Calls/Stages), classifies intent, drafts or sends responses, places **outbound voice calls** (via **Vapi** or equivalent), monitors workflows/KPIs, and suggests or executes improvements.
- Allow **model choice** via **OpenRouter** (multi‑provider routing) with fallbacks (local Ollama optional). Keep all actions auditable, reversible, and rate‑limited.

### 18.1 High-Level Architecture (Jarvis services)
```
[Event Bus (Redis/pubsub)] ──▶ [Agent Orchestrator (FastAPI worker)] ──▶ [LLM Router (OpenRouter)]
                                        │                                        │
                                        ├──▶ [Tool Runtime (CRM Tools, n8n, Email, Textgrid)]
                                        │
                                        ├──▶ [Voice Agent (Vapi adapter)]
                                        │
                                        └──▶ [Memory Store (pgvector) & Knowledge Packs]
```
**Agent Orchestrator** subscribes to CRM events (e.g., `SMS.Received`, `Email.Received`, `Lead.StageChanged`), constructs a decision prompt with context (contact profile, recent thread, compliance rules, working hours), calls **LLM Router** for a **decision** (classify → ignore/draft/auto‑send/escalate/call), and then executes tools accordingly. All actions produce new events and audit entries.

### 18.2 Core Agent Capabilities
- **Message Triage**: classify inbound SMS/Email (spam, DNC, lead, seller intent, appointment, buyer inquiry). Confidence‑gated (`p >= 0.8` → auto act; else draft + notify).
- **Auto‑Reply**: generate short, on‑brand replies; include opt‑out language where required. Respect `DNC`/STOP.
- **Voice Outbound**: create call via Vapi with a scripted prompt, pass CRM context; log transcript; summarize and update Lead.
- **Workflow Monitor**: watch SLAs (e.g., New → Contacted ≤ 24h), stage stagnation, task overload; auto‑create nudges/tasks; propose automation fixes to n8n.
- **KPI Analyst**: daily evaluate funnel metrics; flag anomalies (e.g., reply rate ↓ 30% WoW); propose experiments (template A/B, throttle change).
- **Knowledge Retrieval**: RAG over internal docs/templates/objection handling; per‑contact memory (embeddings via OpenRouter or local embeddings model); store session summaries.
- **Claude Code / MCP**: expose CRM as a **Model Context Protocol** server so your existing Claude agents can call first‑class tools.

### 18.3 Provider Strategy
- **OpenRouter** as **LLM Router** (models by task):
  - `LLM_CLASSIFY`: fast, cheap model.
  - `LLM_REPLY`: balanced quality.
  - `LLM_REASON`: higher‑IQ model for planning.
  - `LLM_VOICE_PROMPT`: concise system instructions for Vapi.
- Optional **Ollama**/local models when offline; fall back on failure.

### 18.4 Guardrails & Policy
- **Action Gate**: `AUTO`, `DRAFT`, `ESCALATE` with per‑channel confidence thresholds.
- **Hours Policy**: quiet hours → delay send; emergencies override (configurable).
- **DNC/Compliance**: maintain consent flags; LLM cannot override DNC; templates include opt‑out.
- **Rate Limiting**: per contact/channel and global burst caps.
- **Explainability**: capture model reasoning summary (no raw chain‑of‑thought), inputs, outputs, and tool calls in `agent_audit` table.

### 18.5 Data Structures (new)
- **AgentAudit**(id, at, event, decision, confidence, model, prompt_hash, tool_calls[], result_summary)
- **Embedding**(id, owner_type, owner_id, vector, chunk, source, created_at) — pgvector index
- **AutomationRule**(id, trigger, condition_json, action_json, enabled)

### 18.6 New Events
- `Agent.Decision`, `Agent.AutoReplied`, `Agent.Drafted`, `Agent.Escalated`, `Agent.CallPlaced`, `Agent.SummaryReady`, `Agent.AnomalyDetected`.

### 18.7 API (new endpoints)
- `POST /api/agents/decide` → { event_id } → returns decision + action.
- `POST /api/agents/act` → { action, payload } → executes tool; returns result.
- `POST /api/agents/voice-call` → { contact_id, script_id? } → initiates Vapi.
- `GET /api/agents/suggestions` → dashboard improvements.

---

### 18.8 OpenRouter Client (FastAPI) — streaming + tool schema
```py
# app/llm/openrouter.py
import os, httpx, asyncio
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE = os.getenv("OPENROUTER_BASE","https://openrouter.ai/api/v1")

async def chat(messages, model: str, tools: list|None=None, stream: bool=False):
    headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type":"application/json"}
    payload = {"model": model, "messages": messages}
    if tools: payload["tools"] = tools
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.post(f"{BASE}/chat/completions", json=payload, headers=headers)
        r.raise_for_status()
        return r.json()

TOOL_SPEC = [
  {
    "type":"function",
    "function":{
      "name":"crm_send_sms",
      "description":"Send compliant SMS to a contact by contact_id.",
      "parameters":{
        "type":"object","required":["contact_id","body"],
        "properties":{
          "contact_id":{"type":"string"},
          "body":{"type":"string","maxLength":480}
        }
      }
    }
  },
  {
    "type":"function",
    "function":{
      "name":"crm_create_task",
      "description":"Create a follow-up task.",
      "parameters":{
        "type":"object","required":["title","due_at"],
        "properties":{
          "title":{"type":"string"},
          "due_at":{"type":"string","format":"date-time"}
        }
      }
    }
  }
]
```

**Decision prompt**
```py
SYSTEM = """
You are Jarvis, an operations agent for a real-estate CRM. Decide how to handle the inbound item.
Options: AUTO_REPLY (short text), DRAFT_REPLY, ESCALATE, PLACE_CALL, IGNORE.
Respect DNC and quiet hours. Use tools only when confident.
Return a JSON with fields: action, confidence (0..1), rationale (short).
"""
```

**Decision handler**
```py
# app/agents/triage.py
from app.llm.openrouter import chat, TOOL_SPEC

async def decide_for_inbound(contact, thread, kpis):
    messages=[{"role":"system","content":SYSTEM},
              {"role":"user","content":f"Contact: {contact}
Recent: {thread[-5:]}
KPIs: {kpis}"}]
    res = await chat(messages, model=os.getenv("LLM_CLASSIFY","qwen-2.5-7b-instruct"))
    choice = res["choices"][0]["message"]["content"]
    # parse JSON from content; validate action + confidence
    return parse_decision(choice)
```

---

### 18.9 Tool Runtime (bridging LLM tool-calls → CRM)
```py
# app/agents/tools.py
from app.routes.sms import send as api_send_sms
from app.routes.tasks import create_task

async def call_tool(name: str, args: dict):
    if name == "crm_send_sms":
        return await api_send_sms(args)  # args: {contact_id, body}
    if name == "crm_create_task":
        return await create_task(args)
    raise ValueError(f"Unknown tool {name}")
```

### 18.10 Embeddings / Memory (pgvector)
```sql
-- migration: enable pgvector and index
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE embeddings(
  id uuid primary key default gen_random_uuid(),
  owner_type text not null,
  owner_id uuid not null,
  source text not null,
  chunk text not null,
  vector vector(1536) not null,
  created_at timestamptz default now()
);
CREATE INDEX ON embeddings USING ivfflat (vector vector_cosine_ops);
```

```py
# app/llm/embeddings.py
async def upsert_chunks(owner_type, owner_id, texts:list[str]):
    # Call OpenRouter embeddings endpoint for chosen model (e.g., text-embedding-3-large equivalent)
    # TODO: confirm exact embeddings path/model name in OpenRouter
    pass
```

---

### 18.11 Voice Agent (Vapi) — outbound call
```ts
// api/vapi.ts (Node)
import fetch from "node-fetch";
const VAPI_KEY = process.env.VAPI_API_KEY!;

export async function placeCall({to, crmContext}:{to:string;crmContext:any}){
  // TODO: confirm Vapi REST endpoint/fields with docs
  const r = await fetch("https://api.vapi.example/calls",{
    method:"POST",
    headers:{"Authorization":`Bearer ${VAPI_KEY}`,"Content-Type":"application/json"},
    body: JSON.stringify({
      to,
      assistant: {
        model: process.env.LLM_VOICE_MODEL || "gpt-4o-mini", // via OpenRouter compatible voice if supported
        systemPrompt: `You are Jarvis calling about the property at ${crmContext.property?.address}. Be concise, polite, ask one question at a time. If owner asks to stop, apologize and end.`
      },
      metadata: { leadId: crmContext.lead?.id }
    })
  });
  if(!r.ok) throw new Error(await r.text());
  return r.json();
}
```

**Webhook receiver for call transcript → summary → CRM update**
```py
# app/routes/webhooks_vapi.py
@router.post("/api/webhooks/vapi/call")
async def vapi_call(req: Request):
    payload = await req.json()
    # fields: status, to, from, transcript, recording_url (check Vapi docs)
    if payload.get("transcript"):
        summary = await summarize_transcript(payload["transcript"])  # LLM summarize
        await create_note(lead_id=payload["metadata"]["leadId"], text=summary)
    return {"ok": True}
```

---

### 18.12 MCP Server (Claude Code) — expose CRM tools
```ts
// mcp/server.ts
import { Server } from "@modelcontextprotocol/sdk/server";
const server = new Server({ name: "armcrm-mcp", version: "0.1.0" });

server.tool("crm.searchContacts", {
  description: "Search contacts by phone/email/name",
  inputSchema: { type:"object", properties:{ q:{type:"string"} }, required:["q"] }
}, async ({ q }) => {
  const res = await fetch(`http://api:8000/api/contacts?q=${encodeURIComponent(q)}`, {headers:{"x-api-key":process.env.MCP_API_KEY!}});
  return await res.json();
});

server.tool("crm.sendSms", {
  description: "Send SMS via Textgrid",
  inputSchema: { type:"object", properties:{ contact_id:{type:"string"}, body:{type:"string"} }, required:["contact_id","body"] }
}, async ({ contact_id, body }) => {
  const r = await fetch(`http://api:8000/api/sms/send`,{method:"POST", headers:{"Content-Type":"application/json","x-api-key":process.env.MCP_API_KEY!}, body: JSON.stringify({contact_id, body})});
  return await r.json();
});

server.start();
```

> With this MCP server registered in Claude Code, your existing agents can call `crm.*` tools directly and act on ArmCRM in a governed way.

---

### 18.13 Agent Console (UI)
- **Panels:** Live event stream, Drafts queue, Auto‑acted log, Anomalies, KPI insights.
- **Controls:** Per‑channel `AUTO/DRAFT/OFF`, confidence sliders, quiet hours, escalation recipients.
- **Visuals:** token stream status, tool‑call breadcrumbs, time saved metric.

**React stub**
```tsx
// components/agent/Console.tsx
export default function AgentConsole(){
  return (
    <div className="grid grid-cols-12 gap-4">
      <section className="col-span-8 hud-card rounded-2xl p-4">{/* Live Stream */}</section>
      <section className="col-span-4 space-y-4">
        <div className="hud-card p-4 rounded-2xl">{/* Controls */}</div>
        <div className="hud-card p-4 rounded-2xl">{/* Anomalies */}</div>
      </section>
    </div>
  );
}
```

---

### 18.14 Tests & Acceptance (AI)
- **T1 — Triage Accuracy:** ≥ 90% precision on AUTO decisions across 200 labeled inbound messages.
- **T2 — Guardrails:** DNC respected in 100% simulations; quiet hours delay verified.
- **T3 — Voice Call Log:** Transcript stored, summary created, Lead updated in < 60s after call end.
- **T4 — KPI Anomaly:** Synthetic dip triggers `Agent.AnomalyDetected` and surfaces suggestion.

---

## 19) New Configuration (.env)
```
OPENROUTER_API_KEY=or_***
LLM_CLASSIFY=qwen-2.5-7b-instruct
LLM_REPLY=gpt-4o-mini
LLM_REASON=claude-3-5-sonnet
LLM_VOICE_MODEL=gpt-4o-mini
VAPI_API_KEY=va_***
PGVECTOR=1
```

---

## 20) Risks/Notes (AI)
- Model drift → periodic eval set refresh.
- Voice vendor API changes (Vapi) → keep adapter thin with contract tests.
- Embeddings PII: chunk + store minimal necessary text; encrypt sensitive content at rest.

---


