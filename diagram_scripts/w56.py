from dh import *
import numpy as np
# UAT lifecycle
fig,ax=canvas(10.5,3.6,13,4)
st=["Plan\nscope, criteria","Prepare\nenvironment, data,\nscripts","Train\ntesters","Execute\nscenarios","Triage\ndefects","Retest\nand regress","Sign off\nor hold"]
cl=[NAVY,NAVY,TEAL,TEAL,AMBER,AMBER,GREEN]
for i,t in enumerate(st):
    tc="#222" if cl[i]==AMBER else "white"
    box(ax,0.15+i*1.85,1.2,1.65,1.5,t,cl[i],tc=tc,fs=7.8)
    if i<6: arrow(ax,0.15+i*1.85+1.65,1.95,0.15+(i+1)*1.85,1.95)
arrow(ax,0.15+4*1.85+0.8,1.2,0.15+3*1.85+0.8,1.2,rad=-0.5,ls='--')
ax.text(6.5,3.6,"UAT lifecycle with the defect loop",ha='center',fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w5_lifecycle.png")
# Planned burn-down
days=np.arange(0,21); total=96
sig=1/(1+np.exp(-(days-9)/2.6)); sig=(sig-sig[0])/(sig[-1]-sig[0])
openx=total*(1-sig)*0.97+total*0.03*(1-days/20)
defects=np.round(4+26*np.exp(-((days-5)/5.5)**2)*(1-days/26)).astype(int)
defects[-4:]=[0,0,0,0]
fig,ax=plt.subplots(figsize=(8.5,4))
ax.plot(days,openx,color=NAVY,marker='o',ms=4,label="Planned open test executions (96 at start)")
ax.plot(days,defects*2,color=RED,marker='s',ms=4,label="Planned open defects (shown x2 for scale)")
ax.axhline(total*0.05,color=GREY,ls='--',lw=1); ax.text(20,total*0.05+3,"exit threshold: 95% of executions passed",ha='right',fontsize=7.5,color=GREY)
ax.set_xlabel("UAT working day (20-day execution window)"); ax.set_ylabel("Open items"); ax.legend(frameon=False,fontsize=8)
ax.spines[['top','right']].set_visible(False)
ax.set_title("Planned UAT burn-down (a target curve, not measured results)",fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w5_burndown.png")
# Feedback loop
fig,ax=canvas(9,5,12,6.4)
ax.text(6,6.05,"Feedback loop from testers to the configuration",ha='center',fontsize=11,fontweight='bold',color=NAVY)
items=[("Testers log defects\nand survey comments",1.0,3.9,NAVY),("Test lead\nconsolidates daily",4.7,4.7,TEAL),("Triage meeting:\nseverity and owner",8.4,3.9,TEAL),("Consultant fixes in\ntest tenant",8.4,1.5,AMBER),("Retest by the\nsame tester",4.7,0.7,AMBER),("Lessons logged for\nrelease and training",1.0,1.5,GREEN)]
for t,x,y,c in items: box(ax,x,y,2.6,1.1,t,c,tc="#222" if c==AMBER else "white",fs=8.3)
arrow(ax,3.6,4.5,4.7,5.2); arrow(ax,7.3,5.2,8.4,4.6); arrow(ax,9.7,3.9,9.7,2.6); arrow(ax,8.4,1.9,7.3,1.3); arrow(ax,4.7,1.3,3.6,1.9); arrow(ax,2.3,2.6,2.3,3.9)
save(fig,"w5_feedback.png")
# Week 6: planned vs simulated scorecard
fig,ax=plt.subplots(figsize=(8.5,4.2))
m=["Milestones\nmet on date","UAT executions\npassed at exit","Manager goals\napproved on time","Data accuracy\nafter final load","Access reviews\ndone on time"]
plan=[100,95,90,99,100]; sim=[86,97,78,98,100]
x=np.arange(len(m)); w_=0.35
ax.bar(x-w_/2,plan,w_,color=NAVY,label="Target"); ax.bar(x+w_/2,sim,w_,color=AMBER,label="Simulated outcome (scenario assumption)")
for i,(a_,b_) in enumerate(zip(plan,sim)): ax.text(i-w_/2,a_+0.8,f"{a_}",ha='center',fontsize=8); ax.text(i+w_/2,b_+0.8,f"{b_}",ha='center',fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(m,fontsize=8); ax.set_ylim(60,115); ax.set_ylabel("Percent"); ax.legend(frameon=False,fontsize=8,loc='upper right',ncol=2)
ax.spines[['top','right']].set_visible(False)
ax.set_title("Project Saarthi closing scorecard (simulated scenario, not real data)",fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w6_scorecard.png")
# Week 6: lessons by phase timeline
fig,ax=canvas(10.5,4.2,13,4.8)
ax.text(6.5,4.5,"Lessons learned, mapped to project phases",ha='center',fontsize=11,fontweight='bold',color=NAVY)
ph=[("Plan","Start change work\nin Discover"),("Design","Fit-to-standard\nbefore custom"),("Build","Clean data\nbefore loads"),("Test","Test with real\nroles and data"),("Run","Own the release\ncalendar")]
for i,(a,b) in enumerate(ph):
    box(ax,0.2+i*2.55,2.9,2.3,0.9,a,NAVY,fs=10); box(ax,0.2+i*2.55,1.2,2.3,1.3,b,LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
    if i<4: arrow(ax,0.2+i*2.55+2.3,3.35,0.2+(i+1)*2.55,3.35)
save(fig,"w6_lessons.png")
# Week 6: scaling roadmap
fig,ax=canvas(10.5,3.4,13,3.8)
rm=[("Now (end of year 1)","Stabilise EC, Onboarding,\nRecruiting, P&G"),("Year 2, H1","Learning and\nCompensation"),("Year 2, H2","Succession and talent\nanalytics, skills data"),("Year 3","More countries,\nAI-assisted features")]
for i,(a,b) in enumerate(rm):
    box(ax,0.2+i*3.2,1.9,2.9,0.8,a,TEAL if i else NAVY,fs=9); box(ax,0.2+i*3.2,0.4,2.9,1.2,b,LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
    if i<3: arrow(ax,0.2+i*3.2+2.9,2.3,0.2+(i+1)*3.2,2.3)
ax.text(6.5,3.4,"Scaling roadmap after go-live",ha='center',fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w6_roadmap.png")
print("w56 ok")
