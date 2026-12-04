# Latest Status: DailyFootsteps

> **อัปเดตล่าสุด: 4 ธันวาคม 2026**
> ไฟล์นี้คือความจำเดียวที่ส่งต่อข้ามแชท และเป็นที่ที่ Amie ดูว่าเกิดอะไรขึ้นและต้องทำอะไรต่อ ต้องเชื่อได้โดยไม่ต้องเปิดโค้ดดู
> **วิธีเขียน (กฎเต็มอยู่ใน CLAUDE.md):** แต่ละเรื่องมีที่อยู่ที่เดียว
> - งานที่เหลือ / ยังไม่ได้ทดสอบ / รอ Amie → ตาราง **📋 สิ่งที่ต้องทำต่อ** เท่านั้น
> - ระบบทำงานยังไงและทดสอบอะไรผ่านแล้ว → หัวข้อ **🧱 ระบบที่มีอยู่** (ไม่มีคำว่า "ยังไม่ได้" ในหัวข้อนี้)
> - เกิดอะไรขึ้นเมื่อไหร่ → **🕒 Timeline** ข้อละบรรทัด เพิ่มต่อบนสุดได้ ห้ามแก้ของเก่า

> repo: `Desktop/My Projects/DailyFootsteps` · GitHub `AmySalami/Daily-footsteps` (branch `main`) · ของจริง = `src/` (React app) + `server/` (AI proxy) · `prototype/` = Phase 0 เก็บไว้ดู
> โปรเจกต์ใช้ Beans (`beans/`) · มติอยู่ใน `beans/_DECISIONS.md` · คำถามรอ Amie อยู่ใน `beans/_QUESTIONS.md` · ไฟล์นี้ชี้เลขมติ / เลขคำถาม ไม่ก๊อปเนื้อหา

---

## 📋 สิ่งที่ต้องทำต่อ

> **▶ ทำต่อตอนนี้:** Amie ตั้งชื่อเซลล์ Ribosome 2 ตัว (S2-01 · S2-02 แยกกันตาม D-023) แล้วเปิดแชทใหม่ให้ตัวของ S2-01 ก่อน (Amie)

### กำลังทำ
| งาน | ใคร |
|---|---|
| ตั้ง Beans ให้ DailyFootsteps (ตั้งไฟล์ + commit + push แล้ว · Q-001, Q-002, Q-005, Q-008 ปิดแล้ว · รอ Amie เปิดเซลล์ Ribosome) | [DF-Golgi] |

### ขั้นที่ 1: ตั้งระบบทีมให้พร้อมผลิต
| # | งาน | ใคร | แท็ก |
|---|---|---|---|
| S1-01 | ตอบคำถามที่เหลือ Q-003, Q-004, Q-006 ถึง Q-012 (ไม่มีข้อไหน block งานผลิตแล้ว · Q-001, Q-002, Q-005, Q-008 ตอบแล้ว → D-022, D-021, D-019, D-020) | Amie | beans |
| S1-02 | ติดตั้ง Circuit Breaker เต็มระบบ (D-016) · **ทำหลัง S2-01 merge คลังศัพท์ (D-019)** · ถามเรื่องบทผู้ตรวจ / เทสเตอร์ตอนเปิดเซลล์ | [DF-ER] (ยังไม่เปิดเซลล์) | test |
| S1-03 | ติด LS Stop hook + `.claude/settings.json` + `.gitignore` `.claude/.status-checked` (D-018) และ secret-scan (D-015) | [DF-ER] (ยังไม่เปิดเซลล์) | tooling |

### ขั้นที่ 2: ปิด Phase 1 (MVP เก็บข้อมูลในเครื่อง)
| # | งาน | ใคร | แท็ก |
|---|---|---|---|
| S2-01 | merge คลังศัพท์เยอรมัน 46 คำ (`german-vocab/`) เข้าแอป (D-017) · ทำก่อน S1-02 (D-019) · schema ตาม D-022 · พร้อมเริ่ม รอ Amie เปิดเซลล์ | [DF-Ribosome-<Amie ตั้งชื่อ>] (ยังไม่เปิดเซลล์ · D-023) | vocab |
| S2-02 | แก้ streak ให้นับวันตามเวลาเครื่อง ไม่ใช่ UTC (`src/lib/storage.ts:12` `todayStr()`) · ทำใน Phase 1 (D-021) | [DF-Ribosome-<Amie ตั้งชื่อ>] อีกตัว (ยังไม่เปิดเซลล์ · D-023) · `storage.ts` ต่อคิวหลัง S2-01 ใน `_LOCK.md` | bug |
| S2-03 | แก้ `.claude/launch.json` ให้รันแอปด้วย Vite · รอ Q-003 | [DF-ER] | tooling |
| S2-04 | ลอง AI review จริงด้วย key ของ Amie (ใส่ key ใน `server/.env` เอง) · เป็นเงื่อนไขปิดงานตาม DoD "เชื่อมกับ AI แล้ว" (D-020) | Amie | ai |

