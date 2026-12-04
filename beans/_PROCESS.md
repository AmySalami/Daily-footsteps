# _PROCESS · DailyFootsteps
<!-- template จาก Knowlege Storage/Beans v3 -->

## Summary and document purpose

- **เอกสารนี้มีไว้ทำอะไร:** บอกว่างานอยู่ขั้นไหนของ Process และต้องผ่านอะไรถึงจะไปขั้นถัดไปได้
- **บันทึกเรื่องอะไร:** ตาราง map Phase ของแผนพัฒนากับขั้นของ Process · ด่านของแต่ละขั้น · ไฟล์ที่ต้องอยู่บนเครื่อง · Definition of Done
- **ใครแก้ได้:** DF-Golgi ตามมติ · DF-ER ดูแลด่านตรวจและสคริปต์
- **สรุปตอนนี้:** Phase 1 อยู่ขั้น Production (D-014) · ด่านก่อน Lofi ยังไม่ผ่าน ทำย้อนหลัง · DoD เคาะแล้ว (D-020)

> **Process ขั้นปัจจุบัน: Production** (นับตั้งแต่ 2026-08-08 ที่เริ่ม E1 · ตั้งเป็นมติ 2026-12-04) · **Phase ปัจจุบัน: Phase 1 = MVP เก็บข้อมูลในเครื่อง**
> Phase = แผนพัฒนา (ส่งมอบอะไรเมื่อไหร่) · Process = ขั้นการทำงานของ Beans (README ข้อ 7) · ห้ามใช้แทนกัน

## Map: Phase ของแผนพัฒนา กับขั้นของ Process

| Phase | ส่งมอบอะไร | อยู่ในขั้นไหนของ Process |
|---|---|---|
| Phase 0 | prototype vanilla HTML/CSS/JS ใน `prototype/` (mock AI) | Research prototype · จบแล้ว |
| Phase 1 | MVP เก็บข้อมูลในเครื่อง: E1–E9 + merge คลังศัพท์ (D-017) | **Production** (กำลังทำ) |
| ถัดไป | ยังไม่กำหนด (ดูหมวด "อยู่แต่ยังไม่ทำ" ใน `00-charter.md`) | - |

## ด่านของแต่ละขั้น

| ขั้น | ออกจากขั้นนี้ได้เมื่อ | DF |
|---|---|---|
| **Research** | คำถามวิจัยทุกข้อมีคำตอบหรือถูกปิดพร้อมเหตุผล · raw data ครบและปิดบังข้อมูลบุคคลแล้ว | ข้ามไปแล้ว (ไม่มีงานวิจัยกับผู้ใช้) |
| **Synthesis** | ข้อค้นพบทุกข้อชี้กลับไปที่ raw ได้ · `_GLOSSARY.md` ร่างเสร็จ | glossary ร่างแล้ว 2026-12-04 |
| **→ ก่อนเข้า Lofi** | ★ `_GLOSSARY.md` freeze · `00-charter.md` มีขอบเขตครบ 3 แบบ · ไม่มีคำถามที่ block Lofi ค้าง | **ยังไม่ผ่าน · ทำย้อนหลัง** (Q-006 · Q-009) |
| **Lofi** | ทุก flow มีจุดจบที่จบได้จริง · ทุกจอมีเจ้าของ · ด่านตรวจผ่านหมด | ข้ามไปแล้ว |
| **Hifi** | ตรงกับ lofi ที่อนุมัติ · component มาจากของกลาง | ข้ามไปแล้ว (ใช้ amies_design_system) |
| **Prototype** | เส้นทางหลักคลิกจบได้ทุกเส้น | Phase 0 prototype คลิกจบได้ |
| **Production** | ส่งมอบครบตาม checklist | กำลังทำ · checklist = DoD ด้านล่าง |

> **Research prototype:** ทำ clickable prototype ได้ตั้งแต่ Research เพื่อใช้ในงานวิจัย · ไม่นับว่าผ่านขั้น Prototype

## ของที่ต้องอยู่บนเครื่อง

| ไฟล์ | ทำอะไร | สถานะ |
|---|---|---|
| `beans/_LOCK.md` | ใครถือส่วนไหน | มีแล้ว 2026-12-04 |
| `latest-status.md` | สถานะล่าสุด (LS System · module แยก ใช้กฎของ LS) | มีแล้ว 2026-12-04 |
| `beans/docscheck.py` | ตรวจสารบัญ `DOCS.md` | มีแล้ว 2026-12-04 |
| `.claude/hooks/check-latest-status.sh` + `.claude/settings.json` | Stop hook ของ LS (D-018) | ยังไม่ติดตั้ง · S1-03 DF-ER |
| ระบบ Circuit Breaker | เทส + ด่าน (D-016) | ยังไม่ติดตั้ง · S1-02 DF-ER |
| secret-scan | ตรวจ key ก่อน commit (D-015) | ยังไม่ติดตั้ง · S1-03 DF-ER |
| `reqcheck` | ด่านชั้น requirement | ยังไม่มีโปรเจกต์ไหนสร้าง |

## Definition of Done (D-020)

- **งานเสร็จ =** (1) **เล่นได้จริง** Amie ลองเองแล้วใช้ได้ · (2) **เชื่อมกับ AI แล้ว** ใช้ AI จริงผ่าน proxy ไม่ใช่ mock · (3) **ฝึกได้ทุกวัน** ใช้ฝึกต่อเนื่องรายวันได้
- ~~ร่างเดิมของ Golgi: เทสใน Circuit Breaker ผ่าน + `npm run build` ผ่าน + ผู้ตรวจเทสซ้ำผ่าน + Amie ลองเองในเบราว์เซอร์~~ Amie ตอบ Q-008 เป็นแบบข้างบน (D-020)
- Circuit Breaker ติดตั้งหลัง merge คลังศัพท์ (D-019) · ติดแล้วใช้ตาม D-016
- ระบบเทส: **Circuit Breaker เต็มระบบ** (D-016) · ชุดเทสที่ล็อกแล้วแก้ได้เมื่อ Amie อนุมัติเท่านั้น
