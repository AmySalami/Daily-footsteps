# _GLOSSARY · DailyFootsteps
<!-- template จาก Knowlege Storage/Beans v3 -->

## Summary and document purpose

- **เอกสารนี้มีไว้ทำอะไร:** ที่เดียวที่นิยามศัพท์สำคัญ ไฟล์อื่นต้องอ้างมาที่นี่ ห้ามนิยามซ้ำ
- **บันทึกเรื่องอะไร:** ศัพท์ของระบบ Beans และศัพท์ของ product
- **ใครแก้ได้:** DF-Golgi ตามมติ · หลัง freeze แก้ได้ต้องผ่าน `_DECISIONS.md`
- **สรุปตอนนี้:** ร่างโดย Golgi 4 ธ.ค. 2026 จาก PRD + โค้ด · **ยังไม่ freeze** (โปรเจกต์อยู่ขั้น Production แล้ว freeze ย้อนหลังตาม D-014 · รอ Q-009)

> **freeze ก่อนเข้าขั้น Lofi ของ Process** · ช่องที่ 3: ถ้าศัพท์ตอบ "สำเร็จแปลว่าอะไร" ได้หลายคำตอบ แปลว่าเป็นมากกว่าหนึ่งเรื่อง ให้แยกเป็นหลายแถว
> คำไหนที่ Amie ใช้คนละความหมายกับเอกสาร ให้ทักและเปิดคำถาม

## ศัพท์ของระบบ Beans

| ศัพท์ | นิยาม | ตอบ "สำเร็จแปลว่าอะไร" ได้คำตอบเดียวหรือยัง | ไฟล์ที่อ้างถึง | แก้ล่าสุด |
|---|---|---|---|---|
| Beans | ระบบทีม AI ของ Amie · คู่มือ `Knowlege Storage/Beans/README.md` | ☐ | `CLAUDE.md` | 2026-12-04 |
| Nucleus | Amie ผู้ถือ DNA และเจ้าของการตัดสินใจ | ☐ | `CLAUDE.md` | 2026-12-04 |
| Cell | AI ที่ได้รับบทในระบบ · แชทเป็นเซลล์เมื่อ Amie บอกบทเท่านั้น | ☐ | `_CELLS.md` | 2026-12-04 |
| Phase | แผนพัฒนาของโปรเจกต์: ส่งมอบอะไรเมื่อไหร่ · DF: Phase 0 = Research prototype · Phase 1 = MVP เก็บข้อมูลในเครื่อง (D-014) | ☐ | `00-charter.md` · `_PROCESS.md` | 2026-12-04 |
| Process | ขั้นการทำงานของ Beans: Research → Synthesis → Lofi → Hifi → Prototype → Production · DF อยู่ขั้น Production (D-014) | ☐ | `_PROCESS.md` | 2026-12-04 |

## ศัพท์ของ product (ร่าง · รอ Q-009)

| ศัพท์ | นิยาม | ตอบ "สำเร็จแปลว่าอะไร" ได้คำตอบเดียวหรือยัง | ไฟล์ที่อ้างถึง | แก้ล่าสุด |
|---|---|---|---|---|
| Workspace | รายการ "ของในชีวิตผู้ใช้" แยกต่อภาษา (emoji · label · note) ที่ Shuffle สุ่มมาเป็นหัวข้อ | ☐ | `src/lib/types.ts` `WorkspaceItem` · `00-charter.md` E3 | 2026-12-04 |
| Title | หัวข้อที่ผู้ใช้ตั้งเองก่อนเขียน (D-007) | ☐ | `00-charter.md` ข้อ 3 | 2026-12-04 |
| Shuffle | ปุ่ม 🎲 สุ่มหัวข้อจาก Workspace ของภาษานั้น (D-007) | ☐ | `00-charter.md` ข้อ 3 | 2026-12-04 |
| Exercise | งานเขียน / พูด 1 ชิ้นที่ส่งตรวจแล้ว (ภาษา · วันที่ · title · ข้อความ · คะแนน · review) | ☐ | `src/lib/types.ts` `Exercise` | 2026-12-04 |
| Review | ผลตรวจจาก AI coach ของ Exercise 1 ชิ้น: คะแนน 0–100 · ข้อความที่แก้แล้ว · คำแนะนำ · คำศัพท์ | ☐ | `src/lib/types.ts` `Review` · `server/src/index.ts` | 2026-12-04 |
| Vocab entry | คำศัพท์ 1 คำในคลังของภาษานั้น (word · type · meaning · usage · example · date) · ตอนนี้มาจาก Review เท่านั้น · คลังศัพท์ที่ import อาจเปลี่ยนนิยาม (Q-001) | ☐ | `src/lib/types.ts` `VocabEntry` | 2026-12-04 |
| Streak / Footsteps | จำนวนวันติดกันที่ทำ Exercise อย่างน้อย 1 ชิ้นในภาษานั้น แสดงเป็นรอยเท้าแมว (D-009) · "วัน" นับยังไงรอ Q-002 | ☐ | `src/lib/storage.ts` · `00-charter.md` E8 | 2026-12-04 |
| mock AI | ผลตรวจจำลองแบบ heuristic ใช้เมื่อไม่มี proxy หรือ proxy ล้ม (D-010) | ☐ | `src/lib/mockAI.ts` | 2026-12-04 |
| proxy | server ตัวเดียวของระบบ ถือ API key แล้วส่งคำขอ review ไป Claude (D-001) | ☐ | `server/` | 2026-12-04 |
