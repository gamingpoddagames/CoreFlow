import os,json,urllib.request,urllib.error,datetime
OWNER="gamingpoddagames"
REPOS=["Kendaraya-Auto","Hithalaga-Auto","Sadali-Auto","Sadali-Facebook-Auto","ApeDawasa","Grade-1-5-Scholarship","-slnews247","AutoTradingSignals","AutoDigitalStore","Aruma-Puduma-Lokaya-Auto","Sinhala-Cartoon-Auto","telegram-to-social","Realistic-Video-Factory-Visibility"]
def api(path,method="GET"):
    headers={"Accept":"application/vnd.github+json","User-Agent":"CoreFlow","Authorization":"Bearer "+os.environ["COREFLOW_TOKEN"]}
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com"+path,headers=headers,method=method),timeout=30) as r:
        return json.loads(r.read() or b"null")
def main():
    report=[]
    for name in REPOS:
        try:
            runs=api(f"/repos/{OWNER}/{name}/actions/runs?per_page=30")["workflow_runs"]
            latest={}
            for run in runs:
                latest.setdefault(run["workflow_id"],run)
            report.append({"repo":name,"workflows":[{k:r[k] for k in ("name","status","conclusion","created_at","html_url")} for r in latest.values()]})
        except Exception as e:
            report.append({"repo":name,"error":type(e).__name__})
    with open("health.json","w") as f:
        json.dump({"checked_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"repositories":report},f,indent=2)
if __name__=="__main__":
    main()
