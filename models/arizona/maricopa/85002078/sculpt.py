#!/usr/bin/env python3
"""Western Wholesale Drug Co. Warehouse (85002078), 101 E. Jackson, Phoenix.
Evidence: 1925 1-story+basement warehouse 50x140ft, reinforced concrete with brick infill, double-pitched truss roof, stepped parapet, wood double-hung 3-part openings, offset/central entry with toplights, no porch/storefront. Inventory form in Photos PDF read; photo thumbnail viewed.
Match: REJECTED point-in Home2 Suites merged footprint; chosen 14.9x41.5m candidate = documented 50x140ft exactly, 4.7m from point. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002078"; NAME="Western Wholesale Drug Co. Warehouse"; GERS="547f4f4f-44de-4b53-a932-dc173797c6e3"
ANG=0; EAVE=7.4; TOTAL=8.9
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.7, 0.66, 0.6, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.0719369,33.44477598); CENTRE=(-2.5, -3.5)
FOOTPRINTS=[{'gersId': '547f4f4f-44de-4b53-a932-dc173797c6e3', 'version': 2, 'outline': [[-112.0718838, 33.4449339], [-112.072043, 33.4449333], [-112.0720434, 33.4445582], [-112.0718833, 33.4445581], [-112.0718841, 33.4447385], [-112.0718838, 33.4449339]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("010300000001000000060000002e8782be99045cc0ddb01298f3b84040f7393e5a9c045cc060330a93f3b8404021b9eb5b9c045cc096157948e7b840403aa869bc99045cc00156a247e7b840408ea6c4bf99045cc0d462f030edb840402e8782be99045cc0ddb01298f3b84040",-112.0719369,33.44477598)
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
    # Stage 5 fix: stepped parapet on all faces + strong concrete frame
    # (wide piers, beams, corner piers) with brick infill between.
    s.walls(-10,5,-24,17,0,7.4)
    s.roof_gable(-9.7,-2.8,-23.6,16.6,6.9,8.7,axis='v',over=0.08)
    s.roof_gable(-2.8,4.7,-23.6,16.6,6.9,8.7,axis='v',over=0.08)
    parapet(s,-10,5,-24,17,6.8,7.9)
    for (v0,v1) in ((16.82,17.04),(-24.04,-23.82)):  # stepped centre, N+S
        s.box(-6.5,1.5,v0,v1,7.9,8.3,mat="wall"); s.box(-5,0,v0,v1,8.3,8.62,mat="wall")
        s.box(-3.8,-1.2,v0,v1,8.62,8.9,mat="wall")
    for v in range(-21,16,6):  # side parapet steps
        s.box(4.88,5.1,v-1.4,v+1.4,7.9,8.28,mat="wall")
        s.box(-10.1,-9.88,v-1.4,v+1.4,7.9,8.28,mat="wall")
    for v in range(-20,15,5):
        for dv in (-0.85,0,0.85):
            s.win(segE(5,v+dv-0.45,v+dv+0.45),0.5,0.8,2.2,5.6)
            s.win(segW(-10,v+dv-0.45,v+dv+0.45),0.5,0.8,2.2,5.6)
    wins(s,segN(-9,4,17),4,1.0,2.4,5.4); wins(s,segS(-9,4,-24),4,1.0,2.4,5.4)
    s.win(segN(-10,5,17),0.42,1.6,0.2,3.4,'door')
    s.win(segN(-10,5,17),0.42,1.05,3.6,4.6)
    s.box(-4.6,-3.15,16.95,17.16,0,4.85,mat="trim"); s.box(-1.75,-0.3,16.95,17.16,0,4.85,mat="trim")
    s.box(-4.6,-0.3,16.95,17.16,4.6,4.9,mat="trim")
    # concrete frame: wide projecting piers + top/sill beams + corners
    for v in range(-22,17,5):
        s.box(5,5.24,v-0.34,v+0.34,0,6.85,mat="trim"); s.box(-10.24,-10,v-0.34,v+0.34,0,6.85,mat="trim")
    for u in range(-9,5,5):
        s.box(u-0.34,u+0.34,17,17.24,0,6.85,mat="trim"); s.box(u-0.34,u+0.34,-24.24,-24,0,6.85,mat="trim")
    s.band(-10,5,-24,17,6.45,6.88,mat="trim",off=0.16)
    s.band(-10,5,-24,17,1.85,2.12,mat="trim",off=0.13)
    s.band(-10,5,-24,17,0,0.55,mat="trim",off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
