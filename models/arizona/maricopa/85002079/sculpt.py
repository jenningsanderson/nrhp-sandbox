#!/usr/bin/env python3
"""Whitney, J. T., Funeral Home (85002079), 330 N. 2nd Ave., Phoenix.
Evidence: 1926 Pueblo Revival funeral home, 1-2 stories+basement, 60ft wide (rear 100ft) x125ft, brick/stucco, flat rolled roof, scalloped parapet, multi-light casements, glass-block rear, tile-floor veranda with vines, central round-arch entrance, 5 concrete steps, rear auto-garage extension. Inventory form read.
Match: nearest defensible footprint (521m2, 8.9m); sliver candidate rejected; score 31 assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002079"; NAME="Whitney, J. T., Funeral Home"; GERS="8eb71ede-68eb-4ee5-b2f3-37562eb14386"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.72, 0.66, 0.58, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.07682462,33.45233737); CENTRE=(0, 4)
FOOTPRINTS=[{'gersId': '8eb71ede-68eb-4ee5-b2f3-37562eb14386', 'version': 1, 'outline': [[-112.0768418, 33.4522946], [-112.0768413, 33.4523289], [-112.0766745, 33.4523272], [-112.0766604, 33.4523271], [-112.0766536, 33.452327], [-112.0766531, 33.4523611], [-112.0766855, 33.4523614], [-112.0766836, 33.4524833], [-112.0769358, 33.4524859], [-112.0769624, 33.452465], [-112.0769617, 33.4523371], [-112.0769404, 33.4523146], [-112.0769408, 33.4522883], [-112.0769411, 33.4522667], [-112.0769412, 33.4522637], [-112.0768422, 33.4522627], [-112.0768419, 33.4522835], [-112.0768418, 33.4522946]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000012000000cf7ddef9ea045cc0269419cae4b94040db9ec5f7ea045cc09044d4e9e5b94040fa7b293ce8045cc0ae8b91dbe5b940407db90501e8045cc019ccbadae5b94040b94780e4e7045cc0840ce4d9e5b94040c56867e2e7045cc0c53df1f7e6b94040f4a44c6ae8045cc0847c75fae6b94040ee885462e8045cc03abe07f9eab9404010392284ec045cc05833d70eebb9404063c1b3f3ec045cc0d5ca845feab94040da22c4f0ec045cc03da29d2ee6b940406f6f6d97ec045cc06d40df71e5b9404099ee1a99ec045cc0856e4095e4b94040f80d5d9aec045cc0f1c80ee0e3b94040c26dc89aec045cc08055e4c6e3b94040f9fc8bfbea045cc0afd980bee3b940409add49faea045cc09d82fc6ce4b94040cf7ddef9ea045cc0269419cae4b94040",-112.07682462,33.45233737)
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
    # Stage 5 fix: assumptive/too-small footprint flagged, not extended;
    # rear garage + glass-block rear made legible, scalloped parapet,
    # 5 entry steps. Ranges shrunk within footprint.
    flatblock(s,-10.8,13,-8,16,5.2,par=0.65)
    flatblock(s,13,15.9,-1,2.6,4.4,par=0.5)      # rear auto-garage extension
    flatblock(s,-10,10,2,15,7.6,par=0.6)
    for v in (-6,-1,4,9,14):  # scalloped parapet: 3-step arcs, west face
        s.box(-10.94,-10.8,v-1.7,v+1.7,5.2,5.48,mat="wall")
        s.box(-10.94,-10.8,v-1.15,v+1.15,5.48,5.72,mat="wall")
        s.box(-10.94,-10.8,v-0.55,v+0.55,5.72,5.92,mat="wall")
    s.box(-3,3,14.85,15.05,7.6,8.15,mat="wall"); s.box(-1.6,1.6,14.85,15.05,8.15,8.6,mat="wall")
    wins(s,segW(-10.8,-7,0),3,1.0,1.5,3.9); wins(s,segW(-10.8,8,15),3,1.0,1.5,3.9)
    wins(s,segN(-12,12,16),8,1.0,1.5,3.9); wins(s,segS(-10,12,-8),7,1.0,1.5,3.9)
    wins(s,segW(-10,3,14),4,0.95,5.6,7.0); wins(s,segN(-9,9,15),6,0.95,5.6,7.0)
    wins(s,segE(10,3,14),4,0.8,5.6,7.0)
    s.win(segW(-10.8,0,8),0.5,1.7,0.25,3.5,'arch')
    # glass-block rear (east face of main range): pale panel + grid
    s.box(12.95,13.1,4.2,13.8,1.15,4.25,mat="trim")
    wins(s,segE(13.12,4.6,13.4),7,0.72,1.45,3.95)
    for z in (2.05,2.7,3.35): s.box(13.08,13.16,4.2,13.8,z,z+0.12,mat="trim")
    # wide garage door east + canopy
    for dv in (-1.1,0,1.1): s.win(segE(15.9,-1,2.6),(0.8+dv+1)/3.6,1.05,0.2,3.3)
    s.box(15.85,16.05,-0.9,2.5,3.3,3.55,mat="trim")
    # veranda colonnade + 5 concrete steps
    s.box(-13,-10.8,-1,9,3.9,4.12,mat="roof")
    for v in (-0.6,2.2,5.0,7.8): s.column(-12.75,v,0,3.9,0.17,mat="trim")
    s.steps(segW(-10.8,0,8),0.5,w=2.8,top=0.8,n=5)
    for v in range(-6,16,3): s.box(-11.15,-10.8,v-0.11,v+0.11,4.55,4.77,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
