#!/usr/bin/env python3
"""Firestone (85002892), 302 W. Van Buren, Phoenix.
Evidence: 1929 Firestone auto supplies/repair, Moderne, 150x125ft, brick stuccoed south/east, flat built-up roof parapet, plate glass (some infilled), open bays for cars, Moderne pilasters, exposed steel truss, altered 1934 garage doors. Form+photo viewed: corner showroom, sign band, open service bays.
Match: point-in-footprint 43x37m fits documented dims. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002892"; NAME="Firestone"; GERS="fbc37c37-7ba0-44cf-a7dd-0e985648135c"
ANG=0; EAVE=6.8; TOTAL=7.6
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.07815542,33.4517421); CENTRE=(5, -6)
FOOTPRINTS=[{'gersId': 'fbc37c37-7ba0-44cf-a7dd-0e985648135c', 'version': 1, 'outline': [[-112.0783247, 33.4518522], [-112.0783231, 33.4515202], [-112.0778614, 33.4515217], [-112.0778629, 33.4518538], [-112.0782357, 33.4518525], [-112.0783247, 33.4518522]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000006000000043e9a4503055cc015d0fa4ad6b940405e41e43e03055cc0df3df669cbb94040bba761aefb045cc098778b76cbb940409744acb4fb045cc063c96658d6b940404c384fd001055cc0d40e7f4dd6b94040043e9a4503055cc015d0fa4ad6b94040",-112.07815542,33.4517421)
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
    # Stage 1: showroom/service block, flat roof behind parapet, taller corner pylon bay
    flatblock(s,-16,27,-25,12,6.8,par=0.55)
    flatblock(s,-16,-2,2,12,7.6,par=0.5)
    # Stage 2: plate-glass showroom north/west, open car bays east/south (dark sub-panels)
    store(s,segN(-15,10,12),16,0.3,3.9); store(s,segW(-16,-10,11),13,0.3,3.9)
    for v in range(-20,8,7):
        s.win(segE(27,v,v+5),0.32,1.05,0.15,4.2); s.win(segE(27,v,v+5),0.68,1.05,0.15,4.2)
    for u in range(-12,24,7):
        s.win(segS(u,u+5,-25),0.32,1.05,0.15,4.2); s.win(segS(u,u+5,-25),0.68,1.05,0.15,4.2)
    wins(s,segN(-15,26,12),12,1.0,4.75,5.75); wins(s,segE(27,-24,11),10,1.0,4.9,6.1)
    s.win(segN(-16,0,12),0.5,1.6,0.2,3.6,'door')
    # Stage 3: blank pale sign band (no lettering) + Moderne pilasters
    s.box(-15.5,10,12,12.14,5.9,6.75,mat="trim")
    s.box(-16.14,-16,-8,11,5.9,6.75,mat="trim")
    for u in range(-14,27,8): s.box(u-0.32,u+0.32,12,12.15,0,5.9,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
