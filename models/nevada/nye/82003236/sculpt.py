#!/usr/bin/env python3
"""McKim, H. A., Building (Main and Oddie Sts., Tonopah).
Evidence: 1906 two-story stone commercial, 30ft Main St facade x 66ft Oddie Ave, coursed ashlar street facades, quarry-stone rear/party walls, 2-story frame rear extension pressed-metal finish, Neoclassical Revival, central rectangular pediment at parapet, steel girder+three slender cast-iron columns over glazed storefront (orig. 3-bay+central entry), two 2nd-level paired double-hung openings flat-arch voussoirs/keystones, metal cornice both facades, symmetric Oddie 2nd-level windows (survey+photo looking SW viewed).
MATCH: REASSIGNED by documented size: nearest named Pace 158m2 22.4x7.1m is a different building; chosen 225m2 24.2x9.3m at 18.0m vs documented 20.1x9.1m/184m2 incl. rear extension.
Frame u at 18.89 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -12.11..12.11 m, V -4.64..4.64 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003236"; NAME='McKim, H. A., Building'; GERS="d04031b0-d190-4016-a0da-6100bdf22f13"
ANG=18.89; EAVE=7.6; TOTAL=8.6
U0,U1,V0,V1=-12.11,12.11,-4.64,4.64
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.2318349, 38.069361549999996)
FOOTPRINTS=[
 {'gersId': 'd04031b0-d190-4016-a0da-6100bdf22f13', 'version': 1, 'outline': [[-117.2319828, 38.0693658], [-117.2319481, 38.0692865], [-117.231687, 38.0693573], [-117.2317217, 38.0694366], [-117.2319828, 38.0693658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002cf62ced84e5dc0fe3a81fae0084340a3f7d73cd84e5dc0f3c64961de08434022fab5f5d34e5dc0939e33b3e008434081d14087d44e5dc09e126b4ce308434002cf62ced84e5dc0fe3a81fae0084340",-117.2318349,38.069361549999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')
    #2
    W(F,[0.22,0.5,0.78],2.6,0.3,3.3); W(F,[0.3,0.7],1.7,4.6,6.9); W(B,[0.2,0.4,0.6,0.8],1.1,4.6,6.9); W(B,[0.3,0.7],1.1,1.2,3.2)
    W(L,[0.3,0.7],1.2,4.6,6.9); W(R,[0.5],1.2,4.6,6.9); W(F,[0.5],1.5,0.2,3.1,'door')
    for t in (0.36,0.5,0.64):
     u=U0+(U1-U0)*t; s.column(u,V0-0.25,0.2,3.7,0.11,mat='trim')
    #3
    s.band(U0,U1,V0,V1,3.65,3.95); s.band(U0,U1,V0,V1,EAVE-0.35,EAVE-0.05)
    s.box(-2.2,2.2,V0-0.25,V0+0.25,EAVE,EAVE+1.0,mat='trim'); s.box(-2.6,2.6,V0-0.3,V0+0.3,EAVE+0.95,TOTAL,mat='trim')

    #5 judge fix: steel girder + cast-iron columns over 3-bay glazed storefront,
    # enlarged central pediment, paired upper sash/keystones, metal cornice
    s.box(-4.7,4.7,V0-0.5,V0-0.02,3.5,3.95,mat='roof')
    for u in (-3.38,0,3.38):
     s.column(u,V0-0.28,0.15,3.55,0.17,mat='roof'); s.box(u-0.28,u+0.28,V0-0.55,V0-0.02,3.3,3.55,mat='trim')
    for u in (-6.3,-3.39,3.39,6.3): W(F,[(u-U0)/(U1-U0)],0.85,4.6,6.9)
    for u in (-4.84,4.84):
     s.box(u-1.55,u+1.55,V0-0.22,V0+0.02,6.9,7.18,mat='trim'); s.box(u-0.22,u+0.22,V0-0.3,V0+0.02,6.85,7.35,mat='trim')
    s.box(-3.5,3.5,V0-0.4,V0+0.4,EAVE,EAVE+1.15,mat='trim'); s.box(-3.9,3.9,V0-0.48,V0+0.48,EAVE+1.15,TOTAL+0.4,mat='trim')
    s.brackets(F,EAVE-0.02,n=20); s.box(U0,U1,V0-0.32,V0+0.05,EAVE-0.32,EAVE-0.02,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories commercial; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
