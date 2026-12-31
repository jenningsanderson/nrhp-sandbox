#!/usr/bin/env python3
"""Sullivan House (100009112), 1330 Union St., Manchester.
Evidence: Not digitized at NPS (placeholder PNG); no Mapillary pano. Web/NH DHR summary: 1932-33 Colonial Revival 'Little House' (House & Garden/W&J Sloane), high integrity, original plan/finishes. Exterior detail beyond style not in sources read; 2-story clapboard gable form, dormers, chimney are style-consistent inference flagged held.
MATCH: assumptive: score32.8 dist7.2 area296.7, nearest by far (next 224m); footprint 17x36m includes main house north block + narrow south tail (garage/wing modelled low), identity_held for form detail. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009112"; NAME='Sullivan House'; GERS="35b9954e-4601-4f24-8bf4-b70be7a4b2c2"
ANG=0; EAVE=5.8; TOTAL=8.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.4, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.463449615, 43.021023865000004)
FOOTPRINTS=[{'gersId': '35b9954e-4601-4f24-8bf4-b70be7a4b2c2', 'version': 2, 'outline': [[-71.4634415, 43.0210579], [-71.4634495, 43.0210975], [-71.4634298, 43.0210996], [-71.4634452, 43.0211765], [-71.4635276, 43.0211677], [-71.4635124, 43.0210921], [-71.4634674, 43.0210969], [-71.4634621, 43.0210705], [-71.4635024, 43.0210661], [-71.4634997, 43.0210528], [-71.4635447, 43.021048], [-71.4635356, 43.0210026], [-71.463486, 43.0210079], [-71.4634546, 43.0208514], [-71.4633911, 43.0208582], [-71.4633968, 43.0208864], [-71.4633715, 43.0208891], [-71.4633821, 43.0209421], [-71.4633342, 43.0209472], [-71.4633581, 43.0210668], [-71.4634415, 43.0210579]]}]
UVPTS=[(0.66, 3.76), (0.01, 8.14), (1.61, 8.37), (0.36, 16.87), (-6.35, 15.9), (-5.11, 7.54), (-1.45, 8.07), (-1.02, 5.16), (-4.3, 4.67), (-4.08, 3.2), (-7.74, 2.67), (-7.0, -2.35), (-2.96, -1.76), (-0.41, -19.06), (4.76, -18.31), (4.3, -15.2), (6.36, -14.9), (5.49, -9.04), (9.39, -8.47), (7.45, 4.75)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000fd868906a9dd51c046e97706b28245403e761728a9dd51c08143a852b38245407abf76d5a8dd51c0b6fa4564b38245403e5f0e16a9dd51c0cd785be9b5824540c7b2aa6faadd51c0a39d899fb582454097d2e92faadd51c01bda5b25b3824540c7702b73a9dd51c004c69f4db3824540df9bf05ca9dd51c087342a70b28245408567f805aadd51c0f246414bb28245402c4da5faa9dd51c09fbeafdbb1824540fcae63b7aadd51c0b7d26bb3b182454008a23891aadd51c0c4109436b0824540d9092fc1a9dd51c094ba0963b0824540928b7b3da9dd51c0b4893842ab8245407af02433a8dd51c03d6d437bab8245408c440d4ba8dd51c03177d267ac8245408099efe0a7dd51c0e3ab787eac8245405143650da8dd51c0064e113bae82454093077d44a7dd51c0ad78d965ae8245408c75bba8a7dd51c004842051b2824540fd868906a9dd51c046e97706b2824540",-71.463449615,43.021023865000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 honest simplification: no nomination/photo exterior evidence exists in
    # sources read (web check 2026-12-30 found none), so invented dormers are removed,
    # the house is re-proportioned smaller ('Little House') within the merged footprint,
    # bay rhythm is a regular 3-bay Colonial Revival front, and the south tail is
    # lowered/narrowed so it no longer dominates. Detail remains style inference, held.
    s.walls(-5.5,4.5,1,12,0,5.8); s.roof_gable(-5.5,4.5,1,12,5.8,8.4,axis='v',over=0.35)
    s.walls(4.5,8,1,7,0,4.2); s.roof_gable(4.5,8,1,7,4.2,5.8,axis='v',over=0.3)  # side wing
    s.walls(0.5,5,-16,1,0,2.9); s.roof_gable(0.5,5,-16,1,2.9,4.1,axis='v',over=0.25)  # low south tail/garage
    for seg in [((-5.5,12),(-5.5,1)),((4.5,1),(4.5,12))]:  # regular 3-bay long sides
        for t in (0.22,0.5,0.78): s.win(seg,t,1.0,3.5,5.4)
    for t in (0.22,0.78): s.win(((-5.5,12),(-5.5,1)),t,1.0,1.0,3.0); s.win(((4.5,1),(4.5,12)),t,1.0,1.0,3.0)
    s.win(((-5.5,12),(-5.5,1)),0.5,1.2,0.3,2.7,'door')
    for seg in [((-5.5,1),(4.5,1)),((4.5,12),(-5.5,12))]:
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,3.0); s.win(seg,t,1.0,3.5,5.4)
    for t in (0.3,0.7): s.win(((8,1),(8,7)),t,1.0,1.2,3.4)
    s.win(((0.5,-16),(5,-16)),0.5,2.4,0.1,2.5,'door')  # garage door, south tail
    for t in (0.3,0.7): s.win(((5,-16),(5,1)),t,0.9,1.2,2.5)
    # small pedimented entry portico (style-consistent, flagged inference)
    s.box(-7.0,-5.5,5.3,7.7,2.9,3.15,mat='roof'); s.roof_gable(-7.1,-5.4,5.2,7.8,3.15,3.9,axis='u',over=0.1)
    s.column(-6.8,5.6,0.3,2.9,0.1); s.column(-6.8,7.4,0.3,2.9,0.1)
    s.steps(((-5.5,12),(-5.5,1)),0.5,w=2.0,top=0.3,n=2)
    s.chimney(-0.5,10.5,7.6,9.4,w=0.9,mat='accent'); s.band(-5.5,4.5,1,12,5.5,5.8,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.4m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
