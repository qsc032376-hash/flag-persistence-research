"""J4 checker for proof_chain.json.
  * every pinned source file exists at its pinned commit (fetching the named branch if needed);
  * the dependency graph is acyclic and closed;
  * for each target, prints the open and the claimed (unmerged) ancestors;
  * with --replay, runs every replay command in a clean export of its pinned commit.
Usage: python3 check_chain.py [--replay]   (run from this directory inside the git checkout)"""
import json, subprocess, sys, tempfile, os, shutil
ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
chain = json.load(open("proof_chain.json"))["nodes"]
byid = {n["id"]: n for n in chain}

def git(*a, **k): return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, **k)

def have(commit, path):
    if commit == "WORKTREE": return os.path.exists(os.path.join(ROOT, path))
    return git("cat-file", "-e", f"{commit}:{path}").returncode == 0

fetched = set()
for n in chain:
    for s in n["src"]:
        if s["commit"] != "WORKTREE" and git("cat-file", "-e", s["commit"]).returncode != 0 and s["branch"] not in fetched:
            git("fetch", "-q", "origin", s["branch"]); fetched.add(s["branch"])
        assert have(s["commit"], s["path"]), ("missing pinned source", n["id"], s)
for n in chain:
    for d in n["deps"]: assert d in byid, ("unknown dependency", n["id"], d)
state = {}
def visit(i, stack=()):
    assert i not in stack, ("cycle", stack + (i,))
    if i in state: return state[i]
    anc = set()
    for d in byid[i]["deps"]: anc |= {d} | visit(d, stack + (i,))
    state[i] = anc; return anc
for n in chain: visit(n["id"])
print(f"{len(chain)} nodes, {sum(len(n['src']) for n in chain)} pinned sources present, graph acyclic")
for t in [n["id"] for n in chain if n["status"] == "TARGET"]:
    anc = state[t]
    op = sorted(a for a in anc if byid[a]["status"].startswith("OPEN"))
    cl = sorted(a for a in anc if "CLAIMED" in byid[a]["status"] or "given" in byid[a]["status"])
    print(f"{t}: {byid[t]['title']}\n   open ancestors: {op}\n   conditional/claimed ancestors: {cl}")

if "--replay" in sys.argv:
    for n in chain:
        r = n.get("replay")
        if not r: continue
        tmp = tempfile.mkdtemp()
        try:
            if r["commit"] == "WORKTREE":
                wd = os.path.join(ROOT, r["dir"])
            else:
                arc = subprocess.run(["git", "-C", ROOT, "archive", r["commit"], r["dir"]], capture_output=True, check=True).stdout
                subprocess.run(["tar", "-x", "-C", tmp], input=arc, check=True)
                wd = os.path.join(tmp, r["dir"])
            p = subprocess.run(r["cmd"], cwd=wd, capture_output=True, text=True, timeout=1800)
            assert p.returncode == 0, (n["id"], p.stderr[-2000:])
            print(f"replay {n['id']:4s} ok  ({' '.join(r['cmd'])} @ {r['commit'][:7]})")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
print("== J4 CHAIN CHECK PASS")
