#!/usr/bin/env python3
"""Steinegger Lodging House (86001369), 27 East Monroe St., Phoenix.
Evidence: 1889 Steinegger Lodging House: 2-story brick 40x140ft, symmetrical 3-bay facade central entry, 1911 rear extension, c.1935 Moderne facade stucco upper, black Carrara glass entry/lobby surrounds, ceramic tile bar front, projecting brick piers, heavy cornice, 1/1 sash projecting lintels, flat roof parapets, neon sign (lettering not modelled). Text+photo viewed.
Match: point-in merged 35x49m footprint incl Professional Building; shrunk to documented 12.2m-wide x42.7m range at east side toward NRHP point, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="86001369"; NAME="Steinegger Lodging House"; GERS="1507b5fa-b7d9-485b-9b76-accdd78bb995"
ANG=0; EAVE=8.0; TOTAL=8.8
WALL=[0.76, 0.66, 0.55, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.07286171,33.4499555); CENTRE=(9.6, 11)
FOOTPRINTS=[{'gersId': '1507b5fa-b7d9-485b-9b76-accdd78bb995', 'version': 1, 'outline': [[-112.0730595, 33.4498503], [-112.0730594, 33.4498206], [-112.0727268, 33.4498217], [-112.0727023, 33.4498217], [-112.0726813, 33.4498218], [-112.0726829, 33.4498516], [-112.0726843, 33.450263], [-112.0727023, 33.4502625], [-112.0730614, 33.4502616], [-112.0730591, 33.4498854], [-112.0730595, 33.4498503]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000b00000060cac001ad045cc0434cd3b194b94040966a5501ad045cc09708afb893b94040bce24e8ea7045cc0fc43e9c193b9404004368c27a7045cc0fc43e9c193b94040f8a177cfa6045cc09103c0c293b940409f9e2dd6a6045cc0d206bbbc94b94040b1db0cdca6045cc0a7cccd37a2b9404004368c27a7045cc0bf0e9c33a2b9404066e6b809ad045cc083520f2ca2b94040364b1300ad045cc054f943d895b9404060cac001ad045cc0434cd3b194b94040",-112.07286171,33.4499555)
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
    # Stage 5 fix: merged footprint shrunk to documented 40x140ft range,
    # flagged; blank sign panel across upper facade removed -- Moderne
    # stucco upper, black Carrara glass entry surrounds, ceramic tile
    # bar front, projecting blank neon-sign blade (lettering omitted).
    flatblock(s,3.5,15.7,-10,32.7,8.0,par=0.55)
    # black Carrara glass panels flanking central entry, trim mullions
    s.box(4.0,7.3,32.7,32.86,0.3,3.5,mat="accent")
    s.box(11.9,15.2,32.7,32.86,0.3,3.5,mat="accent")
    for u in (4.8,5.9,7.0,12.7,13.8,14.9): s.box(u-0.07,u+0.07,32.84,32.92,0.3,3.5,mat="trim")
    s.box(4.0,15.2,32.84,32.92,3.35,3.6,mat="trim")
    s.box(11.9,15.2,32.86,32.94,0.3,1.15,mat="trim")  # ceramic tile bar front
    s.win(segN(7.6,11.6,32.86),0.5,1.6,0.2,3.5,'door')
    wins(s,segN(4.2,15,32.7),3,1.05,4.7,7.1)
    for uc in (5.85,9.6,13.35): s.box(uc-0.75,uc+0.75,32.68,32.86,7.1,7.32,mat="trim")
    wins(s,segE(15.7,-8,30),9,0.92,4.7,7.1); wins(s,segW(3.5,-8,30),9,0.92,4.7,7.1)
    wins(s,segS(4.2,15,-10),3,0.95,4.7,7.1)
    for u in (3.8,7.6,11.6,15.4): s.box(u-0.32,u+0.32,32.7,32.9,0,7.5,mat="trim")
    s.band(3.5,15.7,-10,32.7,7.45,8.0,mat="trim",off=0.16)  # heavy cornice
    s.band(3.5,15.7,-10,32.7,3.95,4.3,mat="trim",off=0.1)   # Moderne band
    # projecting vertical sign blade at NE corner (blank, no lettering)
    s.box(15.35,15.62,32.7,34.15,3.9,7.3,mat="accent")
    s.box(15.3,15.67,34.05,34.2,3.9,7.3,mat="trim")
    s.box(15.3,15.67,32.65,34.2,7.15,7.38,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
