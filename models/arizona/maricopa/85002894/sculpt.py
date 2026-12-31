#!/usr/bin/env python3
"""Valley Plumbing & Sheet Metal (85002894), 530 W. Adams, Phoenix.
Evidence: Valley Plumbing & Sheet Metal: 1-story 50x100ft, brick with concrete/stucco Moderne-Art Deco facade, wood-truss roof asphalt sheeting behind parapet, plate-glass aluminum storefront (boarded at survey), 2 entry bays single-light panel doors, Moderne pilaster motifs. Text+photo viewed: tall sign parapet panel, dark storefront.
Match: point-in merged 61x45m footprint; shrunk to documented 15.2x30.5m range offset toward NRHP point within footprint, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002894"; NAME="Valley Plumbing & Sheet Metal"; GERS="5fac9d02-d79e-43e0-bf04-6b8ffce73c2e"
ANG=0; EAVE=6.2; TOTAL=7.0
WALL=[0.8, 0.74, 0.66, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.08065919,33.44947421); CENTRE=(-10, 8)
FOOTPRINTS=[{'gersId': '5fac9d02-d79e-43e0-bf04-6b8ffce73c2e', 'version': 1, 'outline': [[-112.0805112, 33.4494002], [-112.0805112, 33.4494137], [-112.0803478, 33.4494143], [-112.0803495, 33.4497945], [-112.0810042, 33.4497925], [-112.0810025, 33.4494105], [-112.0808342, 33.449411], [-112.0808341, 33.4493986], [-112.0808341, 33.4493899], [-112.0805111, 33.4493909], [-112.0805112, 33.4494002]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000b0000008dbd721827055cc06ee81cf285b940408dbd721827055cc0ebef5b6386b940408e53196b24055cc0686d646886b94040ffaf3a7224055cc0d9b5bddd92b94040ac753d2c2f055cc038bef6cc92b940403b191c252f055cc050fd834886b940407e5935632c055cc038bbb54c86b94040b4f9c9622c055cc021efb0e485b94040b4f9c9622c055cc08cd3b59b85b94040c25d071827055cc05c4f19a485b940408dbd721827055cc06ee81cf285b94040",-112.08065919,33.44947421)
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
    # Stage 5 fix: merged footprint -- documented 50x100ft range shrunk/
    # offset toward NRHP point, placement within parcel unverified and
    # flagged; Moderne pilasters/sign parapet strengthened, generic
    # side windows reduced to small high warehouse openings.
    flatblock(s,-18,-2.8,-7,23.5,6.2,par=0.7)
    s.box(-17.5,-3.3,23.45,23.62,6.2,6.75,mat="wall")
    s.box(-15.5,-5.3,23.45,23.62,6.75,7.0,mat="wall")
    s.box(-15,-5.8,23.62,23.7,6.35,6.9,mat="trim")  # blank sign panel
    store(s,segN(-17.5,-15.3,23.5),2,0.3,3.8); store(s,segN(-11.7,-8.8,23.5),3,0.3,3.8)
    store(s,segN(-5.2,-3.3,23.5),2,0.3,3.8)
    s.win(segN(-15,-12,23.5),0.5,1.3,0.2,3.4,'door')
    s.win(segN(-8.5,-5.5,23.5),0.5,1.3,0.2,3.4,'door')
    wins(s,segE(-2.8,-4,20),5,0.85,3.4,5.2); wins(s,segW(-18,-4,20),5,0.85,3.4,5.2)
    wins(s,segS(-17,-3.8,-7),4,0.9,2.6,4.8)
    wins(s,segN(-17,-3.8,23.5),6,0.95,4.7,5.7)
    s.box(-17.8,-3.0,23.5,23.68,3.85,4.15,mat="trim")  # storefront transom band
    for u in (-17.6,-13.8,-10.4,-7.0,-3.4):  # Moderne pilasters + stepped caps
        s.box(u-0.32,u+0.32,23.5,23.7,0,6.2,mat="trim")
        s.box(u-0.45,u+0.45,23.5,23.74,5.55,5.9,mat="trim")
        s.box(u-0.45,u+0.45,23.5,23.74,0,0.65,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
