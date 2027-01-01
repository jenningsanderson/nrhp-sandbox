#!/usr/bin/env python3
"""Glascock County Courthouse (80001082), Main St., Gibson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1918 (remodelled), Neoclassically derived, long narrow two-story brick-masonry, hipped roof with gabled pavilions, projecting central front pavilion with pilastered broken-pedimented entry, second-floor Georgian Revival window, oculus in gable, paired sash under flat stone lintels flanking at each floor; broader side elevations similar, no entries; 1942 rear addition similarly detailed; brick with stone details. Photos PDF is 1-page not-digitized placeholder; Mapillary pano search 300m returned 0. TEXT-ONLY, front assumed north (+v) short end.
MATCH: score 58.3, dist 6.7m, name-sim 1.00 exact, margin 42.4 over 1476m2 neighbour; 15.3x27.1m rectangle = long narrow plan. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001082"; NAME="Glascock County Courthouse"; GERS="07e0ea59-3a67-4793-bccf-fdaa4a149f9d"
ANCHOR=(-82.59463278,33.23309875)
FOOTPRINTS=[{'gersId': '07e0ea59-3a67-4793-bccf-fdaa4a149f9d', 'version': 2, 'outline': [[-82.5945421, 33.2332169], [-82.5947062, 33.233225], [-82.5947235, 33.2329806], [-82.5945593, 33.2329725], [-82.5945421, 33.2332169]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000017e64efa0ca654c0f02f270dda9d40409fee97aa0fa654c007ce1951da9d404069aa27f30fa654c01dcdec4ed29d4040174273420da654c0062ffa0ad29d404017e64efa0ca654c0f02f270dda9d4040",-82.59463278,33.23309875)
ANG=-3; EAVE=7.4; TOTAL=9.8
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-7.7,7.7,-13.6,12.9
WALL=[0.52,0.28,0.22,1]; ROOF=[0.32,0.33,0.35,1]; ACCENT=[0.85,0.82,0.75,1]; TEXTURE="brick"
F=((U0,13.6),(U1,13.6)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: long narrow two-story mass, hipped roof, projecting central front pavilion, rear addition mass
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-2.7,2.7,V1,13.6,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.0,over=0.35)
    s.roof_gable(-2.7,2.7,10.5,13.6,EAVE,9.3,axis='v',over=0.25)
    # === STAGE2 ===
    # front: central entry + Georgian Revival window above; paired sash flanking, flat stone lintels (trim stage 3)
    s.win(F,0.5,1.7,0.2,3.1,'door'); s.win(F,0.5,1.5,4.2,6.8,'arch')
    Fm=((U0,V1),(U1,V1))  # main front wall behind pavilion; paired sash flank ON this wall (stage-5: were floating at pavilion face)
    for t in (0.13,0.24,0.76,0.87):
        s.win(Fm,t,0.95,1.1,3.2); s.win(Fm,t,0.95,4.3,6.6)
        u=U0+(U1-U0)*t
        for h in (3.2,6.6): s.box(u-0.62,u+0.62,V1-0.02,V1+0.14,h,h+0.18,mat='trim')  # flat stone lintels
    # broader side elevations, no entries: five paired bays per floor
    for seg in (Lf,Rt):
        for t in (0.12,0.31,0.5,0.69,0.88):
            s.win(seg,t,1.5,1.1,3.2); s.win(seg,t,1.5,4.3,6.6)
    for t in (0.2,0.4,0.6,0.8):
        s.win(Bk,t,1.2,1.1,3.2); s.win(Bk,t,1.2,4.3,6.6)
    s.win(Bk,0.5,1.4,0.2,3.0,'door')
    # === STAGE3 ===
    for u in (-2.45,-1.55,1.55,2.45):  # pilastered entry pavilion
        s.box(u-0.22,u+0.22,13.55,13.78,0,7.0,mat='trim')
    s.box(-2.9,2.9,13.5,13.82,7.0,7.45,mat='trim')  # broken-pediment entablature band
    s.roof_gable(-2.9,-0.55,13.3,13.85,7.45,7.95,axis='v',over=0.05,mat='trim',gable='trim')  # broken pediment, left half (centre gap for oculus)
    s.roof_gable(0.55,2.9,13.3,13.85,7.45,7.95,axis='v',over=0.05,mat='trim',gable='trim')  # broken pediment, right half
    # gabled side pavilions (stage-5): flush central gables on both broader side elevations, pilaster strips framing centre bay
    s.roof_gable(U0,U0+4.0,-2.7,2.7,EAVE,9.3,axis='u',over=0.2)
    s.roof_gable(U1-4.0,U1,-2.7,2.7,EAVE,9.3,axis='u',over=0.2)
    for u in (U0-0.1,U1-0.1):
        for v in (-2.7,2.7): s.box(u,u+0.2,v-0.22,v+0.22,0,EAVE,mat='trim')
    s.win(F,0.5,0.8,7.9,8.7,'disc')  # oculus in gable
    s.band(U0,U1,V0,V1,7.05,7.4,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,3.75,3.95,mat='trim',off=0.05)
    s.steps(F,0.5,w=2.6,top=0.4,n=2)
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.8m from two-story form + footprint scale; Overture height 6.32m noted, not blindly used. Roof colour inferred.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
