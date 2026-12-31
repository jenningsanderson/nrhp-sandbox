#!/usr/bin/env python3
"""Caliente Railroad Depot (74001146), Caliente, Nevada.
Evidence: 1923 Union Pacific Mission Revival depot (now City Hall/library), stucco, red tile roofs, long arcade of round arches at ground floor, two shaped-gable (curvilinear parapet) pavilions, 2nd-floor rectangular windows, tile shed roof over arcade between pavilions, CALIENTE sign. Photo 1 (historic): ~17-arch arcade, pavilions at 1/4 and 3/4 points, hills behind. Nomination text sparse (interior oak/tile).
Match: REASSIGNMENT: named cand0 Caliente Railroad Depot 126 m2/16 m and cand1 76 m2 rejected by size - depot in Photo 1 is ~58 m long; cand2 Caliente City Hall 941 m2, 58.5 m long uv, score 18.5, 34.9 m, is the same building in current civic use. u=30deg NE along length, arcade front NW (+v). Flagged assumptive/reassigned, anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 30 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): shaped-gable pavilion parapets raised in stepped tiers with tile caps at 1/4+3/4, full 17-arch arcade on front wall under tile shed roof, 2nd-floor + pavilion window rhythm, CALIENTE sign band."""
import math, sys
from pathlib import Path
REF="74001146"; NAME='Caliente Railroad Depot'; GERS="24592d02-53dc-428a-ba8a-ea82c5de5c1c"
ANG=30; EAVE=7.4; TOTAL=11.2
WALL=[0.94,0.9,0.82,1]; ROOF=[0.58,0.27,0.18,1]; ACCENT=[0.2,0.16,0.13,1]; TEXTURE="stucco"
ANCHOR=(-114.51430177,37.61258213)
FOOTPRINTS=[
 {'gersId': '24592d02-53dc-428a-ba8a-ea82c5de5c1c', 'version': 2, 'outline': [[-114.5146214, 37.6125622], [-114.5145465, 37.6124617], [-114.5144873, 37.6124894], [-114.514458, 37.6124501], [-114.5142884, 37.6125294], [-114.5143143, 37.6125641], [-114.5141613, 37.6126356], [-114.5141391, 37.6126058], [-114.5139504, 37.612694], [-114.514051, 37.612829], [-114.5146214, 37.6125622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000097b4988eefa05cc006e22b7068ce42405c717154eea05cc0bac61d2565ce424045ed235ceda05cc0c6127b0d66ce4240994a3fe1eca05cc049f7cec364ce424094ade419eaa05cc0546b065d67ce42405e978686eaa05cc0121a1c8068ce42409b17cc04e8a05cc0c32ee5d76ace42401206afa7e7a05cc0822beadd69ce424008f13790e4a05cc04b3acac16cce4240785e2a36e6a05cc02b85402e71ce424097b4988eefa05cc006e22b7068ce4240",-114.51430177,37.61258213)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-28,28,-6.5,6.5,0,6.8); s.roof_hip(-28,28,-6.5,6.5,6.8,8.8,inset=7,over=0.5)
    s.box(-28,28,6.5,8.0,0,4.2,mat='wall')  # arcade front wall
    for cu in (-17,13):
     s.walls(cu-6,cu+6,5.0,8.2,0,8.6)
     # shaped-gable (curvilinear) parapet: stepped narrowing tiers
     s.box(cu-6.2,cu+6.2,7.9,8.4,8.6,9.5,mat='wall')
     s.box(cu-4.2,cu+4.2,7.9,8.4,9.5,10.3,mat='wall')
     s.box(cu-2.0,cu+2.0,7.9,8.4,10.3,11.1,mat='wall')
     s.box(cu-6.35,cu+6.35,7.85,8.5,9.42,9.58,mat='roof')
     s.box(cu-2.15,cu+2.15,7.85,8.5,11.02,11.18,mat='roof')
def openings(s):
    for i in range(17):
     u=-26.5+i*3.3; s.win(((28,8.0),(-28,8.0)),(28-u)/56,2.15,0.1,3.85,'arch')
    for i in range(13):
     u=-24+i*4.0; s.win(((28,6.5),(-28,6.5)),(28-u)/56,1.05,4.7,6.35)
    for cu in (-17,13):
     for du in (-3.5,0,3.5): s.win(((cu+6,8.2),(cu-6,8.2)),(6-du)/12,1.1,5.0,7.3)
     s.win(((cu+6,8.2),(cu-6,8.2)),0.5,0.9,9.6,10.5,'arch')
    for i in range(10):
     u=-22+i*4.8; s.win(((-28,-6.5),(28,-6.5)),(u+28)/56,1.05,2.0,3.8)
def refine(s):
    s.roof_shed_v(-28,28,6.5,8.3,4.75,4.2,over=0.2)
    s.band(-28,28,-6.5,6.5,6.5,6.8,mat='trim',off=0.08)
    s.box(-4.5,4.5,8.0,8.22,4.35,4.95,mat='trim')
    for i in range(8): s.box(-3.9+i*1.05,-3.45+i*1.05,8.22,8.36,4.5,4.82,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/pavilion parapet 10.2 m: 2-story Mission depot, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
