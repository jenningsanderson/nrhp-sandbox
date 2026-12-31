#!/usr/bin/env python3
"""Sun Mercantile Building (85002075), 232 S. 3rd St., Phoenix.
Evidence: 1929 produce warehouse, 1 story+basement, 100x140ft documented (footprint is its 30.5m-wide northern portion), exposed brick, pitched-truss roof behind pedimented parapet, clerestory metal awnings, 2 loading-dock bays east and 2 south, no storefront. Photo viewed.
Match: point-in-footprint; documented depth extends into adjacent southern footprint, modelled portion only, identity_held partial footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002075"; NAME="Sun Mercantile Building"; GERS="59baa82d-2533-4af4-805b-dac9d18d8bcd"
ANG=0; EAVE=6.6; TOTAL=7.7
WALL=[0.55, 0.36, 0.28, 1]; ROOF=[0.72, 0.68, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.0688615,33.43659324); CENTRE=(3, -1.5)
FOOTPRINTS=[{'gersId': '59baa82d-2533-4af4-805b-dac9d18d8bcd', 'version': 1, 'outline': [[-112.0689931, 33.4366503], [-112.0689929, 33.4365079], [-112.0686641, 33.4365074], [-112.0686643, 33.4366503], [-112.0689931, 33.4366503]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000005000000940909626a045cc0f0243328e4b74040ff4932616a045cc00b79a97ddfb7404032fa1bfe64045cc023bb7779dfb74040c6b9f2fe64045cc0f0243328e4b74040940909626a045cc0f0243328e4b74040",-112.0688615,33.43659324)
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
    # Stage 5 fix: partial (northern) footprint flagged, not extended; blank
    # lower faces per photo, wide dock doors, stepped pedimented parapet.
    s.walls(-12,18,-9,6,0,6.6)
    s.roof_gable(-11.6,17.6,-8.6,5.6,6.15,7.55,axis='u',over=0.1)
    parapet(s,-12,18,-9,6,5.9,6.9)
    s.box(17.9,18.12,-6.2,3.2,6.9,7.25,mat="wall")
    s.box(17.9,18.12,-4.7,1.7,7.25,7.52,mat="wall")
    s.box(17.9,18.12,-3.2,0.2,7.52,7.7,mat="wall")
    # clerestory only on long faces; lower north/west walls left blank
    wins(s,segN(-11,17,6),10,1.05,4.4,5.7); wins(s,segS(-11,17,-9),10,1.05,4.4,5.7)
    # 2 wide loading-dock doors east + 2 south (3 contiguous sub-panels each)
    for vc in (-4.5,1.5):
        for dv in (-1.1,0,1.1): s.win(segE(18,-9,6),(vc+dv+9)/15,1.05,0.2,3.9)
        s.box(17.95,18.14,vc-1.95,vc+1.95,3.9,4.15,mat="trim")
        s.box(17.95,18.14,vc-1.95,vc-1.7,0,3.9,mat="trim"); s.box(17.95,18.14,vc+1.7,vc+1.95,0,3.9,mat="trim")
    for uc in (-3,9):
        for du in (-1.1,0,1.1): s.win(segS(-12,18,-9),(18-(uc+du))/30,1.05,0.2,3.9)
        s.box(uc-1.95,uc+1.95,-9.14,-8.95,3.9,4.15,mat="trim")
    # clerestory awning strip + trim band
    s.box(-11.5,17.5,6,6.5,5.82,5.98,mat="roof")
    s.band(-12,18,-9,6,5.75,5.95,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
