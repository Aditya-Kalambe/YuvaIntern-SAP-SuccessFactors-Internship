from dh import *
# Fig 1: integrative module map
fig,ax=canvas(9.5,6.6,12,8.2)
ax.text(6,7.9,"SAP SuccessFactors modules around a single employee record",ha='center',fontsize=11.5,fontweight='bold',color=NAVY)
box(ax,4.2,3.3,3.6,1.5,"Employee Central\nsystem of record\n(person, job, organisation,\nposition, foundation data)",NAVY,fs=9.5)
box(ax,0.3,6.0,3.2,1.2,"Recruiting\n(SmartRecruiters for SAP\nSuccessFactors or Recruiting)",TEAL,fs=8.5)
box(ax,4.4,6.0,3.2,1.2,"Onboarding",TEAL,fs=9.5)
box(ax,8.5,6.0,3.2,1.2,"Performance & Goals\n(goals, forms, calibration)",TEAL,fs=9)
box(ax,0.3,3.5,3.0,1.1,"Learning",LIGHT,tc=NAVY,ec=NAVY,fs=9.5)
box(ax,8.7,3.5,3.0,1.1,"Compensation",LIGHT,tc=NAVY,ec=NAVY,fs=9.5)
box(ax,0.3,1.7,3.0,1.1,"Succession &\nDevelopment",LIGHT,tc=NAVY,ec=NAVY,fs=9)
box(ax,8.7,1.7,3.0,1.1,"Payroll\n(EC Payroll or external)",LIGHT,tc=NAVY,ec=NAVY,fs=9)
box(ax,0.3,0.1,11.4,0.9,"People Analytics: Story reports in Report Center (SAP Analytics Cloud)   |   Role-Based Permissions across every module",AMBER,tc="#222",fs=9)
arrow(ax,3.5,6.2,4.3,4.8,TEAL); ax.text(2.2,5.55,"candidate to hire",fontsize=7.5,color=GREY,ha='center')
arrow(ax,6,6.0,6,4.8,TEAL); ax.text(6.1,5.35,"hire data",fontsize=7.5,color=GREY)
arrow(ax,7.7,4.5,8.7,6.0,TEAL,style='<|-|>'); ax.text(8.95,5.0,"org, manager,\nrating data",fontsize=7.5,color=GREY,ha='center')
arrow(ax,4.2,4.0,3.3,4.0,NAVY,style='<|-|>'); 
arrow(ax,7.8,4.0,8.7,4.0,NAVY,style='<|-|>')
arrow(ax,4.6,3.3,3.3,2.5,NAVY,style='<|-|>')
arrow(ax,7.4,3.3,8.7,2.3,NAVY,style='<|-|>')
arrow(ax,10.1,6.0,10.2,4.6,GREY,ls='--'); ax.text(10.4,5.3,"performance\nfeeds pay",fontsize=7.5,color=GREY)
arrow(ax,6,1.0,6,1.0,GREY)
for x in (1.8,6,10.2): arrow(ax,x,1.0,x,1.0)
ax.text(6,1.35,"all modules read and write reportable data",ha='center',fontsize=7.5,color=GREY,style='italic')
save(fig,"w1_module_map.png")

# Fig 2: lifecycle strip
fig,ax=canvas(10,3.4,12,3.4)
st=[("Attract","Recruiting"),("Hire","Onboarding"),("Record","Employee\nCentral"),("Perform","Performance\n& Goals"),("Grow","Learning,\nSuccession"),("Reward","Compensation")]
for i,(a,b) in enumerate(st):
    x=0.2+i*1.95
    box(ax,x,1.9,1.7,0.9,a,NAVY,fs=10)
    box(ax,x,0.5,1.7,1.0,b,LIGHT,tc=NAVY,ec=NAVY,fs=8.5)
    if i<len(st)-1: arrow(ax,x+1.7,2.35,x+1.95,2.35)
ax.text(6,3.15,"Where each module sits in the employee lifecycle",ha='center',fontsize=11,fontweight='bold',color=NAVY)
save(fig,"w1_lifecycle.png")
print("w1 ok")
