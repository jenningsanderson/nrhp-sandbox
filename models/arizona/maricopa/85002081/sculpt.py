#!/usr/bin/env python3
"""Security Building (85002081), 234 N. Central, Phoenix.
Evidence: Second Renaissance Revival 9-story+basement offices, 120x130ft, hand-molded brick, concrete quoins, arcade at original roofline, balcony near top, copper tower, flat built-up roof, dentil boxed eaves, casements with transoms, recessed offset entry with broken pediment. Photo viewed.
Match: name-matched Security Building candidate, score 62, 2.7m; L-notch NW modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002081"; NAME="Security Building"; GERS="c121eb0c-4fd1-4fef-ac7b-1788a62a518a"
ANG=0; EAVE=38.5; TOTAL=45.1
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.72, 0.68, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.07430522,33.4511139); CENTRE=(8, 1)
FOOTPRINTS=[{'gersId': 'c121eb0c-4fd1-4fef-ac7b-1788a62a518a', 'version': 1, 'outline': [[-112.0744418, 33.451168], [-112.0743377, 33.4511689], [-112.0743366, 33.451079], [-112.0744405, 33.4510782], [-112.0744387, 33.4509623], [-112.074202, 33.4509644], [-112.0739794, 33.4509662], [-112.07399, 33.4512918], [-112.0744437, 33.4512922], [-112.0744418, 33.451168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000a000000251d8aa7c3045cc039807edfbfb940400897e9f2c1045cc0743c0be7bfb9404055794ceec1045cc0c974e8f4bcb94040dd3f16a2c3045cc0227832eebcb94040a283899ac3045cc04e1df521b9b940400fd3beb9bf045cc083d49233b9b94040f9e41714bc045cc0fb4cac42b9b94040c98e8d40bc045cc0fbf900eec3b940402b3982afc3045cc04ef85bf1c3b94040251d8aa7c3045cc039807edfbfb94040",-112.07430522,33.4511139)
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
    # Stage 1-2: 9-storey tower (base+8) on main range; NW notch open
    tower(s,-13,29,-17,20,7,4.24,base=4.6,winw=1.0)
    s.walls(-13,29,-17,20,34.3,38.5); parapet(s,-13,29,-17,20,37.9,38.5); flatroof(s,-13,29,-17,20,38.5)
    # arcade at roofline: arched openings top floor front/east
    wins(s,segN(-12,28,20),13,1.05,35.0,37.7,'arch')
    wins(s,segE(29,-16,19),11,1.05,35.0,37.7,'arch')
    wins(s,segS(-12,28,-17),13,1.05,35.0,37.7,'arch')
    wins(s,segW(-13,-16,19),11,1.05,35.0,37.7,'arch')
    # Stage 3: quoin strips at corners, cornice, copper-clad tower cap (roof mat)
    for u,v in ((-13,20),(29,20),(29,-17),(-13,-17)):
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,35.8,mat="trim")
    s.band(-13,29,-17,20,37.9,38.5,mat="trim",off=0.14)
    flatblock(s,-2,18,-9,12,42.2,par=0.5)
    wins(s,segN(-1,17,12),6,0.95,39.4,41.4); wins(s,segS(-1,17,-9),6,0.95,39.4,41.4)
    wins(s,segE(18,-8,11),6,0.95,39.4,41.4); wins(s,segW(-2,-8,11),6,0.95,39.4,41.4)
    s.pyramid(8,1.5,7,7,42.2,45.1,mat="roof")  # copper tower cap
    s.win(segN(-13,29,20.07),0.38,1.8,0.2,4.2,'door')
    s.box(0.5,5.5,20,20.16,4.35,4.85,mat="trim")  # broken-pediment entry band (plain)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
