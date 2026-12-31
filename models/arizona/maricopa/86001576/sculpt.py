#!/usr/bin/env python3
"""Cactus Inn (86001576), 158 Yavapai, Wickenburg.
Evidence: c.1924 Cactus Inn (2 buildings): Bungalow style frame, clapboard/wood shingles, v-crimp metal gable roof, exposed rafters knee braces, enclosed porches, multiple entries, 4/1 and 1/1 wood double-hung windows, additions south side of south building. Form read; matched building modelled, second building not in footprint.
Match: score 39.8, 0.2m, main building footprint; second contributing building separate footprint not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 47deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="86001576"; NAME="Cactus Inn"; GERS="def9ad95-de52-44fa-b845-0894f42bac0d"
ANG=47; EAVE=3.4; TOTAL=5.2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.55, 0.52, 0.5, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.73448299,33.96837577); CENTRE=(1, 0.5)
FOOTPRINTS=[{'gersId': 'def9ad95-de52-44fa-b845-0894f42bac0d', 'version': 2, 'outline': [[-112.7344614, 33.9683827], [-112.7344045, 33.9684331], [-112.7344531, 33.9684709], [-112.7345609, 33.9683754], [-112.7345237, 33.9683466], [-112.7345431, 33.9683294], [-112.7345045, 33.9682995], [-112.7344343, 33.9683616], [-112.7344614, 33.9683827]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000009000000294b636a012f5cc08f41ddf6f3fb40404162bb7b002f5cc0946ea69df5fb4040883c9347012f5cc05850bddaf6fb4040e79ab80b032f5cc01ea0a0b9f3fb4040c368b16f022f5cc0ad1809c8f2fb4040280010c1022f5cc0ae60c037f2fb4040f390291f022f5cc0d89dee3cf1fb4040e2e3b8f8002f5cc0e359dd45f3fb4040294b636a012f5cc08f41ddf6f3fb4040",-112.73448299,33.96837577)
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
    # Stage 5 fix: only matched building modelled (2nd contributing
    # building separate footprint, flagged); enclosed porch legible
    # with posts/screens, exposed rafter tails + knee braces, clapboard
    # courses vs shingle gables expressed as shadow-line strips.
    s.walls(-4.9,9.6,-1,5.1,0,3.4)
    s.roof_gable(-4.9,9.6,-1,5.1,3.4,5.2,axis='u',over=0.45)
    s.walls(-7.5,1.9,-4.4,0.6,0,2.9)               # enclosed porch range
    s.roof_shed_v(-7.5,1.9,-4.4,0.6,2.75,3.35,over=0.3)
    wins(s,segN(-4,9,5.1),6,0.9,1.1,2.7); wins(s,segE(9.6,0,4.6),3,0.9,1.1,2.7)
    wins(s,segS(2.5,9,-1),4,0.9,1.1,2.7); wins(s,segW(-4.9,0,4.6),2,0.9,1.1,2.7)
    wins(s,segS(-7,1.4,-4.4),5,1.0,0.95,2.55); wins(s,segW(-7.5,-4,0),2,0.95,0.95,2.55)
    s.win(segS(-7.5,1.9,-4.4),0.62,1.2,0.15,2.6,'door')
    s.win(segS(2,9.6,-1),0.5,1.2,0.15,2.6,'door')
    for u in (-7.4,-4.9,-2.4,0.1,1.8):  # enclosed-porch posts
        s.box(u-0.11,u+0.11,-4.55,-4.33,0,2.9,mat="trim")
    s.box(-7.5,1.9,-4.56,-4.34,2.55,2.9,mat="trim")
    for z in (0.85,1.65,2.45):  # clapboard shadow courses, main block
        s.band(-4.9,9.6,-1,5.1,z,z+0.09,mat="trim",off=0.035)
    for z in (3.75,4.25,4.75):  # shingle courses on gable ends
        w=6.1-(z-3.4)*3.2
        s.box(9.55,9.72,2.05-w/2,2.05+w/2,z,z+0.1,mat="trim")
        s.box(-5.02,-4.85,2.05-w/2,2.05+w/2,z,z+0.1,mat="trim")
    for u in range(-4,10,2):  # exposed rafter tails under eaves N+S
        s.box(u-0.09,u+0.09,5.05,5.62,3.12,3.34,mat="wall")
        s.box(u-0.09,u+0.09,-1.52,-0.95,3.12,3.34,mat="wall")
    for u in (-4.6,0.5,5.5,9.3):  # knee braces (stepped diagonals)
        for k in range(3):
            s.box(u-0.1,u+0.1,5.1+k*0.16,5.34+k*0.16,2.55+k*0.28,2.83+k*0.28,mat="wall")
            s.box(u-0.1,u+0.1,-1.24-k*0.16,-1.0-k*0.16,2.55+k*0.28,2.83+k*0.28,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
