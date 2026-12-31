#!/usr/bin/env python3
"""Fairlee Town Hall (14000044), Fairlee, Orange County, VT.
Evidence: 1913-14 two-story Colonial Revival town hall, wood frame/weatherboard white, rectangular 40x80ft, symmetrical hipped slate roof, front (east) entrance porch classical: coupled Tuscan columns, entablature, hipped metal porch roof, paired doors; single large plate-glass window either side first floor, three bays paired double-hung second story, corner pilaster boards, water table, frieze/architrave, hipped dormer centered front, three brick chimneys, 1954 one-story south library addition with hipped metal roof (Sec.7). Photos PDF not digitized - text-only, not photo-reviewed.
Match: named 'Fairlee Town Hall', point-in-footprint, score 115; Fairlee Community Church candidate 657a26bc rejected by name (adjacent south).
Footprint problem: outline 375m2 vs documented 40x80ft=297m2 plus south addition; modelled documented block + addition inside footprint; photos not digitized.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 32.6 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='14000044'; NAME='Fairlee Town Hall'; GERS='9091e401-4d73-49c7-b461-558e22078e66'
ANG=32.6; EAVE=7.6; TOTAL=11.4
WALL=[0.94, 0.93, 0.9]; ROOF=[0.34, 0.36, 0.4]; ACCENT=[0.4, 0.4, 0.42]; TEXTURE='clapboard'
ANCHOR=(-72.14231050000001, 43.908369750000006)
FOOTPRINTS=[
 {'gersId': '9091e401-4d73-49c7-b461-558e22078e66', 'version': 2, 'outline': [[-72.14232, 43.908503], [-72.142473, 43.908433], [-72.142301, 43.908237], [-72.142148, 43.908306], [-72.14232, 43.908503]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000456458c51b0952c0b1a888d349f4454008e412471e0952c0b8cd548847f445400a4ca7751b0952c032022a1c41f4454047ccecf3180952c05b61fa5e43f44540456458c51b0952c0b1a888d349f44540',-72.14231050000001,43.908369750000006)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-12.2,12.2,0,7.6)
    s.roof_hip(-6.1,6.1,-12.2,12.2,7.6,11.4,inset=5.5)
    s.walls(-10.2,-6.1,-5,7,0,3.6)
    s.roof_hip(-10.2,-6.1,-5,7,3.6,5.4,inset=2.0)
    s.box(-2.6,2.6,-14.3,-12.2,0,0.55,mat="trim")
    s.win(((-6.1,-12.2),(6.1,-12.2)),0.5,1.9,0.55,3.1,"door")
    for u in (-4.2,4.2): s.win(((-6.1,-12.2),(6.1,-12.2)),(u+6.1)/12.2,2.3,0.95,3.45)  # large plate glass
    for u in (-4.2,0,4.2):
        for du in (-0.48,0.48): s.win(((-6.1,-12.2),(6.1,-12.2)),(u+du+6.1)/12.2,0.78,4.5,6.9)  # paired double-hung
    for x in (-6.1,6.1):
        for v in (-8.5,-4,0.5,5,9.5):
            s.win(((x,-12.2),(x,12.2)),(v+12.2)/24.4,1.25,1.1,3.3); s.win(((x,-12.2),(x,12.2)),(v+12.2)/24.4,1.25,4.5,6.9)
    for u in (-3.8,0,3.8):
        s.win(((-6.1,12.2),(6.1,12.2)),(u+6.1)/12.2,1.2,1.1,3.3); s.win(((-6.1,12.2),(6.1,12.2)),(u+6.1)/12.2,1.2,4.5,6.9)
    for u in (-8.6,-7.4): s.win(((-10.2,-5),(-6.1,-5)),(u+10.2)/4.1,1.0,0.9,2.7)
    for v in (-2,1,4): s.win(((-10.2,-5),(-10.2,7)),(v+5)/12,1.15,0.9,2.7)
    s.steps(((-6.1,-12.2),(6.1,-12.2)),0.5,w=3.2,top=0.55,n=4)

    s.band(-6.1,6.1,-12.2,12.2,0,0.8,mat="accent",off=0.06)
    s.band(-6.1,6.1,-12.2,12.2,7.05,7.6,mat="trim",off=0.13)
    for u in (-2.25,-1.75,1.75,2.25):  # coupled Tuscan columns with base/capital
        s.column(u,-14.05,0.7,3.7,r=0.17); s.box(u-0.24,u+0.24,-14.29,-13.81,0.5,0.72,mat="trim"); s.box(u-0.24,u+0.24,-14.29,-13.81,3.66,3.88,mat="trim")
    for u in (-2.0,2.0): s.column(u,-12.45,0.7,3.7,r=0.16)  # engaged columns at wall
    s.box(-2.7,2.7,-14.3,-12.2,3.88,4.22,mat="trim")  # entablature (not oversize slab)
    s.roof_hip(-2.7,2.7,-14.3,-12.2,4.22,5.25,inset=1.05)  # hipped metal porch roof
    s.walls(-1.55,1.55,-11.15,-9.35,8.0,9.75,mat="trim")  # centered hipped dormer, ~10ft wide
    s.roof_hip(-1.55,1.55,-11.15,-9.35,9.75,10.65,inset=0.85)
    for du in (-0.82,-0.28,0.28,0.82): s.win(((-1.55,-11.15),(1.55,-11.15)),(du+1.55)/3.1,0.42,8.35,9.55)  # two pairs tall casements
    s.chimney(-5.4,-8,8.6,11.0,w=0.8,mat="accent"); s.chimney(5.4,-8,8.6,11.0,w=0.8,mat="accent"); s.chimney(0,12.55,0,9.6,w=0.75,mat="accent")

    # --- stage-5 fix: porch/doors, front rhythm, corner pilasters, library wing ---
    s.box(-0.06,0.06,-12.36,-12.22,0.55,3.1,mat="trim")  # paired-door centre stile
    for du in (-0.48,0.48):
        s.box(du-0.34,du+0.34,-12.36,-12.24,1.95,2.85,mat="accent"); s.box(du-0.34,du+0.34,-12.36,-12.24,0.8,1.6,mat="trim")
    s.box(-1.25,1.25,-12.42,-12.2,3.12,3.42,mat="trim")  # door entablature
    for u in (-4.2,4.2): s.box(u-1.32,u+1.32,-12.4,-12.22,3.45,3.66,mat="trim"); s.box(u-1.32,u+1.32,-12.4,-12.22,0.78,0.96,mat="trim")
    for u in (-5.85,5.85): s.box(u-0.3,u+0.3,-12.42,-12.2,0,7.6,mat="trim")  # corner pilaster boards, front
    for u in (-5.85,5.85): s.box(u-0.3,u+0.3,12.2,12.42,0,7.6,mat="trim")
    s.band(-6.1,6.1,-12.2,12.2,0.8,1.02,mat="trim",off=0.1)  # water table cap
    s.band(-10.2,-6.1,-5,7,3.28,3.62,mat="trim",off=0.12)  # 1954 south library addition cornice
    s.band(-10.2,-6.1,-5,7,0,0.55,mat="accent",off=0.06)
    for v in (-2,1,4): s.box(-10.42,-10.2,v-0.72,v+0.72,2.7,2.9,mat="trim")
    s.win(((-10.2,7),(-6.1,7)),0.5,1.0,0.9,2.7); s.win(((-6.1,-12.2),(6.1,-12.2)),0.5,1.5,0.18,0.72)  # wing rear window; basement sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, hip ridge 11.4m (9/12 slate hip, 2ft overhang); Overture height 13.6m above ridge, not used. Photos PDF not digitized; text-only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
