# เช็คสารบัญ Doc · มติ Amie 3 ธ.ค. 2026 ("เปิด Doc ใหม่ = เพิ่ม 1 แถวใน DOCS.md" · script "ทำได้เลย")
# เขียนโดย Epigenome · Golgi ดูแลต่อ · อ่านอย่างเดียว ไม่แก้ไฟล์ · ไม่ใช้ token
#
# สำเนาจาก Knowlege Storage/Beans/tools/docs/docscheck.py · DF-Golgi ปรับ 2026-12-04 (แก้แค่คอมเมนต์ path)
# ใช้ (รันจากรากโปรเจกต์ DailyFootsteps/):  python3 beans/docscheck.py
# บอก 2 อย่าง:
#   1. ไฟล์ .md / .pdf ใน beans/ ที่ยังไม่อยู่ใน DOCS.md → Golgi เพิ่มแถว (หรือใส่ใน IGNORE ถ้าไม่ใช่ Doc)
#   2. path ใน DOCS.md ที่ไม่มีไฟล์จริง → ลิงก์เสีย
#
# DOCS.md นับว่าครอบคลุมไฟล์ เมื่อมี path ในเครื่องหมาย ` ` แบบใดแบบหนึ่ง:
#   - path เต็ม เช่น `beans/QUEUE.md`
#   - โฟลเดอร์ (ลงท้าย /) เช่น `beans/reviews/` = ทุกไฟล์ในนั้น
#   - มี * หรือ NN เช่น `beans/uc/UC-NN.md` `beans/token-usage/Document/token-usage-round*.md`
#   - ชื่อไฟล์เปล่า ต่อจาก path เต็มในบรรทัดเดียวกัน เช่น `beans/data/patients.md` · `staff.md`
import os, re, sys, fnmatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # รากโปรเจกต์ DailyFootsteps/
DOCS = os.path.join(ROOT, 'beans', 'DOCS.md')
EXT = ('.md', '.pdf')
# ไม่ใช่ Doc ที่ต้องลงสารบัญ (ของเก็บ · ไฟล์ทำงานของ script)
IGNORE = ['beans/DOCS.md', 'beans/archive/*', 'beans/*/archive/*', '*/.DS_Store']

text = open(DOCS, encoding='utf-8').read()
pats = []   # (pattern, บรรทัดที่เจอ)
for n, line in enumerate(text.splitlines(), 1):
    base = None
    for tok in re.findall(r'`([^`\s]+)`', line):
        if tok.startswith('../') or tok.startswith('Conversation/'):
            continue  # อยู่นอก beans/
        if '/' in tok and not tok.startswith(('beans/', 'oh-build/', 'CLAUDE')):
            continue
        if '/' not in tok:
            if not base or not tok.endswith(EXT):
                continue  # คำสั่ง / ชื่อบล็อก ไม่ใช่ไฟล์
            tok = base + tok
        else:
            base = tok if tok.endswith('/') else tok.rsplit('/', 1)[0] + '/'
        p = tok.replace('NN', '*')
        if p.endswith('/'):
            p += '*'
        pats.append((p, n))

def covered(rel):
    return any(fnmatch.fnmatch(rel, p) for p, _ in pats)

missing = []
for d, dirs, files in os.walk(os.path.join(ROOT, 'beans')):
    for f in files:
        rel = os.path.relpath(os.path.join(d, f), ROOT)
        if not f.endswith(EXT) or any(fnmatch.fnmatch(rel, g) for g in IGNORE):
            continue
        if not covered(rel):
            missing.append(rel)

broken = []
for p, n in pats:
    full = os.path.join(ROOT, p)
    if any(c in p for c in '*?'):
        hit = any(fnmatch.fnmatch(os.path.relpath(os.path.join(d, f), ROOT), p)
                  for d, _, fs in os.walk(os.path.join(ROOT, p.split('*')[0].rsplit('/', 1)[0] or '.')) for f in fs)
    else:
        hit = os.path.exists(full)
    if not hit:
        broken.append(f'บรรทัด {n}: `{p}`')

print(f'1. ไฟล์ใน beans/ ที่ยังไม่อยู่ใน DOCS.md: {len(missing)}')
for m in sorted(missing):
    print('   -', m)
print(f'2. path ใน DOCS.md ที่ไม่มีไฟล์จริง: {len(broken)}')
for b in broken:
    print('   -', b)
if not missing and not broken:
    print('ครบ · สารบัญตรงกับไฟล์จริง')
sys.exit(1 if missing or broken else 0)
