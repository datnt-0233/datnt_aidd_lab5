"""Kiểm backlog.json và hai file PREMISE.md, task-breakdown.md. Chạy: python3 data/check-backlog.py [backlog.json]"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/backlog.json"
items = json.loads(path.read_text())["items"]
by_key = {i["key"]: i for i in items}
parents = {i["parent"] for i in items if i["parent"]}
leaves = [i for i in items if i["key"] not in parents]
errors = []

if len(by_key) != len(items):
    errors.append("trùng key")

# Đủ mọi đơn vị và mọi chỗ lệch của LAB-4, tính trên mục nhỏ nhất
refs = {r for i in leaves for r in i["specRefs"]}
for code in [f"U-{n:02}" for n in range(1, 23)] + [f"GAP-{n:02}" for n in range(1, 21)]:
    if code not in refs:
        errors.append(f"{code} chưa có issue")

for i in items:
    k = i["key"]
    if not re.search(r"\*\*Tiêu chí nghiệm thu\*\*\n- \[ \] \S", i["body"]):
        errors.append(f"{k} thiếu tiêu chí nghiệm thu")
    if i["parent"] and i["parent"] not in by_key:
        errors.append(f"{k} có cha không tồn tại")
    if k in parents and (i["swp"] or i["hours"]):
        errors.append(f"{k} là mục cha, không được mang SWP hay giờ")
    if k not in parents and not i["role"]:
        errors.append(f"{k} thiếu vai trò")
    for d in i["dependsOn"]:
        if d not in by_key:
            errors.append(f"{k} phụ thuộc {d} không tồn tại")
        elif d in parents:
            errors.append(f"{k} phụ thuộc mục cha {d}, phải trỏ mục nhỏ nhất")

# Phụ thuộc không được vòng
state = {}
def visit(k, trail):
    if state.get(k) == 2 or k not in by_key:
        return
    if state.get(k) == 1:
        errors.append("phụ thuộc vòng: " + " → ".join(trail + [k]))
        return
    state[k] = 1
    for d in by_key[k]["dependsOn"]:
        visit(d, trail + [k])
    state[k] = 2
for k in by_key:
    visit(k, [])

premise = (ROOT / "PREMISE.md").read_text()
breakdown = (ROOT / "task-breakdown.md").read_text()
defined = set(re.findall(r"^\| ((?:T|GĐ)-\d\d) \|", premise, re.M))
for ref in sorted({r[8:] for r in refs if r.startswith("PREMISE:")} - defined):
    errors.append(f"backlog trỏ {ref} không có trong PREMISE")
for name, text in (("PREMISE", premise), ("task-breakdown", breakdown)):
    for k in sorted(set(re.findall(r"E\d\d(?:-\d\d[a-e]?)?", text)) - set(by_key)):
        errors.append(f"{name} nhắc {k} không có trong backlog")

    for k, n in re.findall(r"(E\d\d(?:-\d\d[a-e]?)?) \(\[#(\d+)\]", text):
        if by_key.get(k, {}).get("number") != int(n):
            errors.append(f"{name} ghi sai số issue của {k}: #{n}")

rows = [r for r in breakdown.split("## 4.")[1].splitlines() if r.startswith("| `") or r.startswith("| U-")]
for r in rows:
    how = r.split("|")[3].strip()
    m = re.match(r"(đã sửa thiết kế: PREMISE (T-\d\d)|giả định: PREMISE (GĐ-\d\d)|tạo issue làm rõ: (E\d\d-\d\d)|để mở: \S)", how)
    if not m:
        errors.append(f"chỗ hở không có cách xử lý hợp lệ: {r[:60]}")
    elif (m[2] or m[3]) and (m[2] or m[3]) not in defined:
        errors.append(f"chỗ hở trỏ {m[2] or m[3]} không có trong PREMISE")
    elif m[4] and "lam-ro" not in by_key.get(m[4], {"labels": []})["labels"]:
        errors.append(f"{m[4]} không phải issue làm rõ")

# Estimate: điểm, giờ và tổng phải khớp giữa backlog, báo cáo HTML và estimate.md
if (ROOT / "estimate.md").exists():
    report = json.loads(re.search(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', (ROOT / "swp-report/report.html").read_text(), re.S)[1])
    scored = {int(i["issueRef"].split("#")[1]): i["finalSWP"] for i in report["issues"]}
    estimate = (ROOT / "estimate.md").read_text().split("## 4.")[1].split("## 5.")[0]
    for i in leaves:
        if i["swp"] != scored.get(i["number"]):
            errors.append(f"{i['key']} SWP {i['swp']} khác báo cáo {scored.get(i['number'])}")
        if i["hours"] != int((i["swp"] or 0) * 1.33 * 2 + 0.5) / 2:
            errors.append(f"{i['key']} giờ sai công thức")
    for epic in sorted({i["epic"] for i in items}):
        own = [i for i in leaves if i["epic"] == epic]
        total = f"| {len(own)} | {sum(i['swp'] or 0 for i in own)} | {sum(i['hours'] or 0 for i in own):g} |".replace(".", ",")
        if not re.search(rf"^\| {epic} .*{re.escape(total)}", estimate, re.M):
            errors.append(f"estimate.md sai tổng {epic}, cần {total}")

print(f"{len(items)} mục, {len(leaves)} mục nhỏ nhất, {len(rows)} chỗ hở")
print("\n".join("LỖI " + e for e in errors) or "ĐẠT")
sys.exit(bool(errors))
