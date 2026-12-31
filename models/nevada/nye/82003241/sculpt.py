#!/usr/bin/env python3
"""Sawle, Judge W. A., House (155 Central St., Tonopah).
Evidence: 1904 single-story frame/shiplap T-plan perpendicular to street creating front recess, intersecting hipped roof, veranda around three front wall planes hipped roof on six routed posts jig-cut brackets/turned balustrade, two front entrances each with single 2-over-2 double-hung, other discrete 2-over-2 windows plain casings/cornice moulding (survey+photo front facing SW viewed).
MATCH: Top 1.3m score38.7 but 596m2 merged outline 36x24m; T-house sub-volume centred, anchor unverified.
Frame u at 109.66 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -5.62..9.38 m, V -8.32..3.68 m from the Overture footprint extents in that
frame (capped to documented sub-volume, merged footprint); unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003241"; NAME='Sawle, Judge W. A., House'; GERS="f4117e5e-3bf4-4374-b8fd-ab82d5c42ae8"
ANG=109.66; EAVE=3.7; TOTAL=6.2
U0,U1,V0,V1=-5.62,9.38,-8.32,3.68
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-117.23252064, 38.06836151)
FOOTPRINTS=[
 {'gersId': 'f4117e5e-3bf4-4374-b8fd-ab82d5c42ae8', 'version': 2, 'outline': [[-117.2325602, 38.0681945], [-117.232306, 38.068266], [-117.2324452, 38.0685747], [-117.232639, 38.0685204], [-117.2326031, 38.0684395], [-117.2325407, 38.0684568], [-117.2324902, 38.0683438], [-117.2325389, 38.0683305], [-117.2325045, 38.0682545], [-117.2325786, 38.0682344], [-117.2325602, 38.0681945]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007a562d44e24e5dc02fa2ed98ba084340882afc19de4e5dc0e1b6b6f0bc0843402e07d561e04e5dc0a0ea460ec70843408c31b08ee34e5dc0ee8dc646c5084340b0dc1cf8e24e5dc0962023a0c20843404b5f63f2e14e5dc02b984231c3084340fe68931ee14e5dc033f1587dbf0843400fa3d6eae14e5dc0e068c70dbf08434010eb8d5ae14e5dc005a73e90bc084340f72f5a91e24e5dc0293ba2e7bb0843407a562d44e24e5dc02fa2ed98ba084340",-117.23252064,38.06836151)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(-4,4,-6,6,0,EAVE); s.walls(-7.5,7.5,1,6,0,EAVE)
    s.roof_hip(-4,4,-6,6,EAVE,TOTAL,2.8,over=0.45); s.roof_hip(-7.5,7.5,1,6,EAVE,TOTAL-0.4,2.2,over=0.45)
    #2
    W(((-7.5,1),(-4,1)),[0.5],1.0,1.1,3.0); W(((4,1),(7.5,1)),[0.5],1.0,1.1,3.0)
    W(((-4,-6),(4,-6)),[0.3,0.7],1.0,1.1,3.0); W(((-7.5,6),(7.5,6)),[0.2,0.5,0.8],1.0,1.1,3.0)
    s.box(-7.7,-3.8,-1.2,1.2,0.2,0.45,mat='trim'); s.box(3.8,7.7,-1.2,1.2,0.2,0.45,mat='trim')
    for u in (-7.2,-5.6,-4.2,4.2,5.6,7.2): s.column(u,-0.9,0.45,3.2,0.11)
    s.roof_hip(-7.9,-3.6,-1.5,1.4,3.2,4.1,1.2,over=0.2); s.roof_hip(3.6,7.9,-1.5,1.4,3.2,4.1,1.2,over=0.2)
    W(((-4,-6),(-4,1)),[0.5],1.1,0.45,2.8,'door'); W(((4,1),(4,-6)),[0.5],1.1,0.45,2.8,'door')
    #3
    s.rail(((-7.7,-1.2),(-3.8,-1.2)),0.45,1.2,n=10); s.rail(((3.8,-1.2),(7.7,-1.2)),0.45,1.2,n=10)
    s.brackets(((-7.7,-1.2),(-3.8,-1.2)),3.2,n=7); s.chimney(0,3.5,EAVE+1.0,TOTAL+0.5,0.7,mat='trim')

    #5 judge fix: veranda around three front planes - extended side decks,
    # posts/brackets/balustrade, two entrances emphasised (merged trace noted)
    for sgn in (-1,1):
     a,b=(sgn*5.3,sgn*3.9) if sgn<0 else (3.9,5.3)
     s.box(a,b,-6.1,1.2,0.18,0.45,mat='trim'); s.roof_shed_u(a-0.15,b+0.15,-6.3,1.35,3.15,3.65,over=0.12)
     for v in (-5.6,-3.2,-0.8): s.column(sgn*5.05,v,0.45,3.2,0.14,mat='trim')
     s.rail(((sgn*5.25,-6.0),(sgn*5.25,1.1)),0.45,1.2,n=16)
     s.brackets(((sgn*5.25,-6.0),(sgn*5.25,1.1)),3.2,n=9)
    s.brackets(((3.8,-1.2),(7.7,-1.2)),3.2,n=7)
    s.rail(((-7.7,1.15),(-5.3,1.15)),0.45,1.2,n=8); s.rail(((5.3,1.15),(7.7,1.15)),0.45,1.2,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
