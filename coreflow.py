import os,json,urllib.request,urllib.error,datetime
OWNER="gamingpoddagames"
REPOS=["Kendaraya-Auto","Hithalaga-Auto","Sadali-Auto","Sadali-Facebook-Auto","ApeDawasa","Grade-1-5-Scholarship","-slnews247","AutoTradingSignals","AutoDigitalStore","Aruma-Puduma-Lokaya-Auto","Sinhala-Cartoon-Auto","telegram-to-social","Realistic-Video-Factory-Visibility"]
def api(path,method="GET"):
    headers={"Accept":"application/vnd.github+json","User-Agent":"CoreFlow","Authorization":"Bearer "+os.environ["COREFLOW_TOKEN"]}
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com"+path,headers=headers,method=method),timeout=30) as r:
        return json.loads(r.read() or b"null")
def main():
    report=[]
    repos=[]
    for page in range(1, 11):
        batch=api(f"/user/repos?affiliation=owner&per_page=100&page={page}")
        repos.extend(r["name"] for r in batch if r["owner"]["login"]==OWNER and not r["archived"] and r["name"]!="CoreFlow")
        if len(batch)<100: break
    for name in sorted(set(repos)):
        try:
            runs=api(f"/repos/{OWNER}/{name}/actions/runs?per_page=30")["workflow_runs"]
            latest={}
            for run in runs:
                latest.setdefault(run["workflow_id"],run)
            for r in latest.values():
                # Only retry infrastructure failures before any user step ran.
                if name not in REPOS or r["conclusion"]!="failure" or r.get("run_attempt")!=1: continue
                jobs=api(f"/repos/{OWNER}/{name}/actions/runs/{r['id']}/jobs?per_page=100")
                items=jobs["jobs"]
                if not items or jobs["total_count"]!=len(items): continue
                if all(j["conclusion"] in ("failure","skipped","cancelled") and not any(s["name"]!="Set up job" and s.get("started_at") and s.get("conclusion")!="skipped" for s in j.get("steps",[])) for j in items) and any(any(s["name"]=="Set up job" and s["conclusion"]=="failure" for s in j.get("steps",[])) for j in items):
                    age=datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(r["created_at"].replace("Z","+00:00"))
                    if age.total_seconds()<86400 and os.getenv("COREFLOW_RETRY")=="true":
                        api(f"/repos/{OWNER}/{name}/actions/runs/{r['id']}/rerun-failed-jobs","POST")
                        r["status"]="retry_requested"
            report.append({"repo":name,"workflows":[{k:r[k] for k in ("name","status","conclusion","created_at","html_url")} for r in latest.values()]})
        except Exception as e:
            report.append({"repo":name,"error":type(e).__name__})
    with open("health.json","w") as f:
        json.dump({"checked_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"repositories":report},f,indent=2)
if __name__=="__main__":
    main()
