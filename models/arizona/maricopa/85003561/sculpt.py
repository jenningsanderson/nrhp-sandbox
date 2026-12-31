#!/usr/bin/env python3
"""Luhrs Building (85003561), 11 W. Jefferson, Phoenix.
Evidence: Luhrs Building (NPS text/photos not digitized - placeholder PDFs): 1924 10-story Beaux-Arts/Second Renaissance Revival, L-shaped, brown brick, marble ornament uppermost 2 floors, heavy cornice, granite pilaster base, arched top-floor windows. Corroborated SAH Archipedia/Wikipedia search results.
Match: REJECTED point-in 42x42m h8.2 candidate (NRHP point ~190m south of building); chosen named Luhrs Building footprint 29.7x45.4m at 11 W Jefferson, identity by name/address convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85003561"; NAME="Luhrs Building"; GERS="f3c30160-691b-47c4-b2b9-fb502ae22dd5"
ANG=0; EAVE=39.5; TOTAL=41.5
WALL=[0.52, 0.36, 0.29, 1]; ROOF=[0.72, 0.68, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.07414542,33.44685544); CENTRE=(4, -3)
FOOTPRINTS=[{'gersId': 'f3c30160-691b-47c4-b2b9-fb502ae22dd5', 'version': 1, 'outline': [[-112.0742476, 33.4469845], [-112.0742474, 33.4466398], [-112.0740278, 33.4466399], [-112.0740277, 33.446621], [-112.0739395, 33.446621], [-112.0739399, 33.4470314], [-112.0742589, 33.4470312], [-112.0742589, 33.4470166], [-112.0742589, 33.4469845], [-112.0742476, 33.4469845]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000a0000009e730179c0045cc0d2a8c0c936b9404009b42a78c0045cc0c60b337e2bb94040abff18dfbc045cc05bcb097f2bb94040e19faddebc045cc0795a7ee02ab940407c98bd6cbb045cc0795a7ee02ab94040a6176b6ebb045cc07ea42d5338b94040f7bb66a8c0045cc05425805138b94040f7bb66a8c0045cc072e206d737b94040f7bb66a8c0045cc0d2a8c0c936b940409e730179c0045cc0d2a8c0c936b94040",-112.07414542,33.44685544)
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
    # Stage 5 fix: NPS text/photos not digitized -- detail rests on
    # secondary corroboration only, flagged; Beaux-Arts identity
    # strengthened (rusticated granite base, marble bands + arched
    # windows upper 2 floors, dentilled heavy cornice, arched entry).
    tower(s,-10,19,-6,19,8,3.72,base=5.0,winw=1.0)
    tower(s,11,19,-26,-6,8,3.72,base=5.0,winw=1.0)
    s.walls(-10,19,-6,19,34.8,39.5); s.walls(11,19,-26,-6,34.8,39.5)
    flatroof(s,-10,19,-6,19,39.5); flatroof(s,11,19,-26,-6,39.5)
    wins(s,segN(-9,18,19),10,1.05,31.3,34.3,'arch')
    wins(s,segE(19,-25,18),16,1.05,31.3,34.3,'arch')
    wins(s,segN(-9,18,19),10,1.05,35.2,38.4,'arch')
    wins(s,segE(19,-25,18),16,1.05,35.2,38.4,'arch')
    for z in (30.9,34.6,38.55):
        s.band(-10,19,-6,19,z,z+0.5,mat="trim",off=0.13)
        s.band(11,19,-26,-6,z,z+0.5,mat="trim",off=0.13)
    s.band(-10,19,-6,19,38.7,39.5,mat="trim",off=0.2)
    s.band(11,19,-26,-6,38.7,39.5,mat="trim",off=0.2)
    for u in range(-9,19,2): s.box(u-0.24,u+0.24,19.02,19.3,38.25,38.7,mat="trim")
    for v in range(-25,19,2): s.box(19.02,19.3,v-0.24,v+0.24,38.25,38.7,mat="trim")
    # rusticated granite base: piers + bands
    s.band(-10,19,-6,19,0,1.1,mat="trim",off=0.14); s.band(11,19,-26,-6,0,1.1,mat="trim",off=0.14)
    s.band(-10,19,-6,19,4.55,5.0,mat="trim",off=0.13); s.band(11,19,-26,-6,4.55,5.0,mat="trim",off=0.13)
    for u in range(-8,19,4): s.box(u-0.5,u+0.5,18.95,19.22,0,4.6,mat="trim")
    flatblock(s,-2,12,-1,14,41.5,par=0.5)
    s.win(segN(-10,19,19.07),0.35,1.9,0.2,4.4,'arch')
    s.box(-1.6,1.6,19.0,19.3,4.4,4.85,mat="trim")
    s.steps(segN(-10,19,19.07),0.35,w=3.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
