import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams['font.family']='DejaVu Serif'
NAVY="#0B3C5D"; TEAL="#1D7874"; LIGHT="#E8F1F2"; AMBER="#F2A541"; GREY="#555555"; RED="#B8503C"; GREEN="#4C8C5A"; PALE="#F5F7F8"
def box(ax,x,y,w,h,text,fc=NAVY,tc="white",fs=9,bold=True,ec=None,lw=1.2,ls='-'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec or fc,lw=lw,ls=ls))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',color=tc,fontsize=fs,fontweight='bold' if bold else 'normal',linespacing=1.35)
def arrow(ax,x1,y1,x2,y2,color=GREY,style='-|>',rad=0,lw=1.5,ls='-'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=13,color=color,lw=lw,connectionstyle=f"arc3,rad={rad}",ls=ls))
def save(fig,name):
    fig.savefig(name,dpi=200,bbox_inches='tight',facecolor='white'); plt.close(fig)
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis('off'); return fig,ax
