#!/usr/bin/env python3
"""Professional Building (85003563), 137 N. Central, Phoenix.
Evidence: 1930-31 Professional Building: 12-story steel frame, 140x150ft, cast concrete/marble/Indiana limestone, rose granite street level, Los Angeles Moderne, cast Phoenix birds, deco spandrels, stepped-back tower geometric parapets, steel casements, recessed deco entry, remodeled storefronts. Text+photo viewed.
Match: point-in merged Hilton Garden Inn footprint 46x42m; stepped tower modelled within footprint, identity_held merged with adjacent Steinegger block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85003563"; NAME="Professional Building"; GERS="23980449-8142-474a-b724-ee93a41ea6df"
ANG=0; EAVE=42.0; TOTAL=45.0
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-112.07346967,33.45010788); CENTRE=(0, -4)
FOOTPRINTS=[{'gersId': '23980449-8142-474a-b724-ee93a41ea6df', 'version': 2, 'outline': [[-112.0732235, 33.4501517], [-112.073224, 33.450261], [-112.0732905, 33.4502605], [-112.0734002, 33.4502601], [-112.0737148, 33.4502596], [-112.0737144, 33.4501566], [-112.073723, 33.4501566], [-112.0737224, 33.4499882], [-112.0737122, 33.4499882], [-112.0737118, 33.4498832], [-112.0732225, 33.4498845], [-112.0732229, 33.4500006], [-112.0732235, 33.4501517]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000d0000001d739eb1af045cc091de26929eb940401152b7b3af045cc006d50627a2b94040e126a3cab0045cc01e17d522a2b9404045a1c096b2045cc0cb187a1fa2b94040ccce47beb7045cc0e35a481ba2b94040a24f9abcb7045cc00e8a41bb9eb94040a27dace0b7045cc00e8a41bb9eb94040e33e28deb7045cc0ff4a9d3699b940403d1460b3b7045cc0ff4a9d3699b940401395b2b1b7045cc08a82cfc595b9404035b56cadaf045cc0193db7d095b940405f341aafaf045cc01717a29e99b940401d739eb1af045cc091de26929eb94040",-112.07346967,33.45010788)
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
    # Stage 5 fix: merged footprint flagged, tower shrunk within it;
    # setbacks now step earlier in 3 tiers, deco spandrel strips and
    # abstract cast Phoenix-bird panels added (stepped, no lettering).
    tower(s,-20,20,-22,14,4,3.9,base=5.0,winw=1.0)          # tier 1 to 20.6
    flatblock(s,-17,17,-19,11,32.3,par=0.55)                 # tier 2
    flatblock(s,-13,13,-15,8,42.0,par=0.6)                   # tier 3
    flatblock(s,-6,8,-10,5,45.0,par=0.6)                     # crown
    for (a,b,c,d,zs) in ((-17,17,-19,11,(21.4,25.3,29.2)),(-13,13,-15,8,(33.1,36.4,39.7))):
        for z in zs:
            wins(s,segN(a+1,b-1,d),10,1.0,z,z+2.1); wins(s,segS(a+1,b-1,c),10,1.0,z,z+2.1)
            wins(s,segE(b,c+1,d-1),9,1.0,z,z+2.1); wins(s,segW(a,c+1,d-1),9,1.0,z,z+2.1)
    wins(s,segN(-5,7,5),5,0.95,43.0,44.5); wins(s,segS(-5,7,-10),5,0.95,43.0,44.5)
    wins(s,segE(8,-9,4),6,0.95,43.0,44.5); wins(s,segW(-6,-9,4),6,0.95,43.0,44.5)
    # deco spandrels: vertical strips + floor bands on street (north) face
    for u in range(-18,20,4): s.box(u-0.28,u+0.28,14,14.16,5.0,20.6,mat="trim")
    for z in (8.9,12.8,16.7,20.25): s.box(-20,20,14,14.14,z,z+0.35,mat="trim")
    s.band(-20,20,-22,14,0,1.3,mat="trim",off=0.12)          # rose granite base
    s.band(-17,17,-19,11,20.6,21.15,mat="trim",off=0.14)
    s.band(-13,13,-15,8,32.3,32.85,mat="trim",off=0.14)
    # recessed deco entry + stepped Phoenix-bird panel above
    s.win(segN(-20,20,14.07),0.5,2.0,0.2,4.6,'door')
    s.box(-2.6,-1.9,14,14.24,0,5.6,mat="trim"); s.box(1.9,2.6,14,14.24,0,5.6,mat="trim")
    s.box(-2.6,2.6,14,14.24,5.6,6.0,mat="trim")
    for i in range(7):  # abstract bird: stepped wings rising to centre
        dz=abs(i-3)*0.32; s.box(-2.1+i*0.62,-1.55+i*0.62,14.05,14.26,7.55-dz,7.95-dz,mat="trim")
    s.box(-0.28,0.28,14.05,14.26,6.35,7.55,mat="trim")
    for uc in (-12,0,12):  # bird panels at tier-2 parapet
        for i in range(5):
            dz=abs(i-2)*0.26; s.box(uc-1.5+i*0.65,uc-0.95+i*0.65,11,11.18,33.15-dz,33.5-dz,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
