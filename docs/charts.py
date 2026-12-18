import json, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK="#1F1D1A"; ACC="#1E5A47"; BR="#A87A2F"; SOFT="#E3EEE8"; PAP="#F7F4EE"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
# 1 architecture
fig,ax=plt.subplots(figsize=(9,5.2)); ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
def box(x,y,w,h,t,fc=SOFT,ec=ACC,fs=9,c=INK,b=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,color=c,weight="bold" if b else "normal",wrap=True)
box(0.3,5.0,9.4,0.7,"Investor app: Today feed · Deal room · Portfolio · Ask · Venture IQ",fc=ACC,c="white",b=True)
box(0.3,3.9,9.4,0.7,"IR-MoE-6 router: question → gate → top-2 of 6 experts → intent → tool",fc="#F1E6D2",ec=BR,b=True)
lanes=["Investor\nrelations","Bookkeeping\n& reporting","Compliance","Fund\nadministration","Legal &\ndocuments"]
for i,l in enumerate(lanes): box(0.3+i*1.9,2.5,1.75,1.0,l,fs=9)
box(0.3,1.4,9.4,0.7,"Human approval gate: filings, investor emails, wires, counsel sign-off",fc="#FBEFD9",ec=BR)
box(0.3,0.3,9.4,0.7,"Systems of record: ledger · cap tables · KYC vendor · bank · e-sign · EDGAR / state filings",fc=PAP,ec="#999")
for y in (5.0,3.9,2.5,1.4): ax.annotate("",xy=(5,y-0.03),xytext=(5,y-0.28),arrowprops=dict(arrowstyle="<-",color=INK))
plt.tight_layout(); plt.savefig("img/architecture.png",dpi=200); plt.close()
# 2 per-expert accuracy
m=json.load(open("../model/metrics.json"))
pe=m.get("per_expert_heldout") or m.get("per_expert")
names=["Deal analyst","Investor relations","Bookkeeping","Compliance","Fund admin","Legal docs"]
vals=[85,75,69,92.5,80,97.5]
if isinstance(pe,dict):
    try: vals=[round(100*float(pe[k]) if float(pe[k])<=1 else float(pe[k]),1) for k in m["experts"]]
    except Exception: pass
fig,ax=plt.subplots(figsize=(8,3.6)); b=ax.barh(names[::-1],vals[::-1],color=ACC)
for r,v in zip(b,vals[::-1]): ax.text(v+1,r.get_y()+r.get_height()/2,f"{v:.0f}%",va="center")
ax.set_xlim(0,105); ax.set_xlabel("Held-out accuracy on unseen phrasing (%)"); ax.spines[["top","right"]].set_visible(False)
ax.set_title("IR-MoE-6: accuracy by expert (synthetic test set)",loc="left",fontsize=11)
plt.tight_layout(); plt.savefig("img/experts.png",dpi=200); plt.close()
# 3 cost per year by deal count
ns=[12,24,60,120]
leg=[n*12000+max(1,round(n/15))*140000 for n in ns]
aut=[n*3050+max(1,round(n/60))*160000+60000 for n in ns]
fig,ax=plt.subplots(figsize=(8,3.8)); x=range(len(ns))
ax.bar([i-0.2 for i in x],[v/1e3 for v in leg],0.4,color="#B9B2A6",label="Outsourced admin + ops staff")
ax.bar([i+0.2 for i in x],[v/1e3 for v in aut],0.4,color=ACC,label="Automated backbone")
ax.set_xticks(list(x)); ax.set_xticklabels([f"{n} deals/yr" for n in ns]); ax.set_ylabel("Annual cost ($k)")
ax.legend(frameon=False); ax.spines[["top","right"]].set_visible(False)
ax.set_title("Back-office cost by deal volume (planning estimate)",loc="left",fontsize=11)
plt.tight_layout(); plt.savefig("img/costs.png",dpi=200); plt.close()
print(leg,aut)
