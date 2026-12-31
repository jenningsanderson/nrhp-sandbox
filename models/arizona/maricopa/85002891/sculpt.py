#!/usr/bin/env python3
"""Durand Grocery (85002891), 901 Grand Ave., Phoenix.
Evidence: c.1915 Durand Grocery: 1-story brick (painted) 20x60ft, Mission Revival influence, flat roof parapet, curved parapets, segmental arch with bond cornice, sign recesses, corner entry late wood doors, remodeled wood display storefront, 2/2 double-hung windows. Inventory form read.
Match: point-in merged diagonal footprint 236m2 vs documented 111m2; shrunk to 6.2x18.1m eastern range within footprint, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 44deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002891"; NAME="Durand Grocery"; GERS="b9ea4b48-7411-45f1-a5c5-3b84f6ae592b"
ANG=44; EAVE=4.6; TOTAL=5.4
WALL=[0.72, 0.58, 0.46, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.08541691,33.45353073); CENTRE=(4.6, 4.5)
FOOTPRINTS=[{'gersId': 'b9ea4b48-7411-45f1-a5c5-3b84f6ae592b', 'version': 2, 'outline': [[-112.0853957, 33.4534528], [-112.0852925, 33.45354], [-112.0854538, 33.453673], [-112.0855336, 33.4536057], [-112.0854118, 33.4535053], [-112.0854353, 33.4534855], [-112.0853957, 33.4534528]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000700000005ae861f77055cc0cb23c9bd0aba40400586ac6e75055cc0c3b645990dba40406914371378055cc0030af5f411ba404063adeb6179055cc0bc6367c00fba404052ec0d6377055cc0060830760cba404022db9ec577055cc0e8da17d00bba404005ae861f77055cc0cb23c9bd0aba4040",-112.08541691,33.45353073)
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
    # Stage 5 fix: merged footprint shrunk to documented 20x60ft range,
    # flagged; invented side windows removed (2 small rear only),
    # curved parapet as stepped arc, segmental-arch storefront.
    flatblock(s,1.5,7.7,-4.5,13.6,4.6,par=0.6)
    for i in range(7):  # curved parapet arc across street end
        u0=1.5+6.2*i/7; u1=1.5+6.2*(i+1)/7
        h=4.75+0.65*math.sin(math.pi*(i+0.5)/7)
        s.box(u0,u1,13.52,13.74,4.6,h,mat="wall")
    s.box(2.9,6.3,13.72,13.8,4.8,5.28,mat="trim")  # blank sign recess
    store(s,segN(1.8,5.3,13.6),3,0.3,3.1)
    s.win(segN(2.2,4.9,13.6),0.5,1.05,3.15,3.95,'arch')
    s.win(segN(5.6,7.7,13.6),0.55,1.3,0.2,3.2,'door')
    wins(s,segE(7.7,-3.5,1.5),2,0.8,2.0,3.5); wins(s,segW(1.5,-3.5,1.5),2,0.8,2.0,3.5)
    wins(s,segS(2,7.2,-4.5),2,0.85,1.6,3.4)
    s.band(1.5,7.7,-4.5,13.6,3.9,4.25,mat="trim",off=0.1)  # bond cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
