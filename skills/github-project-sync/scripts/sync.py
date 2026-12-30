"""Đưa data/backlog.json lên GitHub Issues và Project. Xem SKILL.md."""
import argparse, json, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[3]
BACKLOG = ROOT / "data/backlog.json"
STATUS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "PURPLE"), ("Blocked", "RED"), ("Done", "GREEN")]
PEOPLE = [("BE-1", "BLUE"), ("BE-2", "BLUE"), ("FE-1", "PINK"), ("QA-1", "ORANGE"), ("BrSE-1", "GREEN")]
LABELS = {"epic": "5319e7", "task": "1d76db", "sub-task": "c5def5", "lam-ro": "fbca04",
          "rb:gio-lai-2024": "b60205", "rb:han-dung": "d93f0b", "rb:nhiet-do": "0e8a16", "rb:truy-xuat": "006b75"}
SPRINTS = [("Sprint 1", "2027-01-04"), ("Sprint 2", "2027-01-18"), ("Sprint 3", "2027-02-01")]
PAUSE = 0.3  # tạo issue: mỗi cái thêm khoảng 1,5 giây gọi API, dưới giới hạn 80 nội dung mới mỗi phút
SHORT = 0.2  # thao tác khác
SETTLE = 8  # chờ Project tự thêm sub-issue xong


def gh(args, stdin=None):
    r = subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"DỪNG: gh {args[0]} lỗi: {(r.stderr or r.stdout).strip()}")
    return r.stdout


def gql(query, **variables):
    out = json.loads(gh(["api", "graphql", "--input", "-"], json.dumps({"query": query, "variables": variables})))
    if out.get("errors"):
        sys.exit(f"DỪNG: {out['errors']}")
    return out["data"]


def pages(query, pick, **variables):
    cursor = None
    while True:
        conn = pick(gql(query, cursor=cursor, **variables))
        yield from conn["nodes"]
        if not conn["pageInfo"]["hasNextPage"]:
            return
        cursor = conn["pageInfo"]["endCursor"]


