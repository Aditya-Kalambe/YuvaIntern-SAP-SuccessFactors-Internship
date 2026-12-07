from dh import *
import matplotlib.dates as mdates
from datetime import date, timedelta
# Gantt
ph=[("Discover",date(2027,1,11),date(2027,1,29),NAVY),
    ("Prepare",date(2027,2,1),date(2027,2,26),NAVY),
    ("Explore: fit-to-standard workshops",date(2027,3,1),date(2027,4,23),TEAL),
    ("Realize: configuration sprints",date(2027,4,26),date(2027,7,30),TEAL),
    ("Realize: integration build and SIT",date(2027,6,1),date(2027,8,20),TEAL),
    ("Data migration trial loads (3)",date(2027,6,14),date(2027,8,27),TEAL),
    ("User acceptance testing",date(2027,8,23),date(2027,9,17),AMBER),
    ("Training and cutover",date(2027,9,6),date(2027,10,1),AMBER),
    ("Wave 1 go-live: India + UAE, EC, Onboarding, Recruiting",date(2027,10,4),date(2027,10,8),RED),
    ("Hypercare (wave 1)",date(2027,10,11),date(2027,11,5),GREEN),
    ("Wave 2: Germany + Performance & Goals",date(2027,11,8),date(2027,11,26),TEAL),
    ("Wave 2 go-live",date(2027,11,29),date(2027,12,3),RED),
    ("Hypercare (wave 2) and Run handover",date(2027,12,6),date(2028,1,14),GREEN)]
fig,ax=plt.subplots(figsize=(10,5.8))
for i,(n,s,e,c) in enumerate(ph):
    y=len(ph)-i
    ax.barh(y,(e-s).days+1,left=mdates.date2num(s),color=c,height=0.55)
ax.set_yticks([len(ph)-i for i in range(len(ph))]); ax.set_yticklabels([p[0] for p in ph],fontsize=7.8)
ax.xaxis_date(); ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%y'))
ax.tick_params(axis='x',labelsize=7.5)
def vline(d,lab,col,yy):
    ax.axvline(mdates.date2num(d),color=col,ls='--',lw=1.2); ax.text(mdates.date2num(d)+2,yy,lab,fontsize=7,color=col,rotation=90,va='top')
vline(date(2027,5,13),"DPDP core duties start (13 May 2027)",RED,len(ph)+0.7)
vline(date(2027,4,12),"SF 1H preview (illustrative window)",GREY,len(ph)+0.7)
vline(date(2027,10,11),"SF 2H preview (illustrative window)",GREY,len(ph)+0.7)
ax.set_xlim(mdates.date2num(date(2027,1,4)),mdates.date2num(date(2028,1,20))); ax.set_ylim(0.3,len(ph)+0.9)
ax.grid(axis='x',alpha=0.25); ax.spines[['top','right']].set_visible(False)
ax.set_title("Project Saarthi: implementation timeline for Kaveri Industrial Group",fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w2_gantt.png")

# Risk heat map
risks=[(1,"Scope creep from\nlocal HR requests",4,4),(2,"Dirty legacy\nemployee data",5,4),(3,"Key-user\navailability",4,3),(4,"Payroll interface\ndefects",3,5),(5,"Release or API\nretirement impact",3,3),(6,"Low manager\nadoption",4,4),(7,"DPDP gap at\ngo-live",2,5),(8,"Partner staff\nturnover",3,3),(9,"Permission design\nerrors",3,4),(10,"Recruiting roadmap\nchange",3,2)]
fig,ax=plt.subplots(figsize=(7.2,6))
cols={}
for l in range(1,6):
    for i in range(1,6):
        s=l*i; c="#DDEEDD" if s<=6 else ("#FBEFCB" if s<=12 else "#F4C9C0")
        ax.add_patch(plt.Rectangle((l-0.5,i-0.5),1,1,fc=c,ec="white",lw=2))
pos={}
for n,t,l,i in risks:
    k=(l,i); pos[k]=pos.get(k,0)+1; off=(pos[k]-1)*0.28
    ax.scatter(l-0.25+off,i+0.05,s=360,color=NAVY,zorder=3); ax.text(l-0.25+off,i+0.05,str(n),color="white",ha='center',va='center',fontsize=9,fontweight='bold',zorder=4)
ax.set_xlim(0.5,5.5); ax.set_ylim(0.5,5.5); ax.set_xticks(range(1,6)); ax.set_yticks(range(1,6))
ax.set_xlabel("Likelihood (1 = rare, 5 = almost certain)"); ax.set_ylabel("Impact (1 = minor, 5 = severe)")
ax.set_title("Risk heat map (numbers match the risk register)",fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w2_risk_heatmap.png")

# Governance chart
fig,ax=canvas(9.5,5.2,12,6.6)
box(ax,4.2,5.4,3.6,0.9,"Steering committee\nCHRO (sponsor), CFO, CIO",NAVY,fs=9)
box(ax,4.2,4.0,3.6,0.9,"Project board\nProject manager + partner lead",NAVY,fs=9)
for x,t in [(0.3,"Functional\nstream\nEC and Onboarding"),(2.8,"Functional\nstream\nRecruiting"),(5.3,"Functional\nstream\nPerformance & Goals"),(7.8,"Technical\nstream\nIntegration and data")]:
    box(ax,x,2.2,2.2,1.3,t,TEAL,fs=8.2)
box(ax,0.3,0.3,3.6,1.1,"Change and training lead\n(adoption, communications)",AMBER,tc="#222",fs=8.5)
box(ax,4.2,0.3,3.6,1.1,"Data protection and security\nlead (RBP, DPDP)",AMBER,tc="#222",fs=8.5)
box(ax,8.1,0.3,3.6,1.1,"Test lead\n(SIT, UAT, regression)",AMBER,tc="#222",fs=8.5)
arrow(ax,6,5.4,6,4.9); 
for x in (1.4,3.9,6.4,8.9): arrow(ax,6,4.0,x,3.5,rad=0.0)
ax.text(6,6.45,"Project governance structure",ha='center',fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w2_governance.png")

# Resource loading
import numpy as np
phs=["Discover","Prepare","Explore","Realize","UAT and\ncutover","Wave 1\nhypercare","Wave 2\nand Run"]
roles={"Partner consultants":[3,4,8,12,8,6,6],"KIG HR key users":[1,2,6,8,10,4,5],"IT and integration":[1,2,3,6,5,3,3],"Change and training":[0.5,1,2,3,5,3,3],"PMO and governance":[1,1.5,2,2,2,1.5,1.5]}
cc=[NAVY,TEAL,AMBER,GREEN,GREY]
fig,ax=plt.subplots(figsize=(8.5,4.2)); b=np.zeros(len(phs))
for (k,v),c in zip(roles.items(),cc):
    ax.bar(phs,v,bottom=b,color=c,label=k,width=0.6); b+=np.array(v)
ax.set_ylabel("Planned full-time equivalents (planning assumption)"); ax.legend(frameon=False,fontsize=8,ncol=2,loc='upper left')
ax.spines[['top','right']].set_visible(False); ax.set_ylim(0,max(b)+8); ax.tick_params(axis='x',labelsize=8)
for i,t in enumerate(b): ax.text(i,t+0.5,f"{t:g}",ha='center',fontsize=8,fontweight='bold')
ax.set_title("Planned resource loading by phase",fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w2_resources.png")
print("w2 ok", list(map(float,b)))