### ยังไม่ได้ทดสอบ (ไม่ได้อยู่ในขั้นไหนข้างบน)
| เรื่อง | หมายเหตุ |
|---|---|
| AI review ผ่าน proxy ที่ได้คำตอบจริง | ต้องใช้ key ของ Amie · ที่ผ่านมาเทสแค่ทาง 503 → mock (ดู S2-04) |
| Speak (Web Speech API) บน Safari / Firefox | PRD บอกว่ารองรับไม่ดี ยอมรับได้ไปก่อน · ยังไม่มีบันทึกว่าลองบน browser ไหนบ้าง |
| แอปทั้งหมดไม่มีเทสอัตโนมัติ | มีแค่ `tsc` ตรวจ type · รอ S1-02 |

### ไอเดียที่ตัดออกไปก่อน (ไม่ต้องทำจนกว่า Amie จะขอ)
- UI polish pass หลัง E9 (สถานะขอบเขตรอ Q-006)
- workspace มีรูป (Q-010) · คะแนนแยกมิติ (Q-011) · login / sync (Q-012)

---

## 🔢 ตัวเลขและคำสั่งที่ต้องใช้

| | |
|---|---|
| รันแอป | `npm install` แล้ว `npm run dev` (Vite · ค่าเริ่มต้น `http://localhost:5173`) |
| build / ตรวจ type | `npm run build` (tsc -b + vite build) · `npm run typecheck` |
| รัน proxy | `cd server && npm install && npm run dev` (port `8787`) · key ใส่ใน `server/.env` (`ANTHROPIC_API_KEY`) |
| ชี้แอปไป proxy | `.env` ที่ราก: `VITE_API_BASE=http://localhost:8787` |
| โมเดล AI | `claude-opus-5` (`server/src/index.ts` ตัวแปร `MODEL`) · Q-004 |
| localStorage | key `df_state` · state version `2` (`src/lib/config.ts`) |
| ล้างข้อมูลในเครื่อง | `localStorage.removeItem('df_state'); location.reload();` |
| ตรวจสารบัญ Beans | `python3 beans/docscheck.py` |
| GitHub remote | `git@github.com:AmySalami/Daily-footsteps.git` (SSH · ใช้ key `~/.ssh/id_ed25519` แบบเดียวกับ Tarot Shake) |

---

## 🧭 การตัดสินใจ (ที่ยังใช้อยู่)

- **ทะเบียนมติอยู่ที่ `beans/_DECISIONS.md` ที่เดียว** (Beans) · ที่ใช้บ่อย: D-001 proxy · D-003 localStorage · D-010 mock เป็นตัวสำรอง · D-014 Phase 1 / Production · D-015 กติกา Git · D-016 Circuit Breaker เต็มระบบ · D-017 merge คลังศัพท์ Phase 1 · D-018 LS เต็มระบบ

---

## 🧱 ระบบที่มีอยู่ (ทำงานยังไง + ทดสอบอะไรผ่านแล้ว)

### โครงแอป (E1)
- React 18 + TypeScript + Vite · hash router 3 หน้า: Practice (`/`) · Workspace (`/workspace`) · Vocabulary (`/vocab`) · tokens จาก amies_design_system (`src/styles/design-system.css`)
- `src/lib/storage.ts` เป็นไฟล์เดียวที่แตะ localStorage · มี seed + version + migrate + pub/sub
- **ทดสอบแล้ว (เบราว์เซอร์ · 2026-08-08):** `tsc` + `vite build` ผ่าน

### Workspace (E3)
- เพิ่ม / แก้ / ลบ รายการต่อภาษา · ฟอร์มใช้ร่วม add + edit มีตัวเลือก emoji
- **ทดสอบแล้ว (เบราว์เซอร์ · 2026-08-08):** CRUD · ข้อมูลอยู่หลัง reload · แยกต่อภาษา