class Sync:
    def __init__(self, repo, project, apply):
        self.owner, self.name = repo.split("/")
        self.repo, self.title, self.apply, self.changes = repo, project, apply, 0
        login = gh(["api", "user", "--jq", ".login"]).strip()
        if login != self.owner:
            sys.exit(f"DỪNG: đang đăng nhập {login}, cần {self.owner}")
        self.data = json.loads(BACKLOG.read_text())
        self.items = self.data["items"]

    def do(self, what, action, pause=None):
        """Mọi thao tác ghi đi qua đây: chạy thử thì chỉ in."""
        self.changes += 1
        print(("GHI  " if self.apply else "THỬ  ") + what, flush=True)
        if self.apply:
            result = action()
            time.sleep(SHORT if pause is None else pause)
            return result

    def body(self, item, numbers):
        text = re.sub(r"\{\{(E[\w-]+)\}\}", lambda m: f"#{numbers[m[1]]}" if m[1] in numbers else m[1], item["body"])
        leaves = self.leaves(item["key"])
        if leaves != [item] and all(i["swp"] for i in leaves):  # mục cha chỉ ghi tổng trong nội dung, để trống trường điểm
            text += f"\n\n**Tổng từ {len(leaves)} mục con:** {sum(i['swp'] for i in leaves)} SWP · {sum(i['hours'] for i in leaves):g} giờ"
        if item.get("status"):
            text += "\n\n**Lưu ý:** trạng thái Sprint 1 là dữ liệu giả lập cho bài tập, chưa có code."
        return f"{text}\n\n<!-- key:{item['key']} -->"

    def leaves(self, key):
        children = [i for i in self.items if i["parent"] == key]
        return [x for c in children for x in self.leaves(c["key"])] or [i for i in self.items if i["key"] == key]

    def load_issues(self):
        q = """query($o:String!,$n:String!,$cursor:String){repository(owner:$o,name:$n){id issues(first:100,after:$cursor){
          pageInfo{hasNextPage endCursor} nodes{id number title body state parent{number} labels(first:20){nodes{name}}}}}}"""
        self.issues = {}
        for n in pages(q, lambda d: d["repository"]["issues"], o=self.owner, n=self.name):
            m = re.search(r"<!-- key:(E[\w-]+) -->", n["body"])
            if m:
                if m[1] in self.issues:
                    sys.exit(f"DỪNG: {m[1]} có hai issue: #{self.issues[m[1]]['number']} và #{n['number']}")
                self.issues[m[1]] = n

    def sync_issues(self, scope):
        have = {x["name"] for x in json.loads(gh(["label", "list", "-R", self.repo, "--limit", "200", "--json", "name"]))}
        for name in LABELS.keys() - have:
            self.do(f"nhãn {name}", lambda: gh(["label", "create", name, "-R", self.repo, "--color", LABELS[name]]))
        self.load_issues()
        for i in scope:  # thứ tự trong file: cha luôn đứng trước con
            if i["key"] not in self.issues:
                new = self.do(f"issue {i['key']}", lambda: self.create(i), PAUSE)
                if new:
                    self.issues[i["key"]] = new
        numbers = {k: v["number"] for k, v in self.issues.items()}
        changes = []
        for i in scope:  # lượt hai: đủ số issue rồi mới điền phần phụ thuộc
            now = self.issues.get(i["key"])
            if not now:
                continue
            title, body = f"[{i['key']}] {i['title']}", self.body(i, numbers)
            if (now["parent"] or {}).get("number") != numbers.get(i["parent"]) and i["parent"]:
                self.do(f"nối cha cho {i['key']}", lambda: self.link(i, now["id"]))
            if (now["title"], now["body"].replace("\r\n", "\n")) != (title, body):
                changes.append((i["key"], {"id": now["id"], "title": title, "body": body}))
        self.batch("cập nhật", changes, "updateIssue", "UpdateIssueInput", 10)
        closing = [(i["key"], {"issueId": self.issues[i["key"]]["id"], "stateReason": "COMPLETED"}) for i in scope
                   if i.get("status") == "Done" and self.issues.get(i["key"], {}).get("state") == "OPEN"]
        self.batch("đóng", closing, "closeIssue", "CloseIssueInput", 10)
        if self.apply:
            for i in self.items:
                i["number"] = numbers.get(i["key"])
            BACKLOG.write_text(json.dumps(self.data, ensure_ascii=False, indent=1))

    def batch(self, what, rows, mutation, kind, size):
        """Gộp nhiều mutation cùng loại vào một lần gọi. rows: (key, input). Trả về {key: kết quả}."""
        done = {}
        for at in range(0, len(rows), size):
            part = rows[at:at + size]
            head = ",".join(f"$i{n}:{kind}!" for n in range(len(part)))
            pick = "item{id}" if mutation == "addProjectV2ItemById" else "clientMutationId"
            body = " ".join(f"m{n}:{mutation}(input:$i{n}){{{pick}}}" for n in range(len(part)))
            out = self.do(f"{what}: {', '.join(k for k, _ in part)}", lambda: gql(
                f"mutation({head}){{{body}}}", **{f"i{n}": v for n, (_, v) in enumerate(part)}))
            if out:
                done.update({k: out[f"m{n}"] for n, (k, _) in enumerate(part)})
        return done

    def link(self, i, child_id):
        gql("mutation($p:ID!,$c:ID!){addSubIssue(input:{issueId:$p,subIssueId:$c}){issue{id}}}",
            p=self.issues[i["parent"]]["id"], c=child_id)

    def create(self, i):
        payload = {"title": f"[{i['key']}] {i['title']}", "body": self.body(i, {}), "labels": i["labels"]}
        made = json.loads(gh(["api", f"repos/{self.repo}/issues", "--input", "-"], json.dumps(payload)))
        node = {"id": made["node_id"], "number": made["number"], "title": made["title"], "body": made["body"], "parent": None, "state": "OPEN"}
        if i["parent"]:
            self.link(i, node["id"])
            node["parent"] = {"number": self.issues[i["parent"]]["number"]}
        return node

    def load_project(self):
        q = """query($o:String!){user(login:$o){id projectsV2(first:50){nodes{id number title public url closed
          fields(first:50){nodes{... on ProjectV2FieldCommon{id name}
            ... on ProjectV2SingleSelectField{options{id name}}
            ... on ProjectV2IterationField{configuration{iterations{id title} completedIterations{id title}}}}}
          views(first:20){nodes{name}}}}}}"""
        user = gql(q, o=self.owner)["user"]
        self.user_id = user["id"]
        found = [p for p in user["projectsV2"]["nodes"] if p["title"] == self.title and not p["closed"]]
        self.project = found[0] if found else None
        self.fields = {f["name"]: f for f in self.project["fields"]["nodes"] if f} if found else {}

    def sync_project(self):
        self.load_project()
        if not self.project:
            repo_id = gql("query($o:String!,$n:String!){repository(owner:$o,name:$n){id}}", o=self.owner, n=self.name)["repository"]["id"]
            self.do(f"Project {self.title} (public)", lambda: self.create_project(repo_id))
            if not self.apply:
                return
            self.load_project()
        pid = self.project["id"]
        opts = lambda pairs: [{"name": n, "color": c, "description": ""} for n, c in pairs]
        if [o["name"] for o in self.fields["Status"]["options"]] != [n for n, _ in STATUS]:
            self.do("lựa chọn Status", lambda: gql(
                "mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){clientMutationId}}",
                f=self.fields["Status"]["id"], o=opts(STATUS)))
        epics = [(i["key"], "GRAY") for i in self.items if i["kind"] == "epic"]
        sprint = {"startDate": SPRINTS[0][1], "duration": 14,
                  "iterations": [{"title": t, "startDate": s, "duration": 14} for t, s in SPRINTS]}
        wanted = {"Epic": ("SINGLE_SELECT", {"singleSelectOptions": opts(epics)}),
                  "Phụ trách (giả định)": ("SINGLE_SELECT", {"singleSelectOptions": opts(PEOPLE)}),
                  "SWP": ("NUMBER", {}), "Giờ ước lượng": ("NUMBER", {}),
                  "Iteration": ("ITERATION", {"iterationConfiguration": sprint})}
        for name, (kind, extra) in wanted.items():
            if name not in self.fields:
                self.do(f"trường {name}", lambda: gql(
                    "mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){clientMutationId}}",
                    i={"projectId": pid, "name": name, "dataType": kind, **extra}))
        views = {v["name"] for v in self.project["views"]["nodes"]}
        for name, layout in (("Board", "BOARD_LAYOUT"), ("Theo epic", "TABLE_LAYOUT"), ("Sprint 1", "TABLE_LAYOUT")):
            if name not in views:
                self.do(f"khung nhìn {name}", lambda: gql(
                    "mutation($p:ID!,$n:String!,$l:ProjectV2ViewLayout!){createProjectV2View(input:{projectId:$p,name:$n,layout:$l}){clientMutationId}}",
                    p=pid, n=name, l=layout))
        self.load_project()

    def create_project(self, repo_id):
        p = gql("mutation($o:ID!,$t:String!){createProjectV2(input:{ownerId:$o,title:$t}){projectV2{id}}}", o=self.user_id, t=self.title)
        pid = p["createProjectV2"]["projectV2"]["id"]
        gql("mutation($p:ID!){updateProjectV2(input:{projectId:$p,public:true}){clientMutationId}}", p=pid)
        gql("mutation($p:ID!,$r:ID!){linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){clientMutationId}}", p=pid, r=repo_id)

    def load_values(self):
        q = """query($p:ID!,$cursor:String){node(id:$p){... on ProjectV2{items(first:100,after:$cursor){
          pageInfo{hasNextPage endCursor} nodes{id content{... on Issue{number}} fieldValues(first:20){nodes{
            ... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}}
            ... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}
            ... on ProjectV2ItemFieldIterationValue{title field{... on ProjectV2FieldCommon{name}}}}}}}}}}"""
        self.values = {}
        for n in pages(q, lambda d: d["node"]["items"], p=self.project["id"]):
            vals = {v["field"]["name"]: v.get("name", v.get("title", v.get("number"))) for v in n["fieldValues"]["nodes"] if v}
            self.values[(n["content"] or {}).get("number")] = (n["id"], vals)

    def target(self, i):
        """Giá trị mong muốn. Trường trống trong backlog.json thì không đụng tới."""
        t = {"Epic": i["epic"], "Phụ trách (giả định)": i.get("assignee"), "SWP": i["swp"], "Giờ ước lượng": i["hours"],
             "Status": i.get("status") or "Todo", "Iteration": i.get("iteration")}
        return {k: v for k, v in t.items() if v is not None}

    def sync_values(self, scope):
        if not self.project:
            print(f"THỬ  đưa {len(scope)} issue vào Project và điền trường")
            return
        pid = self.project["id"]
        # Project tự thêm sub-issue khi có issue cha, nên thêm từng tầng và đọc lại trước mỗi tầng
        for kind in ("epic", "issue", "sub"):
            self.load_values()
            new = [(i["key"], {"projectId": pid, "contentId": self.issues.get(i["key"], {}).get("id")}) for i in scope
                   if i["kind"] == kind and self.issues.get(i["key"], {}).get("number") not in self.values]
            self.batch("đưa vào Project", new, "addProjectV2ItemById", "AddProjectV2ItemByIdInput", 20)
            if new and self.apply:
                time.sleep(SETTLE)
        self.load_values()
        rows = []
        for i in scope:
            item_id, now = self.values.get(self.issues.get(i["key"], {}).get("number"), (None, {}))
            rows += [(f"{i['key']} {name}={value}", {"projectId": pid, "itemId": item_id, "fieldId": self.fields[name]["id"],
                                                     "value": self.value(name, value)})
                     for name, value in self.target(i).items() if now.get(name) != value]
        self.batch("điền", rows, "updateProjectV2ItemFieldValue", "UpdateProjectV2ItemFieldValueInput", 40)

    def value(self, name, value):
        f = self.fields[name]
        if "options" in f:
            return {"singleSelectOptionId": next(o["id"] for o in f["options"] if o["name"] == value)}
        if "configuration" in f:
            its = f["configuration"]["iterations"] + f["configuration"]["completedIterations"]
            return {"iterationId": next(x["id"] for x in its if x["title"] == value)}
        return {"number": value}

    def verify(self):
        """Đọc lại GitHub và so với backlog.json, không ghi gì."""
        self.load_issues(); self.load_project()
        if not self.project:
            sys.exit("LỖI chưa có Project")
        self.load_values()
        bad = []
        numbers = {k: v["number"] for k, v in self.issues.items()}
        for i in self.items:
            k, now = i["key"], self.issues.get(i["key"])
            if not now:
                bad.append(f"{k} chưa có issue"); continue
            if (now["parent"] or {}).get("number") != numbers.get(i["parent"]):
                bad.append(f"{k} sai issue cha")
            if {l["name"] for l in now["labels"]["nodes"]} != set(i["labels"]):
                bad.append(f"{k} sai nhãn")
            if now["body"].replace("\r\n", "\n") != self.body(i, numbers):
                bad.append(f"{k} sai nội dung")
            if now["state"] != ("CLOSED" if i.get("status") == "Done" else "OPEN"):
                bad.append(f"{k} đang {now['state']}, không khớp trạng thái {i.get('status') or 'Todo'}")
            vals = self.values.get(now["number"], (None, {}))[1]
            bad += [f"{k} trường {f}: {vals.get(f)} ≠ {v}" for f, v in self.target(i).items() if vals.get(f) != v]
        extra = set(self.values) - set(numbers.values())
        if extra:
            bad.append(f"Project có mục lạ: {extra}")
        if not self.project["public"]:
            bad.append("Project chưa public")
        print("\n".join("LỖI " + b for b in bad) or f"KHỚP {len(self.items)} mục, {self.project['url']}")
        sys.exit(bool(bad))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("command", choices=["sync", "verify"])
    a.add_argument("--repo", required=True)
    a.add_argument("--project", required=True, help="tiêu đề Project")
    a.add_argument("--epic", help="chỉ làm một epic")
    a.add_argument("--apply", action="store_true", help="ghi thật; không có thì chỉ in")
    o = a.parse_args()
    s = Sync(o.repo, o.project, o.apply)
    if o.command == "verify":
        s.verify()
    scope = [i for i in s.items if not o.epic or i["epic"] == o.epic]
    s.sync_issues(scope); s.sync_project(); s.sync_values(scope)
    print(f"{s.changes} thay đổi" + ("" if o.apply else " (chạy thử, chưa ghi gì)"))


if __name__ == "__main__":
    main()
