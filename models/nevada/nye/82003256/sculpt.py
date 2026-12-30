#!/usr/bin/env python3
"""Water Company of Tonapah Building (Burro and Brougher Aves., Tonopah).
Evidence: Single-story wood frame rectangular ~30x50ft original double-pitched metal roof, shiplap siding shingled skirt below floor main west facade, offset doorway+three independent 2-over-2 double-hung, single-run stair to entry deck, louvered gable ventilators, painted 'Water Co. of Tonopah' gable signage (lettering not modelled), side half/full double-hung (survey+photo looking east viewed).
MATCH: Same point as Firehouse; chosen 119m2 at 8.5m vs documented 139m2, Firehouse assigned combined 398m2.
Frame u at -45.00 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.49..6.64 m, V -6.59..4.53 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003256"; NAME='Water Company of Tonapah Building'; GERS="33acaebc-135e-4199-b569-137346a1a110"
ANG=-45.00; EAVE=4.4; TOTAL=7.0
U0,U1,V0,V1=-6.49,6.64,-6.59,4.53
WALL=[0.74, 0.66, 0.54, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-117.229781375, 38.068291625)
FOOTPRINTS=[
 {'gersId': '33acaebc-135e-4199-b569-137346a1a110', 'version': 1, 'outline': [[-117.229818, 38.068344], [-117.229887, 38.068291], [-117.229781, 38.068207], [-117.229726, 38.068251], [-117.229758, 38.068276], [-117.229723, 38.068303], [-117.229768, 38.068339], [-117.22979, 38.068322], [-117.229818, 38.068344]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000e828e56b54e5dc05d70067fbf084340a3b1f677b64e5dc03ace6dc2bd084340800f5ebbb44e5dc0dc2dc901bb0843409e42aed4b34e5dc0ab75e272bc084340a4ffe55ab44e5dc0048d9944bd084340e60819c8b34e5dc0fe9b1727be084340b66ad784b44e5dc04b051555bf084340a9bc1de1b44e5dc075cc79c6be0843400e828e56b54e5dc05d70067fbf084340",-117.229781375,38.068291625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.8,mat='trim'); s.walls(U0,U1,V0,V1,0.8,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    #2
    W(F,[0.22,0.52,0.82],1.05,1.7,3.9); W(F,[0.37],1.15,0.8,3.4,'door')
    W(B,[0.3,0.7],1.05,1.7,3.9); W(L,[0.3,0.65],1.0,1.9,3.9); W(R,[0.3,0.65],1.0,2.4,3.9)
    s.steps(F,0.37,w=1.8,top=0.8,n=4); s.win(F,0.52,0.8,5.2,6.1)
    #3
    s.box(-2.6,2.6,V0-0.18,V0+0.05,4.55,5.15,mat='trim'); s.band(U0,U1,V0,V1,EAVE-0.28,EAVE-0.02); s.chimney(U1-1.6,V1-1.6,EAVE+0.8,TOTAL+0.3,0.65,mat='trim')

    #5 judge fix: louvered gable ventilators, gable sign panel (no lettering),
    # shingled skirt, attached stair/entry deck, offset door + 2/2 sash
    s.box(-0.78,0.92,V0-0.28,V0+0.02,4.95,6.35,mat='accent')
    for h in (5.25,5.6,5.95): s.box(-0.85,0.99,V0-0.36,V0-0.2,h,h+0.13,mat='trim')
    s.box(-2.95,2.95,V0-0.3,V0-0.08,4.42,5.28,mat='trim'); s.box(-2.65,2.65,V0-0.38,V0-0.26,4.56,5.14,mat='accent')
    s.band(U0,U1,V0,V1,0,0.88,mat='roof',off=0.16)
    s.box(-2.95,-0.35,V0-1.75,V0+0.05,0.52,0.82,mat='trim')
    for u in (-2.75,-0.55): s.column(u,V0-1.55,0,0.55,0.14,mat='trim')
    s.steps(((U0,V0-1.8),(U1,V0-1.8)),0.375,w=1.9,top=0.62,n=4)
    s.rail(((-2.9,V0-1.68),(-0.4,V0-1.68)),0.82,1.6,n=9)
    for t in (0.22,0.52,0.82):
     u=U0+(U1-U0)*t; s.box(u-0.8,u+0.8,V0-0.26,V0+0.02,3.9,4.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
