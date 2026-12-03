import tkinter as tk
from tkinter import scrolledtext
import urllib.request,json,threading,re,webbrowser,os
OWNER="gamingpoddagames"
def request(path):
    with urllib.request.urlopen("https://api.github.com"+path,timeout=20) as r:
        return json.load(r)
def command(s):
    if s.lower() in ("help","උදව්"): return "check all | status REPO | repair all | open app | ask a question (local Ollama)"
    if s.lower() in ("check all","check all repositories"):
        return "\n".join(r["name"] for r in request("/users/"+OWNER+"/repos?per_page=100"))
    m=re.fullmatch(r"status ([\w.-]+)",s,re.I)
    if m:
        return "\n".join(r["name"]+" | "+str(r["conclusion"] or r["status"])+" | "+r["created_at"] for r in request("/repos/"+OWNER+"/"+m[1]+"/actions/runs?per_page=5")["workflow_runs"]) or "No runs"
    if s.lower() in ("repair all","fix all","repair all repositories","ඔක්කොම හදන්න"):
        token=os.environ.get("COREFLOW_CLIENT_TOKEN")
        if not token:
            webbrowser.open("https://gamingpoddagames.github.io/CoreFlow/")
            return "Use repair all in the web app to authorize, or set COREFLOW_CLIENT_TOKEN before starting this app."
        req=urllib.request.Request("https://api.github.com/repos/"+OWNER+"/CoreFlow/actions/workflows/health.yml/dispatches",data=json.dumps({"ref":"main"}).encode(),headers={"Authorization":"Bearer "+token,"Content-Type":"application/json","Accept":"application/vnd.github+json"},method="POST")
        with urllib.request.urlopen(req,timeout=20):
            return "Repair check accepted. Check Actions for results."
    if s.lower()=="open app":
        webbrowser.open("https://gamingpoddagames.github.io/CoreFlow/");return "Opening web app"
    # Local inference only; never execute model output or send credentials.
    payload=json.dumps({"model":"qwen2.5:1.5b","prompt":s,"stream":False}).encode()
    req=urllib.request.Request("http://127.0.0.1:11434/api/generate",data=payload,headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=180) as r:
            return json.load(r)["response"]
    except (OSError,ValueError,KeyError):
        return "Local AI unavailable. Install Ollama and run: ollama pull qwen2.5:1.5b. GitHub commands still work."
root=tk.Tk();root.title("CoreFlow");root.geometry("760x560")
log=scrolledtext.ScrolledText(root,bg="#101827",fg="#e6edf7",font=("Segoe UI",12));log.pack(fill="both",expand=True,padx=12,pady=12)
entry=tk.Entry(root,font=("Segoe UI",12));entry.pack(fill="x",padx=12)
def show(s): log.insert("end",s+"\n\n");log.see("end")
def send(event=None):
    s=entry.get().strip();entry.delete(0,"end")
    if not s:return
    show("You: "+s)
    def work():
        try: result=command(s)
        except Exception as e: result=str(e)
        root.after(0,lambda:show("CoreFlow: "+result))
    threading.Thread(target=work,daemon=True).start()
tk.Button(root,text="Send",command=send).pack(pady=8);entry.bind("<Return>",send);show("CoreFlow: Type help.");root.mainloop()
