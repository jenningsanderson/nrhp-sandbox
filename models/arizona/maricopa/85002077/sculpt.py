#!/usr/bin/env python3
"""Walker, J. W., Building-Central Arizona Light & Power (85002077), 10 N. 3rd Ave. & 300 W. Washington, Phoenix.
Evidence: 1926 Neo-Classical Revival 2-story, 140x50ft, stucco over brick, flat roof, Corinthian pilasters and entablature cornice, wood double-hung north / casement elsewhere, large display storefronts (lower infilled), recessed entries. Photo viewed.
Match: point-in-footprint 16x44m fits 50x140ft rotated; L-notch at NW modelled as two ranges. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002077"; NAME="Walker, J. W., Building-Central Arizona Light & Power"; GERS="d2493602-1048-477d-8a65-962329ad73cb"
ANG=0; EAVE=8.6; TOTAL=10.4
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.07792797,33.44858397); CENTRE=(1, -2)
FOOTPRINTS=[{'gersId': 'd2493602-1048-477d-8a65-962329ad73cb', 'version': 1, 'outline': [[-112.0780072, 33.4484604], [-112.0780067, 33.4483666], [-112.0779125, 33.4483669], [-112.0778324, 33.4483671], [-112.0778341, 33.4487051], [-112.0778343, 33.4487632], [-112.077859, 33.4487632], [-112.0778589, 33.4487524], [-112.0779618, 33.4487521], [-112.0779617, 33.448729], [-112.0779614, 33.4486791], [-112.0779611, 33.448598], [-112.0779608, 33.4485356], [-112.0779604, 33.4484605], [-112.0780072, 33.4484604]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000f0000009036e911fe045cc08ac67f2667b940409c57d00ffe045cc032cfa51364b94040c6dcb584fc045cc0f10d2a1664b940406e24bf34fb045cc01a8dd71764b94040df80e03bfb045cc03206312b6fb940407440b73cfb045cc0fcd2911271b94040c1ac50a4fb045cc0fcd2911271b94040f64ce5a3fb045cc03100f9b770b9404096557d53fd045cc073c174b570b94040ccf51153fd045cc026e2adf36fb940406dd6cf51fd045cc0097316516eb940400db78d50fd045cc08786c5a86bb94040ae974b4ffd045cc0be8b529d69b9404084189e4dfd045cc01f86562767b940409036e911fe045cc08ac67f2667b94040",-112.07792797,33.44858397)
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
    s.B.c=T(*CENTRE)  # outward-normal reference = modelled centre (offset/shrunk ranges)
    # Stage 1: main range + south range (NW notch left open)
    flatblock(s,-3,9,-24,20,8.6,par=0.5)
    flatblock(s,-7,-3,-24,-14,8.6,par=0.5)
    # Stage 2: storefront base + upper double-hung rhythm on modelled faces only
    store(s,segE(9,-23,-4),12,0.3,3.4); store(s,segE(9,2,19),11,0.3,3.4); store(s,segN(-2,8,20),6,0.3,3.4)
    store(s,segS(-6,8,-24),9,0.3,3.4); store(s,segW(-3,-13,19),18,0.3,3.4)
    store(s,segW(-7,-23,-15),5,0.3,3.4)
    wins(s,segE(9,-24,20),13,1.0,4.6,7.4); wins(s,segW(-3,-14,20),10,1.0,4.6,7.4)
    wins(s,segN(-3,9,20),4,1.0,4.6,7.4); wins(s,segS(-7,9,-24),5,1.0,4.6,7.4)
    wins(s,segW(-7,-24,-14),3,1.0,4.6,7.4); wins(s,segN(-7,-3,-14),2,1.0,4.6,7.4)
    s.win(segE(9,-3,1),0.5,1.6,0.2,3.6,'door')
    # Stage 3: entablature cornice + pilaster strips
    s.band(-3,9,-24,20,7.9,8.6,mat="trim",off=0.14)
    s.band(-7,-3,-24,-14,7.9,8.6,mat="trim",off=0.14)
    for v in range(-21,20,6): s.box(9,9.14,v-0.35,v+0.35,0,7.9,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
