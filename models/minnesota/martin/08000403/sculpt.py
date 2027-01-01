#!/usr/bin/env python3
"""United States Post Office, Fairmont (08000403), 51-55 Downtown Plaza, Fairmont.
Evidence: 1926 Fairmont post office: one-story rectangular symmetrical Colonial/Georgian Revival, 61x69 ft, reddish-brown brick in American bond, buff limestone water table/sills, wide wooden dentiled cornice with parapet, flat tar-and-gravel roof, brick chimney; west elevation (Downtown Plaza/North Avenue) five bays with pedimented central entry, fluted pilasters, sidelights/transom, four steps and wrought-iron lampposts; north/south elevations five bays of tall 8x3 ft windows in recessed arches. Section 7 read in full; Photos PDF not digitized (banner page only), so text-only evidence, labelled as such.
MATCH: Score 90.0 point-in-footprint, area 403.1 m2 vs documented 61x69 ft (391 m2); footprint 22.5x17.8 m converges with documented dimensions.
Frame: u width 18.2 m at 90 deg, v depth 22.8 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000403"; NAME="United States Post Office, Fairmont"; GERS="312140e4-ca17-4621-8bef-4e6b93daf5f3"
ANG=90; EAVE=6.2; TOTAL=6.9
U0=-9.1; U1=9.1; V0=-11.4; V1=11.4; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-94.46205315, 43.65236112)
FOOTPRINTS=[
 {'gersId': '312140e4-ca17-4621-8bef-4e6b93daf5f3', 'version': 2, 'outline': [[-94.4621953, 43.6524394], [-94.4621906, 43.6522785], [-94.461911, 43.6522829], [-94.4619157, 43.6524437], [-94.4621953, 43.6524394]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005b77989b949d57c099cf5e2283d3454031e1e187949d57c025b1a4dc7dd3454069aa27f38f9d57c0ba9e8d017ed345409340de06909d57c099fd704683d345405b77989b949d57c099cf5e2283d34540",-94.46205315,43.65236112)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat roof behind parapet
 
    # Stage 2: openings/features
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,1.1,1.4,4.9,'arch')
    s.win(F,0.5,1.5,0.4,3.6,'door')
    for t in (0.44,0.56):
        s.win(F,t,0.55,1.2,3.6)
    for seg in (Lf,Rt):
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,1.0,1.4,4.9,'arch')
    for t in (0.3,0.5,0.7):
        s.win(Bk,t,1.0,1.6,4.4)
    s.win(Bk,0.12,1.2,0.3,2.8,'door')
 
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,5.55,6.05,mat='trim',off=0.12)  # dentiled cornice/parapet band
    s.band(U0,U1,V0,V1,0.7,1.0,mat='trim',off=0.08)  # limestone water table
    s.box(CU-2.2,CU+2.2,V1,V1+0.55,4.5,5.0,mat='trim')  # entry entablature
    s.pyramid(CU,V1+0.28,2.5,0.45,5.0,5.85,mat='trim')  # entry pediment
    for u in (CU-1.9,CU+1.9):
        s.box(u-0.28,u+0.28,V1,V1+0.3,0.4,4.5,mat='trim')  # fluted pilasters (simplified)
        s.column(u,V1+2.2,0,3.4,0.06,mat='accent')  # lampposts
    s.steps(F,0.5,w=3.0,top=0.55,n=4)
    s.chimney(CU-4,CV-3,EAVE,8.6,0.9)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m (Overture height 6.26 m, consistent with one tall story) / parapet total 6.9 m.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
