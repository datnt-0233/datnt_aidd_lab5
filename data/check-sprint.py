"""Kiểm nhật ký Sprint 1 và tính lại số cho progress-report.md. Chạy: python3 data/check-sprint.py [--table]"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load():
    log = json.loads((ROOT / "data/sprint-1-log.json").read_text())
    items = {i["key"]: i for i in json.loads((ROOT / "data/backlog.json").read_text())["items"]}
    return log, items


def replay(log):
    """Trạng thái cuối và ngày Done của từng issue, tính từ nhật ký."""
    status, done = {c["key"]: "Todo" for c in log["commit"]}, {}
    for e in log["events"]:
        status[e["key"]] = e["to"]
        if e["to"] == "Done":
            done[e["key"]] = e["date"]
        else:
            done.pop(e["key"], None)
    return status, done


def burndown(log, items, done):
    plan = {c["key"]: c["planDone"] for c in log["commit"]}
    total = sum(items[k]["swp"] for k in plan)
    left = lambda dates, day: total - sum(items[k]["swp"] for k, x in dates.items() if x <= day)
    return total, [(day, left(plan, day), left(done, day)) for day in log["days"]]


def check(log, items):
    errors, (status, done) = [], replay(log)
    commit = {c["key"]: c for c in log["commit"]}
    dates = [e["date"] for e in log["events"]]
    if dates != sorted(dates) or set(dates) - set(log["days"]):
        errors.append("nhật ký sai thứ tự ngày hoặc có ngày ngoài sprint")
    for k, c in commit.items():
        for dep in items[k]["dependsOn"]:
            if dep not in commit:
                errors.append(f"{k} cần {dep} nhưng {dep} không nằm trong sprint")
            elif commit[dep]["planDone"] > c["planDone"]:
                errors.append(f"{k} dự kiến xong trước {dep}")
            elif k in done and done.get(dep, "9999") > done[k]:
                errors.append(f"{k} Done khi {dep} chưa Done")
    days, share = len(log["days"]), log["maxLoad"]
    limit = {p: days * log["hoursPerDay"] * share for p in log["team"]}
    limit |= {p: days * h * share for p, h in log["partTime"].items()}
    load_by = {p: sum(items[c["key"]]["hours"] for c in log["commit"] if c["assignee"] == p) for p in limit}
    errors += [f"{p} nhận {h} giờ, tối đa {limit[p]}" for p, h in load_by.items() if h > limit[p]]
    if any(items[k].get("status") for k in commit):  # đã ghi vào backlog thì phải khớp
        errors += [f"{k} backlog ghi {items[k].get('status')}, nhật ký {s}" for k, s in status.items() if items[k].get("status") != s]
    return errors, status, done, load_by, limit


if __name__ == "__main__":
    log, items = load()
    errors, status, done, load_by, limit = check(log, items)
    total, rows = burndown(log, items, done)
    report = ROOT / "progress-report.md"
    if report.exists():
        text = report.read_text()
        for s in ("Done", "In Review", "In Progress", "Blocked", "Todo"):
            keys = [k for k, x in status.items() if x == s]
            line = f"| {s} | {len(keys)} | {sum(items[k]['swp'] for k in keys)} |"
            if line not in text:
                errors.append(f"progress-report.md thiếu dòng {line}")
        for day, plan, real in rows:
            line = f"| {day[8:]}/{day[5:7]} | {plan} | {real} |"
            if line not in text:
                errors.append(f"progress-report.md thiếu dòng {line}")
    print(f"{len(log['commit'])} issue, {total} SWP, còn {rows[-1][2]} SWP", {p: f"{h}/{limit[p]:g}" for p, h in load_by.items()})
    if "--table" in sys.argv:
        print(status, *rows, sep="\n")
    print("\n".join("LỖI " + e for e in errors) or "ĐẠT")
    sys.exit(bool(errors))
