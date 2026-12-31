#!/usr/bin/env python3
"""Administration/Science Building (85002169), ASU Campus (Bldg. 11), Tempe.
Evidence: 1909 Administration/Science (now University Club): 2-story symmetrical brick 70x92ft on granite foundation, steeply pitched hipped roof copper shingles, parapet gables east facade, main facade west to quad, segmental-arch openings, double-hung windows, panel doors with transoms, boxed dentil eaves, arcaded entry, pedimented Palladian dormer. Inventory form in Photos PDF read.
Match: REJECTED Student Health candidate; chosen University Club candidate 21.6x27.8m = documented 70x92ft, name convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002169"; NAME="Administration/Science Building"; GERS="4675d99b-c60c-49e8-8049-a20c1277bc88"
ANG=0; EAVE=8.2; TOTAL=14.2
WALL=[0.56, 0.34, 0.27, 1]; ROOF=[0.45, 0.52, 0.48, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.93358262,33.42097809); CENTRE=(3.5, -1)
FOOTPRINTS=[{'gersId': '4675d99b-c60c-49e8-8049-a20c1277bc88', 'version': 1, 'outline': [[-111.9336632, 33.4209607], [-111.933662, 33.4208393], [-111.9335515, 33.4208401], [-111.9334317, 33.4208409], [-111.9334343, 33.4210912], [-111.933537, 33.4210905], [-111.9336362, 33.4210898], [-111.9336645, 33.4210896], [-111.9336632, 33.4209607]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000009000000a35e4b23c1fb5bc05db34b0ae2b5404026e1421ec1fb5bc08e2feb0fdeb540406e68ca4ebffb5bc0352ca116deb540402e235058bdfb5bc0dc28571ddeb54040bddd3763bdfb5bc013510251e6b54040c826f911bffb5bc00114234be6b5404026570cb2c0fb5bc0efd64345e6b54040eb3bbf28c1fb5bc0c6579643e6b54040a35e4b23c1fb5bc05db34b0ae2b54040",-111.93358262,33.42097809)
T,_th=uv_transform(ANG)

def segN(u0,u1,v): return ((u0,v),(u1,v))
def segS(u0,u1,v): return ((u1,v),(u0,v))
def segE(u,v0,v1): return ((u,v0),(u,v1))
def segW(u,v0,v1): return ((u,v1),(u,v0))
def wins(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def store(s,seg,n,h0=0.25,h1=3.0):
    # plate-glass storefront as <=1.05m dark sub-panels with trim backing
    for i in range(n): s.win(seg,(i+0.5)/n,1.05,h0,h1)
def flatroof(s,u0,u1,v0,v1,h):
    n=max(1,int((u1-u0)/1.7))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a+0.02,b-0.02,v0+0.45,v1-0.45,h-0.28,h-0.06,mat="roof")
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.band(u0,u1,v0,v1,h0,h1,mat=mat,off=0.07)
def flatblock(s,u0,u1,v0,v1,h,par=0.55):
    s.walls(u0,u1,v0,v1,0,h); parapet(s,u0,u1,v0,v1,h-par,h); flatroof(s,u0,u1,v0,v1,h)
def tower(s,u0,u1,v0,v1,floors,fh,base=4.2,winw=1.0):
    """Flat-roof office tower: storefront base, dense regular upper bays all faces."""
    h=base+floors*fh
    flatblock(s,u0,u1,v0,v1,h,par=0.7)
    s.band(u0,u1,v0,v1,base-0.35,base,mat="trim",off=0.09)
    nu=max(3,int((u1-u0)/2.6)); nv=max(3,int((v1-v0)/2.6))
    store(s,segN(u0+1,u1-1,v1),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segS(u0+1,u1-1,v0),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segE(u1,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    store(s,segW(u0,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    for f in range(floors):
        z0=base+f*fh+0.75; z1=z0+fh-1.35
        wins(s,segN(u0,u1,v1),nu,winw,z0,z1); wins(s,segS(u0,u1,v0),nu,winw,z0,z1)
        wins(s,segE(u1,v0,v1),nv,winw,z0,z1); wins(s,segW(u0,v0,v1),nv,winw,z0,z1)
    return h
def hip_panel(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3):
    u0-=over;u1+=over;v0-=over;v1+=over; vm=(v0+v1)/2; a,b=u0+inset,u1-inset
    n=max(2,int((u1-u0)/1.7))
    for i in range(n):
        x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
        def rx(x): return min(max(x,a),b)
        s.B.roof_quad("roof",(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(rx(x1),vm),ridge),(s.T(rx(x0),vm),ridge))
        s.B.roof_quad("roof",(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(rx(x0),vm),ridge),(s.T(rx(x1),vm),ridge))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(*CENTRE)
    # Stage 5 fix: closed steep hip roof (no pale notch), enlarged
    # pedimented Palladian dormer, legible 3-arch arcaded entry.
    s.walls(-7,14,-15,13,0,8.2)
    s.roof_hip(-7,14,-15,13,8.2,14.2,7.5,over=0.35)
    s.box(3.28,3.72,-7.6,5.6,13.92,14.2,mat="trim")  # ridge cap
    for v in (-10,7): s.box(13.9,14.15,v-2.2,v+2.2,8.2,10.0,mat="wall")
    for z0,z1 in ((1.2,4.0),(5.0,7.6)):
        wins(s,segW(-7,-14,12),8,0.95,z0,z1,'arch'); wins(s,segE(14,-14,12),8,0.95,z0,z1,'arch')
        wins(s,segN(-6,13,13),6,0.95,z0,z1,'arch'); wins(s,segS(-6,13,-15),6,0.95,z0,z1,'arch')
    # arcaded west entry: 3 arches, porch slab, columns, steps
    for t in (0.2,0.5,0.8): s.win(segW(-7,-4.5,2.5),t,1.45,0.2,3.85,'arch')
    s.box(-9.1,-7,-5.1,3.1,4.05,4.3,mat="roof")
    for v in (-4.6,-1.0,2.6): s.column(-8.8,v,0,4.05,0.18,mat="trim")
    s.steps(segW(-7,-4.5,2.5),0.5,w=3.2,top=0.65,n=4)
    s.win(segS(-6,13,-15),0.5,1.5,0.2,3.4,'door')
    s.band(-7,14,-15,13,0,0.85,mat="trim",off=0.1)
    s.band(-7,14,-15,13,7.8,8.2,mat="trim",off=0.14)
    for v in range(-14,13,2):  # dentils under eaves, W+E
        s.box(-7.28,-7.02,v-0.22,v+0.22,7.45,7.8,mat="trim")
        s.box(14.02,14.28,v-0.22,v+0.22,7.45,7.8,mat="trim")
    # pedimented Palladian dormer, west slope: centre arch + sidelights
    s.dormer(-5.2,-1,'W',8.6,w=3.4,h=2.8,depth=3.2)
    s.win(segW(-5.26,-1.9,-0.1),0.5,1.05,8.95,11.15,'arch')
    s.win(segW(-5.26,-2.65,-2.0),0.5,0.58,9.25,10.85)
    s.win(segW(-5.26,0.0,0.65),0.5,0.58,9.25,10.85)
    s.box(-5.5,-5.05,-3.15,1.15,11.4,11.72,mat="trim")
    s.pyramid(-5.28,-1,0.24,2.15,11.72,12.55,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
