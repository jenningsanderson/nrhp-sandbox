#!/usr/bin/env python3
"""Lockwood-Boynton House (82001712), North Springfield, Windsor County, VT.
Evidence: Federal two-story five-by-five-bay hip-roof square-plan house c.1813 enlargement of c.1800 brick tavern (Section 7).
Evidence: Brick street facades arcaded first stories symmetrical central entrances, keystoned arches on piers, stone stringcourse; west/north clapboard enlargement.
Evidence: 1950s one-story north wing + east ell garage, slate gable, semicircular fanlights, hip cupola. Photos viewed.
Match: confident (named, point-in-footprint, score 115). Chosen 439a0683-b5ae-4d37-a867-10154f5e3c32 score 115.0 dist 0.0m.
Footprint problem: footprint merges house+wing+ell; sub-blocks modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -80.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="82001712"; NAME='Lockwood-Boynton House'; GERS="439a0683-b5ae-4d37-a867-10154f5e3c32"
ANG=-80.0; EAVE=6.8; TOTAL=10.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="brick"
ANCHOR=(-72.52603115833334, 43.333191575)
FOOTPRINTS=[
 {'gersId': '439a0683-b5ae-4d37-a867-10154f5e3c32', 'version': 1, 'outline': [[-72.5260191, 43.333285], [-72.5259321, 43.3332961], [-72.5259463, 43.3333551], [-72.5261317, 43.3333315], [-72.5261023, 43.3332093], [-72.526144, 43.333204], [-72.5261344, 43.3331639], [-72.5260931, 43.3331692], [-72.5260514, 43.3329963], [-72.5259034, 43.3330152], [-72.5259335, 43.3331398], [-72.5259826, 43.3331335], [-72.5260191, 43.333285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000091e4034caa2152c0a99f3715a9aa4540aa5a1cdfa82152c032b15472a9aa4540f17cab1aa92152c0373a4261abaa4540e3384b24ac2152c0029d499baaaa45406d36fba8ab2152c08d1c339aa6aa4540253fe257ac2152c0bd72bd6da6aa45403d539e2fac2152c09a5a5b1da5aa4540aec96482ab2152c06a04d149a5aa4540f6c07dd3aa2152c031186d9f9faa4540bcf6bb66a82152c01389f83da0aa4540bb97fbe4a82152c07cff3053a4aa4540f750ecb2a92152c0dcd9571ea4aa454091e4034caa2152c0a99f3715a9aa4540",-72.52603115833334,43.333191575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-16.6,7.0,-5.3,9.9,0,6.8)
    s.roof_hip(-16.6,7.0,-5.3,9.9,6.8,10.4,4.9)
    s.walls(-10.0,21.0,-8.8,-5.3,0,3.6)
    s.roof_gable(-10.0,21.0,-8.8,-5.3,3.6,6.0,axis='u')
    # openings / identity features
    W(((-16.6,-5.3),(7.0,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((7.0,9.9),(-16.6,9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((-16.6,9.9),(-16.6,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((7.0,-5.3),(7.0,9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((-16.6,-5.3),(7.0,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((7.0,9.9),(-16.6,9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((-16.6,9.9),(-16.6,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((7.0,-5.3),(7.0,9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((-10.0,-8.8),(21.0,-8.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,0.9,2.8)
    W(((21.0,-5.3),(-10.0,-5.3)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,0.9,2.8)
    W(((-10.0,-5.3),(-10.0,-8.8)),[0.25, 0.75],1.05,0.9,2.8)
    W(((21.0,-8.8),(21.0,-5.3)),[0.25, 0.75],1.05,0.9,2.8)
    s.win(((-16.6,-5.3),(7.0,-5.3)),0.5,1.25,0.25,2.85,'door')
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(((-16.6,-5.3),(7.0,-5.3)),t,1.8,0.5,3.6,'arch')
    for u in (-12,2): s.chimney(u,2,9.8,11.4,w=0.8,mat='accent')
    s.cyl(16,-7,0.9,6.4,7.6,mat='wall',seg=8); s.cone(16,-7,1.2,7.6,8.8,mat='roof',seg=8)
    # materials / refinement
    s.band(-16.6,7.0,-5.3,9.9,3.6,4.0,mat='trim',off=0.1)

    # stage-5 fix: square house partition, clapboard enlargement, arcades
    s.roof_hip(-16.6,-1.4,-5.3,9.9,6.8,10.4,4.9)
    for v in (-5.3,9.9): s.box(-1.58,-1.22,v-0.2,v+0.2,0,6.8,mat='trim')
    s.box(-1.4,7.0,-5.42,10.02,0,6.8,mat='trim')
    for h0,h1 in ((0.8,3.4),(4.2,6.4)):
        for t in (0.2,0.5,0.8):
            s.win(((-1.4,-5.45),(7.0,-5.45)),t,1.05,h0,h1)
            s.win(((7.0,10.05),(-1.4,10.05)),t,1.05,h0,h1)
        s.win(((7.03,-5.3),(7.03,9.9)),0.5,1.05,h0,h1)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(((-16.62,-5.3),(-16.62,9.9)),t,1.8,0.5,3.6,'arch')
    for u in (-15.2,-12.1,-9.0,-5.9,-2.8):
        s.box(u-0.34,u+0.34,-5.72,-5.28,0,3.85,mat='wall')
        s.box(u-0.18,u+0.18,-5.78,-5.5,3.62,4.05,mat='trim')
    for v in (-3.4,-0.2,3.0,6.2,9.0):
        s.box(-17.02,-16.58,v-0.34,v+0.34,0,3.85,mat='wall')
    s.win(((-16.64,-5.3),(-16.64,9.9)),0.5,1.35,0.2,3.3,'door')
    s.band(-16.6,-1.4,-5.3,9.9,3.85,4.25,mat='trim',off=0.14)
    for u in (3.0,12.0): s.box(u-0.16,u+0.16,-9.0,-8.6,0,3.6,mat='trim')
    s.win(((-10.0,-8.82),(21.0,-8.82)),0.5,1.6,2.35,3.35,'arch')
    s.win(((21.02,-8.8),(21.02,-5.3)),0.5,1.3,2.3,3.3,'arch')
    s.band(-10.0,21.0,-8.8,-5.3,0,0.5,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/hip 10.4m; Overture height 8.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
