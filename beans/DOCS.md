# DOCS · สารบัญเอกสารของ DailyFootsteps
<!-- template จาก Knowlege Storage/Beans v3 · มีตั้งแต่วันแรก · ตรวจด้วย beans/docscheck.py -->

## Summary and document purpose
- **มีไว้ทำอะไร:** บอกว่าโปรเจกต์มี Doc อะไรบ้าง แต่ละอันใช้ทำอะไร และเจอเรื่องแบบไหนต้องเปิดอันไหน
- **ใครแก้ได้:** DF-Golgi · **เปิด Doc ใหม่ = เพิ่ม 1 แถวในหมวดที่ตรง** แล้วรัน `python3 beans/docscheck.py`
- path ทุกอันนับจากรากโฟลเดอร์งาน (`DailyFootsteps/`)

## อยากรู้เรื่องนี้ เปิดอะไร
| อยากรู้ | เปิด |
|---|---|
| ตอนนี้ทีมทำอะไรอยู่ · งานที่เหลือ | `latest-status.md` (LS) |
| product คืออะไร · ขอบเขต | `beans/00-charter.md` |
| ใครถืออะไร | `beans/_CELLS.md` · `beans/_LOCK.md` |
| เคยตัดสินอะไรแล้ว | `beans/_DECISIONS.md` |
| ยังรอ Amie ตอบอะไร | `beans/_QUESTIONS.md` |
| บทเรียนเพื่อปรับ Beans | `beans/learnings/learning-log.md` |
| วิธีรันแอป / โครงโค้ด | `README.md` |

## Flow · เจอเรื่องแบบไหน ใช้ Doc ไหน
```mermaid
flowchart TD
  S(["มีเรื่องเข้ามา"]) --> Q{"เรื่องแบบไหน"}
  Q -->|"Amie ตัดสินใจ"| D["_DECISIONS<br/>5 ช่อง + ไล่แก้ไฟล์"]
  Q -->|"ยังไม่ชัด ต้องถาม"| QS["_QUESTIONS<br/>ผ่าน Golgi"]
  Q -->|"ได้ feedback ชุดใหม่"| T["tracker รอบใหม่<br/>YYYY-MM-DD-เรื่อง.md"]
  Q -->|"งานต้องทำ"| L["LS ตาราง 📋"]
  Q -->|"เรียนรู้อะไรเกี่ยวกับวิธีทำงาน"| LL["learnings/learning-log"]
  D --> N{"เปิดไฟล์ใหม่ไหม"}
  QS --> N
  T --> N
  L --> N
  LL --> N
  N -->|ใช่| A["เพิ่มแถวในสารบัญนี้ + รัน docscheck"]
  N -->|ไม่| E(["จบ"])
```

## สารบัญ
### 1. DNA (Beans)
| ไฟล์ | ใช้ทำอะไร | เจ้าของ |
|---|---|---|
| `CLAUDE.md` | กติกาที่ AI อ่านทุกแชท | Golgi |
| `beans/00-charter.md` | charter (ย้ายจาก PRD · D-012) + ขอบเขต 3 แบบ | Amie / Golgi |
| `beans/_GLOSSARY.md` | นิยามศัพท์ | Golgi |
| `beans/_DECISIONS.md` | ทะเบียนมติ (ที่เดียว) | Golgi |
| `beans/_QUESTIONS.md` | คำถามค้าง | Golgi |
| `beans/_CELLS.md` · `_PROCESS.md` · `_LOCK.md` | ทีม · Process + DoD · เจ้าของ + คิว | Golgi |
| `PRD.md` | บรรทัดชี้ไป charter (ไม่ใช่ Doc ที่ใช้งานแล้ว) | Golgi |

### 2. Module ที่ใช้คู่กับ Beans
| Module | ใช้แบบไหน | ไฟล์ |
|---|---|---|
| LS | ใช้ครบทั้ง hook (D-018) · hook ยังไม่ติดตั้ง (S1-03) | `latest-status.md` |
| Circuit Breaker | **เต็มระบบ** (D-016) · ยังไม่ติดตั้ง (S1-02) | ต้นฉบับ `Knowlege Storage/Circuit-Breaker/` · path ในโปรเจกต์กำหนดตอนติดตั้ง |

### 3. กฎย่อย · เครื่องมือ
| ไฟล์ | ใช้ทำอะไร | เจ้าของ |
|---|---|---|
| `beans/docscheck.py` | ตรวจว่าสารบัญนี้ตรงกับไฟล์จริง | Golgi |

### 4. tracker รายรอบ · รีวิว · รายงาน
| ไฟล์ | รอบ / เรื่อง | สถานะ |
|---|---|---|
| (ยังไม่มี) | | |

### 5. log
| ไฟล์ | ของใคร |
|---|---|
| `beans/Conversation/DF-Golgi.md` | DF-Golgi |
| `beans/learnings/learning-log.md` | ทุกเซลล์ (ต่อท้าย) |

### 6. เอกสารอื่นในโปรเจกต์ (ไม่ใช่ Beans · ใช้กฎของตัวเอง)
| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `README.md` | วิธีรันแอป · โครงโค้ด · proxy |
| `german-vocab/README.md` | คำอธิบายไฟล์คลังศัพท์ที่ export มา (ของตั้งต้น S2-01) |
