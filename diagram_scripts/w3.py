from dh import *
import numpy as np
# Config dependency chain
fig,ax=canvas(10,5,12,6)
ax.text(6,5.65,"Configuration objects and the order they are built",ha='center',fontsize=11,fontweight='bold',color=NAVY)
box(ax,0.2,3.6,2.5,1.1,"1. Rating scale\nand competencies",NAVY,fs=8.5)
box(ax,3.0,3.6,2.5,1.1,"2. Goal plan\ntemplate",NAVY,fs=8.5)
box(ax,5.8,3.6,2.5,1.1,"3. Route map\n(form flow)",NAVY,fs=8.5)
box(ax,8.6,3.6,3.2,1.1,"4. Performance form\ntemplate",TEAL,fs=8.5)
box(ax,0.2,1.7,3.4,1.1,"5. Form template settings\n(achievements, CPM link)",TEAL,fs=8.5)
box(ax,4.0,1.7,3.6,1.1,"6. Calibration template\n(view, elements, span)",TEAL,fs=8.5)
box(ax,8.0,1.7,3.8,1.1,"7. Permissions (RBP),\nthen test and promote",AMBER,tc="#222",fs=8.5)
for x in (2.7,5.5,8.3): arrow(ax,x,4.15,x+0.3,4.15)
arrow(ax,10.2,3.6,2.4,2.8,rad=-0.15); arrow(ax,3.6,2.25,4.0,2.25); arrow(ax,7.6,2.25,8.0,2.25)
ax.text(6,0.8,"A form needs a route map, a rating scale and a goal plan before it can be created;\ncalibration needs manual ratings enabled on the form.",ha='center',fontsize=8.2,color=GREY,style='italic')
save(fig,"w3_config_chain.png")
# Integration architecture
fig,ax=canvas(10,5.6,12,7)
ax.text(6,6.65,"Integration architecture around Performance & Goals",ha='center',fontsize=11,fontweight='bold',color=NAVY)
box(ax,4.4,2.8,3.2,1.3,"Performance & Goals",TEAL,fs=10.5)
box(ax,0.2,4.6,3.2,1.2,"Employee Central\nmanager, org, position,\nemployment status",NAVY,fs=8.3)
box(ax,4.4,4.9,3.2,1.2,"Identity service / SSO\nlogin, user sync",NAVY,fs=8.5)
box(ax,8.6,4.6,3.2,1.2,"Compensation (phase 2)\nrating to merit matrix",LIGHT,tc=NAVY,ec=NAVY,fs=8.3)
box(ax,0.2,1.0,3.2,1.2,"Learning (phase 2)\ndevelopment goals",LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
box(ax,4.4,0.5,3.2,1.2,"Succession & Development\ntalent profile, nine-box",LIGHT,tc=NAVY,ec=NAVY,fs=8.3)
box(ax,8.6,1.0,3.2,1.2,"Reporting\nStory reports, SAP\nAnalytics Cloud",AMBER,tc="#222",fs=8.3)
arrow(ax,3.4,4.9,4.4,3.9,style='<|-|>'); arrow(ax,6,4.9,6,4.1,style='<|-|>'); arrow(ax,7.6,3.9,8.6,4.8,ls='--')
arrow(ax,4.4,3.1,3.4,2.0,ls='--'); arrow(ax,6,2.8,6,1.7,style='<|-|>'); arrow(ax,7.6,3.1,8.6,2.0)
save(fig,"w3_integration.png")
# Nine box
fig,ax=plt.subplots(figsize=(6,5.4))
lab=[["Rough\ndiamond","High\npotential","Star"],["Inconsistent\nplayer","Core\nplayer","High\nperformer"],["Under-\nperformer","Effective","Trusted\nprofessional"]]
cols=[["#F4C9C0","#FBEFCB","#DDEEDD"],["#F4C9C0","#FBEFCB","#DDEEDD"],["#F4C9C0","#F4C9C0","#FBEFCB"]]
cols=[["#FBEFCB","#DDEEDD","#BFE0C5"],["#F4C9C0","#FBEFCB","#DDEEDD"],["#E8B5AA","#F4C9C0","#FBEFCB"]]
for r in range(3):
    for c in range(3):
        ax.add_patch(plt.Rectangle((c,2-r),1,1,fc=cols[r][c],ec="white",lw=3)); ax.text(c+0.5,2-r+0.5,lab[r][c],ha='center',va='center',fontsize=9)
ax.set_xlim(0,3); ax.set_ylim(0,3); ax.set_xticks([0.5,1.5,2.5]); ax.set_xticklabels(["Low","Medium","High"]); ax.set_yticks([0.5,1.5,2.5]); ax.set_yticklabels(["Low","Medium","High"])
ax.set_xlabel("Performance rating"); ax.set_ylabel("Potential rating"); ax.set_title("Calibration view: performance and potential grid",fontsize=11,fontweight='bold',color=NAVY)
for s in ax.spines.values(): s.set_visible(False)
save(fig,"w3_ninebox.png")
print("w3 ok")