### วงฝึกเขียน (E2 + E4 + E5)
- หน้า Practice: Title + 🎲 Shuffle · language tag หรือตรวจภาษาอัตโนมัติตอนส่ง (`detectLang`) · ช่องเขียน + ปุ่ม Speak (Web Speech API) + นับคำ · ส่งแล้วบันทึก exercise + vocab (ไม่ซ้ำ) + streak ในการอัปเดตเดียว
- **ทดสอบแล้ว (เบราว์เซอร์ + mock AI · 2026-08-08):** shuffle · ตรวจภาษา EN/DE · review/คะแนน/คำแนะนำ · ตาราง vocab · streak รอยเท้า · reset

### คลังคำศัพท์ (E7)
- หน้าแยกภาษา มีจำนวนคำ · ค้นหา (word/meaning) · ตารางเรียงใหม่สุดก่อน · หน้าว่างเมื่อไม่มีคำ
- **ทดสอบแล้ว (เบราว์เซอร์ · 2026-08-08):** รายการ · ค้นหา · สลับภาษา · migrate ข้อมูลเดิม

### AI proxy + review (E9 + E6)
- Express + Anthropic SDK ใน `server/` ถือ key · `POST /review` คืน `Review` ด้วย structured outputs · แอปเรียกผ่าน `aiClient.reviewExercise()` เมื่อตั้ง `VITE_API_BASE` และใช้ mock แทนเมื่อพัง พร้อมบอกในหน้าจอ
- **ทดสอบแล้ว (เครื่อง Amie · 2026-08-08):** `/health` · ตรวจ input · ไม่มี key ได้ 503 · จากแอป: CORS preflight → POST → 503 → ใช้ mock

### คลังศัพท์เยอรมันที่ export มา
- `german-vocab/` + `german-vocab-export.json` (export จาก artifact บน claude.ai 4 ธ.ค. 2026) · 46 คำ A1 · ช่อง de · th · en · gender · category · ข้อมูลคำใน 2 ไฟล์ตรงกัน
- **ทดสอบแล้ว (สคริปต์ · 2026-12-04):** เทียบรายการคำของ `german-vocab-export.json` กับ `german-vocab/words.json` ตรงกันทุกคำ

---

## ⚠️ เรื่องที่ AI ต้องไม่พลาด

1. ห้ามรับ API key ทางแชท · key อยู่ใน `.env` / `server/.env` ที่ gitignore เท่านั้น · ห้ามใส่ key ในไฟล์นี้
2. **ห้าม push จนกว่า Amie ลองเองแล้วบอกให้ push** · commit เฉพาะ path ที่ถือ ห้าม `git add -A` (D-015)
3. แตะ localStorage ผ่าน `src/lib/storage.ts` เท่านั้น · เปลี่ยน shape ของ state ต้องเพิ่ม version + migrate
4. `src/lib/types.ts` คือ shape หลัก · `Review` ต้องตรงกับ `REVIEW_SCHEMA` ใน `server/src/index.ts` (แก้คู่กัน)
5. ไม่ hardcode สี / ขนาด ใช้ token ของ design system

---

## 🕒 Timeline (ข้อละบรรทัด ใหม่อยู่บน)

| เมื่อไหร่ | งาน |
|---|---|
| 2026-12-04 | ตั้ง Beans: ตัวย่อ DF · DF-Golgi · ไล่จุดขัด 7 ข้อ (D-011 ถึง D-018) · PRD ย้ายเป็น `beans/00-charter.md` · เริ่มใช้ LS · commit + push `86d8e01` · เปลี่ยน remote เป็น SSH [DF-Golgi] |
| 2026-12-04 | export คลังศัพท์เยอรมัน 46 คำจาก claude.ai มาไว้ที่ `german-vocab/` (ยังไม่ commit) |
| 2026-08-08 | E9 + E6 AI proxy + review จริง มี mock สำรอง · แก้ `.gitignore` กัน `.env` ทุกแบบ |
| 2026-08-08 | E1 โครงแอป · E3 Workspace · E2+E4+E5 วงฝึกเขียน · E7 คลังคำศัพท์ |
| 2026-08-08 | Phase 0 prototype vanilla + แก้ flow (หน้าแรกเป็นหน้าเขียน · รอยเท้าแมว) |

---

## 📌 บทเรียน

- push ผ่าน HTTPS ไม่ได้ (Keychain ไม่มี login GitHub) · ใช้ remote แบบ SSH ซึ่ง key ในเครื่อง login เป็น AmySalami อยู่แล้ว · ก่อนสรุปว่า "ต้อง login ใหม่" ให้เช็ค `ssh -T git@github.com` และดู remote ของโปรเจกต์อื่นก่อน
- เทส proxy โดยไม่มี key ได้แค่ทาง fallback · ทางที่ AI ตอบจริงต้องให้ Amie ลองเอง
