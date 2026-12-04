# 00-charter · DailyFootsteps
<!-- template จาก Knowlege Storage/Beans v3 -->

## Summary and document purpose

- **เอกสารนี้มีไว้ทำอะไร:** charter ไฟล์เดียวของโปรเจกต์ บอกภาพใหญ่ว่า product คืออะไร ทำเพื่อใคร ทำอะไร ทำเมื่อไหร่
- **บันทึกเรื่องอะไร:** เนื้อหา PRD เดิมของ Amie (ย้ายมาทั้งก้อนตาม D-012) + หมวดสุดท้ายคือขอบเขต 3 แบบ
- **ใครแก้ได้:** เนื้อหาเป็นของ Amie · DF-Golgi แก้ตามมติเท่านั้น และจดเลขมติตรงจุดที่แก้
- **สรุปตอนนี้:** Phase 1 (MVP เก็บข้อมูลในเครื่อง) · Process ขั้น Production (D-014) · ขอบเขต 3 แบบ Golgi ร่าง รอ Amie ยืนยัน (Q-006)

> แก้หลังฉบับแรก: D-012 ย้ายจาก `PRD.md` (ทั้งไฟล์) · D-013 มติข้อ 5 ย้ายไป `_DECISIONS.md` (ข้อ 5) · D-014 ชื่อ Phase (ข้อ 7) · D-018 Progress ย้ายไป `latest-status.md` (ข้อ 7) · D-017 ขอบเขตคลังศัพท์ (ขอบเขต 3 แบบ) · ข้อความที่ยกเลิกให้ขีดฆ่า ~~แบบนี้~~ แล้วบอกเลขมติ
> เนื้อหาด้านล่างเป็นภาษาอังกฤษตาม PRD เดิม · ลิงก์ในเนื้อหาเดิมยังชี้ path เดิม

---

# PRD — DailyFootsteps (เนื้อหาเดิม)

> **Living document.** Update this whenever scope, epics, flow, or decisions change.
> Keep the *Change Log* at the bottom current. This is the single source of truth for
> what we are building and why.

