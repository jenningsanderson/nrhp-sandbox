#!/usr/bin/env python3
"""Yaun Ah Gim Groceries (86001553), 1002 S. Fourth Ave., Phoenix.
Evidence: 1919 Yaun Ah Gim Groceries: 1-story brick market 50ft long x40ft wide, single-bay corner entry, segmental brick arch lintels, north facade small door, east facade 3 small windows + 1 large display window, openings boarded c.1975. Text read, photo thumbnail viewed.
Match: score 36.4, 3.9m; footprint 15.1x6.4m is northern portion of documented 15.2x12.2m building, modelled within footprint, identity_held partial. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="86001553"; NAME="Yaun Ah Gim Groceries"; GERS="6b52af2a-8242-4fbf-815b-70b5408ed3bc"
ANG=0; EAVE=4.4; TOTAL=5.0
WALL=[0.56, 0.36, 0.29, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.0795842,33.43799763); CENTRE=(-1.5, -1)
FOOTPRINTS=[{'gersId': '6b52af2a-8242-4fbf-815b-70b5408ed3bc', 'version': 1, 'outline': [[-112.079549, 33.4380187], [-112.0796818, 33.4380198], [-112.0796804, 33.4379628], [-112.0795188, 33.4379616], [-112.0795262, 33.4380042], [-112.079549, 33.4380187]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("010300000001000000060000007d5bb05417055cc0aac42bff10b840408845b18119055cc00f00660811b840407608d27b19055cc0ab6e3f2a0fb84040b35a05d616055cc0b1732e200fb84040360b0ff516055cc05d41898510b840407d5bb05417055cc0aac42bff10b84040",-112.0795842,33.43799763)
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
    # Stage 5 fix: partial footprint (northern portion, ~half documented
    # depth) flagged, not extended; east facade now exactly 3 small
    # windows + 1 large display, segmental-arch lintels, blank sides.
    flatblock(s,-9,6,-4,2,4.4,par=0.55)
    s.box(5.9,6.12,-2.6,1.6,4.4,4.85,mat="wall")   # stepped parapet, east
    s.box(5.9,6.12,-1.6,0.6,4.85,5.0,mat="wall")
    # east: large display window north end, 3 small windows south of it
    store(s,segE(6,-0.2,1.8),2,0.5,3.2)
    for vc in (-3.1,-2.0,-0.9):
        s.win(segE(6,vc-0.45,vc+0.45),0.5,0.78,1.75,3.35,'arch')
        s.box(5.95,6.14,vc-0.62,vc+0.62,3.35,3.58,mat="trim")
    s.win(segN(-9,6,2),0.22,1.1,0.2,2.9,'door')    # north small door
    s.win(segN(3.5,6,2),0.6,1.3,0.2,3.1,'door')    # corner entry NE
    wins(s,segS(-7,4,-4),2,0.8,2.1,3.4); wins(s,segW(-9,-3,1),1,0.8,2.1,3.4)
    s.band(-9,6,-4,2,3.65,3.95,mat="trim",off=0.1)  # arch-lintel/cornice band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
