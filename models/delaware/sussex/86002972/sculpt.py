#!/usr/bin/env python3
"""First National Bank of Seaford (118 Pine St., Seaford).
Evidence: NPS Text description + Photo 1 viewed (view from southeast). 1868 five-bay two-story rectangular center-hall brick Italianate bank, two interior end chimneys at each side, rear two-story frame addition shingled on second story, low hip-roofed dormers front and rear, brackets at roof line of main part and rear addition, four-over-four sash regularly spaced with plain marble lintels and panelled wood shutters, recessed doorway with double panelled door and transom.
MATCH: Top candidate chosen (score 90.0, point-in-footprint, 275.3 m2) but footprint is MERGED: outline decomposes into NE block (u-4.3..6.6, v1.3..13.4; NRHP point inside it) + SW block + link, i.e. bank merged with a neighbouring building. Modelled the NE block as the five-bay bank (SE front, 12.1 m wide) with inferred rear frame addition NW; SW block not modelled. Identity confident for NE block; footprint fit partial due to merge.
Frame u at -49 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002972"; NAME="First National Bank of Seaford"; GERS="de246666-ea92-4f55-9d63-f1202db5acdf"
ANG=-49; EAVE=7.0; TOTAL=9.2
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.14, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.612095475, 38.641965524999996)
FOOTPRINTS=[
 {'gersId': 'de246666-ea92-4f55-9d63-f1202db5acdf', 'version': 2, 'outline': [[-75.6122021, 38.6420091], [-75.612274, 38.6419593], [-75.6121725, 38.6418697], [-75.6121165, 38.6419084], [-75.6121329, 38.6419229], [-75.6121011, 38.6419449], [-75.6120825, 38.6419285], [-75.6120536, 38.6419484], [-75.6120321, 38.6419295], [-75.6119858, 38.6419615], [-75.6119971, 38.6419715], [-75.6119387, 38.6420118], [-75.6120096, 38.6420744], [-75.6121153, 38.6420013], [-75.6121351, 38.6420187], [-75.6121787, 38.6419885], [-75.6122021, 38.6420091]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000b982b7512ee752c0011eac5a2d5243403b8c497f2fe752c0796eebb82b524340adc090d52de752c08ce54cc928524340e335afea2ce752c08b83f00d2a5243409093782f2de752c0d80693872a5243401f9617aa2ce752c0c0aa1f402b5243400dfd135c2ce752c067ef8cb62a5243408ad9dce22be752c019dc7b5d2b5243408a66af882be752c0386bf0be2a52434073277dc62ae752c043e55fcb2b524340cc6fe2f52ae752c066bb421f2c52434008eaef002ae752c0b35252712d524340a235502a2be752c0a6cc727e2f52434066b8a6e52ce752c0a7be3d192d524340f5ceb2382de752c0d1f533ab2d524340b3f391ef2de752c03cf4ddad2c524340b982b7512ee752c0011eac5a2d524340",-75.612095475,38.641965524999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-4.5,6.0,1.1,13.6,0,0.4,mat='trim')
    s.walls(-4.3,5.8,1.3,13.4,0,7.0)  # NE block of merged footprint = bank, front SE (u+)
    s.roof_hip(-4.3,5.8,1.3,13.4,7.0,8.6,inset=3.0,over=0.45)
    # stage-5: documented rear frame addition REMOVED as a volume - its position/size were
    # inferred and it sat entirely outside the merged footprint outline (west of u=-4.3 at
    # v3.5..11 the outline extends no further than u=-4.18); not reinvented elsewhere.
def openings(s):
    F=((5.8,1.3),(5.8,13.4))
    for v in (2.9,5.1,9.6,11.9): s.win(F,(v-1.3)/12.1,1.0,1.0,3.1); s.win(F,(v-1.3)/12.1,1.0,4.15,6.25)
    s.win(F,(7.35-1.3)/12.1,1.5,0.1,3.2,"door",mat='trim'); s.win(F,(7.35-1.3)/12.1,1.0,4.15,6.25)
    for seg in (((5.8,1.3),(-4.3,1.3)),((-4.3,13.4),(5.8,13.4))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.0,1.0,3.1); s.win(seg,t,1.0,4.15,6.25)
def refine(s):
    s.band(-4.3,5.8,1.3,13.4,6.55,7.02,mat='trim',off=0.16)  # bracketed cornice
    s.brackets(((5.8,1.3),(5.8,13.4)),6.55,n=13); s.brackets(((5.8,1.3),(-4.3,1.3)),6.55,n=10); s.brackets(((-4.3,13.4),(5.8,13.4)),6.55,n=10)
    for v in (2.9,5.1,7.35,9.6,11.9):  # marble lintels + panelled shutters, front
        for h0,h1 in ((1.0,3.1),(4.15,6.25)):
            s.box(5.8,5.95,v-0.68,v+0.68,h1,h1+0.18,mat='trim')
            s.box(5.8,5.92,v-0.95,v-0.58,h0,h1,mat='trim'); s.box(5.8,5.92,v+0.58,v+0.95,h0,h1,mat='trim')
    for vv in (1.3,13.4):  # marble lintels + panelled shutters on end elevations too, Photo 1 (stage-5)
        sgn=-1 if vv<7 else 1
        for uu in (3.58,0.75,-2.08):
            for h0,h1 in ((1.0,3.1),(4.15,6.25)):
                s.box(uu-0.68,uu+0.68,min(vv,vv+sgn*0.15),max(vv,vv+sgn*0.15),h1,h1+0.18,mat='trim')
                s.box(uu-0.95,uu-0.58,min(vv,vv+sgn*0.12),max(vv,vv+sgn*0.12),h0,h1,mat='trim')
                s.box(uu+0.58,uu+0.95,min(vv,vv+sgn*0.12),max(vv,vv+sgn*0.12),h0,h1,mat='trim')
    # low HIP-roofed dormers front/rear (stage-5: was gable-form dormer())
    s.walls(3.3,5.15,6.6,8.1,7.05,8.3,sides="NSE"); s.pyramid(4.22,7.35,1.05,0.92,8.3,8.78)
    s.win(((5.15,6.6),(5.15,8.1)),0.5,0.95,7.3,8.15)
    s.walls(-3.65,-1.8,6.6,8.1,7.05,8.3,sides="NSW"); s.pyramid(-2.72,7.35,1.05,0.92,8.3,8.78)
    s.win(((-3.65,8.1),(-3.65,6.6)),0.5,0.95,7.3,8.15)
    for uu in (-0.8,2.2):  # two interior end chimneys at EACH side, Photo 1 (stage-5: was one per end)
        s.chimney(uu,2.0,7.8,9.2,0.85); s.chimney(uu,12.7,7.8,9.2,0.85)
    s.steps(((5.8,1.3),(5.8,13.4)),0.5,w=2.2,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/hip top 8.6 m, chimneys 9.2 m from Photo 1 proportions (two tall stories, low hip, dormers); Overture height 4.94 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