- **Product:** DailyFootsteps — a daily language-practice web app
- **Owner:** Amy
- **Status:** Prototype phase
- **Last updated:** 2026-08-08
- **Design system:** [amies_design_system](https://github.com/AmySalami/amies_design_system) (tokens are the single source of truth — no hardcoded colors/sizes)
- **Repo:** https://github.com/AmySalami/Daily-footsteps.git

---

## 1. Vision

A calm, daily habit for improving language skills through **active production**, not passive
drills. Every day the learner picks something from their own world (their "workspace") and
**describes it or tells a story about it** — by writing or speaking. An AI coach reviews the
work, corrects it, scores it, and turns it into a personal vocabulary list. Consistency is
rewarded with a growing trail of **footsteps**.

**Languages at launch:** German 🇩🇪 and English 🇬🇧.

**Core belief:** you learn a language faster by *producing* it about things you actually care
about, and by coming back every single day.

---

## 2. Target user

- Self-directed learners improving German and/or English.
- Comfortable with a browser; want a low-friction daily ritual (2–10 min).
- Motivated by streaks and visible progress.

---

## 3. Core user flow

1. Open the web → land **directly on the writing page** (no language picking required first).
2. The user **names their topic** in a Title field (their own "stuff"), or taps **🎲 Shuffle** to pull a random item from their **workspace** when they don't know what to write about.
3. The user **writes or speaks** freely — describing the topic or telling a story about it.
4. Language is set by tapping a **language tag**, or — if none is chosen — **auto-detected from the text** on submit.
5. On finish, the **AI coach reviews**: corrections + suggestions.
6. AI gives a **score** and generates a **vocabulary table** (word · meaning · how to use · type · example sentence).
7. Completing the day extends the **cat-paw footsteps** streak for that language.

All learner data lives in **local storage** (workspace, exercises, scores, vocab, streaks).
The only server component is a thin AI proxy (production phase).

---

## 4. Epics

| # | Epic | Delivers |
|---|------|----------|
| **E1** | Foundation & Design System | Scaffold, amies design-system tokens wired in, layout shell, local-storage service |
| **E2** | Home = Practice page | Writing-first landing; compact per-language streak chips that double as language tags; language auto-detected on submit if not chosen |
| **E3** | Workspace ("my stuff") | Add / edit / remove the items **Shuffle** draws from |
| **E4** | Exercise Engine | User names the topic (Title); optional **🎲 Shuffle** pulls a workspace item; write freely (describe or story) |
| **E5** | Writing & Speaking Input | Text editor + Web Speech API voice input + submit |
| **E6** | AI Review & Scoring | Corrections, suggestions, and a score; persisted locally |
| **E7** | Vocabulary Builder | AI vocab table (word · meaning · usage · type · example), saved & reviewable per language |
| **E8** | Streak & Progress (Footsteps) | **Cat-paw** footprints visual + streak logic per language |
| **E9** | Backend AI Proxy | Thin server holding the API key, forwarding review/vocab requests (the only server piece) |

**Engine is built once and parameterized by language** (E4–E7). Only prompts and labels differ
between DE and EN — no duplicated logic.

---

## 5. Decisions (locked)

> **ย้ายไป `beans/_DECISIONS.md` แล้ว (D-013):** AI backend = D-001 · Launch languages = D-002 · Data storage = D-003 · Prototype AI = D-004 · Production stack = D-005 · ตารางเดิมด้านล่างขีดฆ่าไว้ อ้างอิงเลขมติแทน

| Decision | Choice | Notes |
|----------|--------|-------|
| ~~AI backend~~ | ~~**Thin backend proxy**~~ | ~~Holds the API key; forwards review/vocab calls. Only server piece.~~ |
| ~~Launch languages~~ | ~~**German + English**~~ | ~~Both from day one, shared engine.~~ |
| ~~Data storage~~ | ~~**Local storage**~~ | ~~All learner data client-side.~~ |
| ~~Prototype AI~~ | ~~**Mocked**~~ | ~~Canned/heuristic responses so the full flow is clickable before the proxy exists.~~ |
| ~~Production stack~~ | ~~**React + TypeScript + Vite**~~ | ~~Component-based, typed, hash-routed SPA; consumes DS CSS tokens; env-driven proxy base URL.~~ |

## 6. Open questions

> **ย้ายไป `beans/_QUESTIONS.md` (D-013):** workspace มีรูป = Q-010 · scoring rubric = Q-011 · auth / sync = Q-012 · เรื่อง Voice ยังอยู่ที่นี่ (PRD ตอบไว้แล้วว่า "acceptable for now")

- Workspace items: text-only, or images too? (Prototype = text + optional emoji/photo slot.)
- Voice: Web Speech API is strong in Chrome/Edge, weak in Firefox/Safari — acceptable for now.
- Scoring rubric: what dimensions (grammar, vocabulary range, fluency)? To be defined with real AI.
- Auth / multi-device sync: out of scope until after local-storage MVP.

---

## 7. Phasing

### ~~Phase 0 — Prototype (current)~~ → Phase 0 = Research prototype (`prototype/`) · จบแล้ว (D-014)
Clickable, single-page, vanilla HTML/CSS/JS. Design-system tokens. **Mock AI.** Local storage.
Goal: *feel the end-to-end experience* and validate the flow before committing to production build.

Prototype covers: Language Hub → Workspace → Exercise (describe/story) → write **or** speak →
mock review + score → vocab table → footsteps streak.

### ~~Phase 1+ — Production~~ → Phase 1 = MVP เก็บข้อมูลในเครื่อง (E1–E9 + merge คลังศัพท์ D-017) · Process ขั้น Production (D-014)
Build each epic properly. Introduce the E9 AI proxy, real review/scoring/vocab, hardened
storage, and polish. Sequenced roughly: E1 → E9 (stub) → E3 → E4 → E5 → E6 → E7 → E2 → E8.
A dedicated **UI polish pass** happens after E9 (not a new epic — a phase).

~~**Progress:**~~ → **ย้ายไป `latest-status.md` (D-018)** · รายการด้านล่างคือสถานะ ณ 2026-08-08 เก็บไว้เป็นประวัติ ไม่อัปเดตที่นี่แล้ว
- ✅ **E1 — Foundation & Design System** — React + TS + Vite scaffold; DS tokens + fonts wired; typed
  `localStorage` layer with seeding + versioning/migration (`src/lib/storage.ts`); hash router + app
  shell; reusable UI primitives (`Button`, `Card`, `Badge`, `Tag`, `Paw`, `PawTrail`); env-driven
  proxy config (`VITE_API_BASE`). Prototype preserved under `/prototype`.
- ✅ **E3 — Workspace CRUD** — add / edit (inline) / remove workspace items per language, persisted via
  storage mutations (`addWorkspaceItem` / `updateWorkspaceItem` / `removeWorkspaceItem`); shared
  `ItemForm` (add + edit) with emoji picker; reusable `toast` + `Toaster`. Verified: CRUD, persistence
  across reload, per-language isolation.
- ✅ **E2 + E4 + E5 — Core writing loop** — Practice page (`StreakStrip` + `Editor` → `ReviewResult`):
  title + 🎲 Shuffle (pulls from workspace), language tag or **auto-detect on submit** (`detectLang`),
  textarea with docked **Speak** (`useSpeech`, Web Speech API) + word count. On finish, a typed
  **mock AI** (`mockAI.ts`, same `Review` shape the real proxy will return) scores, suggests, polishes,
  and extracts vocab; `recordExercise` persists exercise + deduped vocab + streak in one update.
  Verified: shuffle, EN/DE auto-detect, review/score/localized suggestions, vocab table, paw streak,
  reset. **AI still mocked** — E9/E6 swap it for the real proxy.
- ✅ **E7 — Vocabulary collection** — per-language browsing page: language switch with live counts,
  search filter (word/meaning), newest-first table (word · type · meaning · usage · example), and
  empty states. Reads the vocab the writing loop saves.
- ✅ **E9 + E6 — AI proxy + real review** — thin Express + Anthropic-SDK proxy (`server/`) holding the
  API key; `POST /review` returns a typed `Review` via **structured outputs** on **`claude-opus-5`**.
  Frontend `aiClient.reviewExercise()` calls the proxy when `VITE_API_BASE` is set and **falls back to
  the mock** on any failure (no proxy, no key, network/CORS error), signalled in the UI. Verified:
  proxy `/health` + validation + keyless 503; end-to-end call from the app (CORS preflight → POST →
  503 → graceful mock fallback). The successful-LLM path needs the user's key and was not exercised.

---

## 8. Success signals (early)

- Learner returns on consecutive days (streak length).
- Exercises completed per week.
- Vocabulary entries saved and revisited.

---

## Change Log

> ประวัติ PRD ก่อนเข้า Beans (อ่านอย่างเดียว) · มติในนี้ย้ายเข้า `beans/_DECISIONS.md` แล้ว (D-006 ถึง D-010) · ประวัติต่อจากนี้อยู่ใน `latest-status.md` (Timeline) และ `_DECISIONS.md`

- **2026-08-08** — **E9 + E6 (AI proxy + real review) built.** Thin Express/Anthropic-SDK proxy in `server/` (`POST /review`, structured outputs, `claude-opus-5`); frontend calls it via `VITE_API_BASE` with graceful mock fallback. Verified proxy health/validation and end-to-end fallback in-browser (real LLM path needs the user's key). **The whole app now runs on real AI when a key is supplied — mock only as fallback.**
- **2026-08-08** — **E7 (Vocabulary collection) built.** Per-language browsing page with search filter, newest-first table, live counts, and empty states. Verified in-browser (list, search, language switch, migration of prior data).
- **2026-08-08** — **Core writing loop (E2 + E4 + E5) built.** Practice page with title + Shuffle, language tag / auto-detect, editor + Speak, and full review (score, localized suggestions, polished text, vocab table, paw streak) on a typed mock AI. Exercise/vocab/streak persistence in one storage update. Verified in-browser incl. EN/DE auto-detect. AI remains mocked pending E9/E6.
- **2026-08-08** — **E3 (Workspace CRUD) built.** Add / edit / remove workspace items per language through typed storage mutations; shared add/edit form with emoji picker; reusable toast. Verified in-browser (CRUD, persistence, language isolation).
- **2026-08-08** — **E1 (Foundation) built.** Production stack locked: **React + TypeScript + Vite**. Scaffold, design-system wiring, typed storage layer (seed + versioning), hash routing, app shell, and reusable UI primitives in place and building clean (`tsc` + `vite build`). Prototype moved to `/prototype`.
- **2026-08-08** — Flow revision after prototype review: home is now the **writing page** (no upfront language choice); user **names the topic** in a Title (🎲 Shuffle pulls from workspace); language chosen via **tag or auto-detected** on submit; streak visual changed to **cat-paw footprints** with a compact horizontal per-language layout.
- **2026-08-08** — Initial PRD. Epics E1–E9 defined. Decisions locked: thin AI proxy, DE+EN at launch, local storage, mocked AI for the prototype. Prototype phase started.


---

## ขอบเขต 3 แบบ (ต้องแยกกันเสมอ)

> Golgi ร่างจาก PRD + มติ 4 ธ.ค. 2026 · ทุกแถว **รอยืนยัน (Q-006)** เว้นแต่มีเลขมติ

### ขอบเขตที่ **อยู่** ในโปรเจกต์นี้

- ฝึกเขียน / พูดภาษาทุกวัน เรื่องจาก workspace ของผู้ใช้ (E2 · E4 · E5)
- ภาษาเยอรมัน + อังกฤษ (D-002)
- Workspace เพิ่ม / แก้ / ลบ ต่อภาษา (E3)
- AI review: แก้ · แนะนำ · ให้คะแนน · ผ่าน proxy มี mock สำรอง (E6 · E9 · D-001 · D-010)
- คลังคำศัพท์ต่อภาษา (E7)
- streak รอยเท้าแมวต่อภาษา (E8 · D-009)
- ข้อมูลผู้เรียนเก็บในเครื่อง (D-003)
- **merge คลังศัพท์เยอรมัน 46 คำเข้าแอป (D-017 · Phase 1)** · รายละเอียด schema: Q-001

### ขอบเขตที่ **ไม่อยู่** และจะไม่ทำ

- ยังไม่มีรายการ · รอ Amie (Q-006) · ผู้สมัครที่ต้องตัดสิน: login / sync (Q-012)

### ขอบเขตที่ **อยู่ แต่ยังไม่ทำใน Phase นี้**

| เรื่อง | จะทำ Phase ไหน | สิ่งที่งาน Phase นี้ต้องเผื่อไว้ |
|---|---|---|
| UI polish pass (PRD ข้อ 7: "after E9") | ยังไม่กำหนด (Q-006) | ใช้ token ของ design system ไม่ hardcode |
| login / sync ข้ามเครื่อง (PRD ข้อ 6) | รอ Q-012 (อาจเป็น "ไม่อยู่") | storage ผ่าน `storage.ts` ที่เดียว มี version/migrate |
| workspace มีรูป (PRD ข้อ 6) | รอ Q-010 | - |
| คะแนนแยกมิติ (PRD ข้อ 6) | รอ Q-011 | `Review` type เป็นที่เดียวที่กำหนด shape |

> ★ บทเรียน: คำตอบ "ยังไม่ทำ Phase นี้" เคยถูกเข้าใจเป็น "ไม่อยู่ในขอบเขต" แล้ววนกลับมาเป็นเดือน · เรื่องไหนไม่ชัดว่าอยู่หมวดไหน ให้เปิดคำถามแยกตาม Phase
