#!/usr/bin/env python3
"""Title and Trust Building (85002076), 112 N. 1st Ave., Phoenix.
Evidence: 1930 Moderne 11-story+basement office, 140x100ft, brick and terra cotta with tufa trim, bricks lightening upward, geometric parapet, chevrons, 9th-floor band, steel casements with lower awnings, central entry. Photo of base viewed.
Match: point-in merged Orpheum Lofts footprint (46x42m); shrunk to eastern tower block 30x42m within footprint, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002076"; NAME="Title and Trust Building"; GERS="cd7f4d09-3085-4a98-ba3c-a1a10edd3c44"
ANG=0; EAVE=42.5; TOTAL=45.6
WALL=[0.62, 0.45, 0.36, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.07557452,33.44960316); CENTRE=(11, 2)
FOOTPRINTS=[{'gersId': 'cd7f4d09-3085-4a98-ba3c-a1a10edd3c44', 'version': 1, 'outline': [[-112.0756172, 33.4494313], [-112.0752869, 33.4494322], [-112.0752874, 33.4495566], [-112.0752968, 33.4495565], [-112.0752973, 33.4496834], [-112.0752901, 33.4496835], [-112.0752905, 33.4498082], [-112.0756185, 33.4498073], [-112.0756738, 33.4498072], [-112.0756737, 33.4497759], [-112.0756178, 33.4497761], [-112.0756174, 33.4496857], [-112.0756455, 33.4496856], [-112.0756453, 33.4496414], [-112.0756183, 33.4496414], [-112.0756181, 33.4496053], [-112.0756179, 33.4495558], [-112.0756179, 33.449542], [-112.0756365, 33.4495419], [-112.0757147, 33.4495417], [-112.0757145, 33.4495009], [-112.0757833, 33.4495007], [-112.0757832, 33.4494561], [-112.0757831, 33.4494309], [-112.0756172, 33.4494313]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000019000000f74086e9d6045cc03ea6fff686b940404d542580d1045cc079628cfe86b9404041333e82d1045cc0b95917128bb94040955faba9d1045cc0249a40118bb94040893ec4abd1045cc0ec46c4398fb940409b4d918dd1045cc081069b3a8fb94040c4cc3e8fd1045cc07f3caa5093b940403f1efaeed6045cc044801d4993b94040800aecd6d7045cc0afc0464893b94040b5aa80d6d7045cc0b583b64192b94040b67f0aecd6045cc0df02644392b940408c005dead6045cc04c7d0f4d8fb94040bb253960d7045cc0b7bd384c8fb940402766625fd7045cc0bdf671d98db94040aa5e23eed6045cc0bdf671d98db94040159f4cedd6045cc0dccd9daa8cb9404080df75ecd6045cc0125d610b8bb9404080df75ecd6045cc0d7169e978ab940409278793ad7045cc04257c7968ab94040e5147882d8045cc018d819958ab940405055a181d8045cc0e382d83e89b940404fc532a2d9045cc0ba032b3d89b940408565c7a1d9045cc06d3e09c787b94040ba055ca1d9045cc0eba7a4f386b94040f74086e9d6045cc03ea6fff686b94040",-112.07557452,33.44960316)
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
    # Stage 5 fix: invented stepped crown removed; geometric parapet,
    # chevrons, tufa trim bands, brick lightening upward (pale spandrels).
    # Merged footprint: tower shrunk/offset within it, flagged.
    tower(s,-4,26,-19,23,10,3.83,base=4.2,winw=1.05)
    s.band(-4,26,-19,23,0,1.0,mat="trim",off=0.12)          # tufa base
    s.band(-4,26,-19,23,36.2,36.85,mat="trim",off=0.13)     # 9th-floor band
    for f in range(5,10):  # paler upper brickwork read as light spandrel bands
        z=4.2+f*3.83; s.band(-4,26,-19,23,z-0.22,z,mat="trim",off=0.05)
    # geometric parapet: wall band + stepped merlons + tall centre steps
    s.band(-4,26,-19,23,42.5,43.55,mat="wall",off=0.14)
    s.band(-4,26,-19,23,43.4,43.62,mat="trim",off=0.17)
    for u in range(-2,26,4):
        s.box(u-0.8,u+0.8,22.85,23.15,43.55,44.25,mat="wall")
        s.box(u-0.8,u+0.8,-19.15,-18.85,43.55,44.25,mat="wall")
    for v in range(-17,23,4):
        s.box(-4.15,-3.85,v-0.8,v+0.8,43.55,44.25,mat="wall")
        s.box(25.85,26.15,v-0.8,v+0.8,43.55,44.25,mat="wall")
    for (a,b,c,d) in ((7,15,22.85,23.15),(7,15,-19.15,-18.85),(-4.15,-3.85,-2,6),(25.85,26.15,-2,6)):
        s.box(a,b,c,d,43.55,44.5,mat="wall")
    s.box(9,13,22.85,23.15,44.5,45.6,mat="wall"); s.box(9,13,-19.15,-18.85,44.5,45.6,mat="wall")
    s.box(-4.15,-3.85,0,4,44.5,45.6,mat="wall"); s.box(25.85,26.15,0,4,44.5,45.6,mat="wall")
    # chevron panels (stepped V trim) below parapet, west + north faces
    for vc in (-12,2,16):
        for i in range(5):
            dz=abs(i-2)*0.34; s.box(-4.16,-3.98,vc-1.6+i*0.8,vc-0.85+i*0.8,40.55+dz,40.9+dz,mat="trim")
    for uc in (2,11,20):
        for i in range(5):
            dz=abs(i-2)*0.34; s.box(uc-1.6+i*0.8,uc-0.85+i*0.8,22.98,23.16,40.55+dz,40.9+dz,mat="trim")
    # central entry west with tufa surround + chevron above (no sign panel)
    s.win(segW(-4.07,-4,8),0.5,1.6,0.2,4.0,'door')
    s.box(-4.18,-3.98,-1.7,-1.25,0,4.35,mat="trim"); s.box(-4.18,-3.98,5.25,5.7,0,4.35,mat="trim")
    s.box(-4.18,-3.98,-1.7,5.7,4.05,4.4,mat="trim")
    for i in range(5):
        dz=abs(i-2)*0.3; s.box(-4.16,-4.0,0.2+i*0.75,0.9+i*0.75,4.65+dz,4.95+dz,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
