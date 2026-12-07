from dh import *
import numpy as np
# Data flow architecture
fig,ax=canvas(10.5,6,13,7.4)
ax.text(6.5,7.05,"Data integration and reporting architecture",ha='center',fontsize=11.5,fontweight='bold',color=NAVY)
srcs=[("Employee Central",5.5),("Recruiting / SmartRecruiters",4.5),("Onboarding",3.5),("Performance & Goals",2.5),("External payroll provider",1.5),("S/4HANA (cost centres)",0.5)]
for t,y in srcs: box(ax,0.2,y,3.0,0.8,t,NAVY,fs=8.3)
box(ax,4.3,2.3,3.0,2.8,"Integration layer\nOData v2/v4 + OAuth 2.0\ndedicated integration\nservice user\nscheduled SFTP files\nwhere needed",TEAL,fs=8.8)
box(ax,8.2,3.9,4.6,1.1,"Staging and validation\nreconcile counts, effective dates,\nduplicates, mandatory fields",AMBER,tc="#222",fs=8.5)
box(ax,8.2,2.3,4.6,1.1,"Reporting layer\nStory reports (Report Center)\nand SAP Analytics Cloud",LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
box(ax,8.2,0.5,4.6,1.1,"Consumers\nHR, line managers, leadership",LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
for t,y in srcs: arrow(ax,3.2,y+0.4,4.3,3.7,rad=0.0)
arrow(ax,7.3,3.7,8.2,4.45); arrow(ax,10.5,3.9,10.5,3.4); arrow(ax,10.5,2.3,10.5,1.6)
arrow(ax,7.3,3.2,8.2,2.85,ls='--')
ax.text(5.8,6.1,"Role-Based Permissions, audit and\nDPDP retention rules apply at every hop",ha='center',fontsize=8.2,color=RED,style='italic')
save(fig,"w4_architecture.png")
# Validation pipeline
fig,ax=canvas(10.5,3.3,13,3.6)
st=["1 Extract\n(incremental,\nlastModified)","2 Deduplicate\n(high-water-mark\noverlap)","3 Validate\n(counts, dates,\nmandatory)","4 Reconcile\n(payroll, S/4HANA)","5 Load to\nreporting","6 Log and\nalert"]
for i,t in enumerate(st):
    box(ax,0.2+i*2.15,1.0,1.9,1.5,t,TEAL if i%2==0 else NAVY,fs=8)
    if i<5: arrow(ax,0.2+i*2.15+1.9,1.75,0.2+(i+1)*2.15,1.75)
ax.text(6.5,3.2,"Data validation pipeline",ha='center',fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w4_validation.png")
# Dashboard mockup (clearly marked mock data)
fig=plt.figure(figsize=(10.5,6.4)); fig.patch.set_facecolor('white')
fig.text(0.5,0.965,"Workforce dashboard mock-up (illustrative data only)",ha='center',fontsize=12,fontweight='bold',color=NAVY)
tiles=[("Headcount","4,800"),("12-month attrition","11.2%"),("Open requisitions","64"),("Goals approved","88%")]
for i,(t,v) in enumerate(tiles):
    ax=fig.add_axes([0.04+i*0.24,0.80,0.21,0.13]); ax.axis('off'); ax.add_patch(FancyBboxPatch((0,0),1,1,boxstyle="round,pad=0.02",fc=LIGHT,ec=NAVY,transform=ax.transAxes))
    ax.text(0.5,0.68,v,ha='center',fontsize=18,fontweight='bold',color=NAVY,transform=ax.transAxes); ax.text(0.5,0.22,t,ha='center',fontsize=9,color=GREY,transform=ax.transAxes)
ax=fig.add_axes([0.06,0.42,0.40,0.28]); m=["Jan","Feb","Mar","Apr","May","Jun"]; ax.plot(m,[10.4,10.6,10.9,11.0,11.1,11.2],color=NAVY,marker='o'); ax.set_title("Attrition % (rolling 12 months)",fontsize=9); ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=8)
ax=fig.add_axes([0.56,0.42,0.38,0.28]); ax.bar(["India","UAE","Germany"],[41,22,19],color=[NAVY,TEAL,AMBER]); ax.set_title("Median days to fill, by country",fontsize=9); ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=8)
ax=fig.add_axes([0.06,0.06,0.40,0.26]); ax.barh(["Rating 5","Rating 4","Rating 3","Rating 2","Rating 1"],[6,24,46,18,6],color=TEAL); ax.set_title("Calibrated rating distribution (%)",fontsize=9); ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=8)
ax=fig.add_axes([0.56,0.06,0.38,0.26]); ax.bar(["Mgr","HR","Exec"],[96,99,92],color=[NAVY,TEAL,AMBER]); ax.set_ylim(80,100); ax.set_title("Form completion by role (%)",fontsize=9); ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=8)
save(fig,"w4_dashboard.png")
print("w4 ok")
