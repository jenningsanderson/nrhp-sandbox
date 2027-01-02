#!/usr/bin/env python3
"""Mitchell County Courthouse (79001736), Main St., Bakersville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. 1907-08 two-story cast-stone/stuccoed concrete-block vernacular Classical Revival, replica of Yancey courthouse built same time; hipped roof rectangular structure on banded rusticated base, four-sided turret-like corner bays, five center bays of main facade divided by Corinthian-capital pilasters, pediment with construction date above entrance, two-stage square cupola crowned by domical roof, painted stark white at nomination. Front taken as SE long side (+v in rotated frame, toward Main/Mitchell Ave) - flagged inference.
MATCH: CHOSEN named 'Mitchell County Historic Courthouse' score 56.9, dist 29.4m, area 373.6m2. REJECTED Just Local Market 55.1/9.9m/78.4m2 (tiny, wrong identity) and mica gallery 38.3/1.7m/308m2 (NRHP point falls in downtown row; name/size convergence favors named courthouse). identity_held: margin only 1.8 in raw score, decision rests on name+size, flagged per task. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.7m at -42deg, v depth 18.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001736"; NAME='Mitchell County Courthouse'; GERS="3bffcdfe-4ec5-43e5-854b-25e337b89b6f"
ANG=-42; EAVE=7.8; TOTAL=13.4; W=25.7; D=18.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.24, 0.26, 0.29, 1]; TEXTURE="ashlar"
ANCHOR=(-82.158375875,36.01547602916667)
FOOTPRINTS=[
 {'gersId': '3bffcdfe-4ec5-43e5-854b-25e337b89b6f', 'version': 1, 'outline': [[-82.1583705, 36.0153785], [-82.1582554, 36.0154851], [-82.1582373, 36.0154833], [-82.1582211, 36.0154977], [-82.1582259, 36.0155179], [-82.1582403, 36.0155281], [-82.1582644, 36.0155287], [-82.1583258, 36.015573], [-82.1583269, 36.0155905], [-82.1583424, 36.0156012], [-82.1583647, 36.0156036], [-82.1583819, 36.0155877], [-82.1583777, 36.0155678], [-82.1584952, 36.0154694], [-82.1585134, 36.0154689], [-82.1585246, 36.0154581], [-82.1585209, 36.0154413], [-82.1585086, 36.0154319], [-82.1585179, 36.0154239], [-82.1584277, 36.0153553], [-82.1584203, 36.0153616], [-82.1584064, 36.015351], [-82.1583812, 36.0153541], [-82.1583705, 36.0153661], [-82.1583705, 36.0153785]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000ad8905be228a54c0e04735ecf701424096da41db208a54c0a3096f6afb0142407820578f208a54c02c91555bfb0142406182644b208a54c0e45421d4fb0142405578865f208a54c05580947dfc014240315aec9b208a54c0a2d524d3fc014240bf870101218a54c01f532dd8fc0142403c478902228a54c0aed9ca4bfe014240ef642607228a54c06cd097defe0142407d642948228a54c0a1e35938ff014240d1d5b1a5228a54c095d97b4cff014240d031d6ed228a54c024dc1ac7fe0142409b7a38dc228a54c072ef2b20fe014240ac240dc9248a54c05c8bbbe6fa014240943e6315258a54c074cd89e2fa01424023275d44258a54c0a9faf087fa014240e14ed834258a54c0fd4003fbf9014240a0484101258a54c057e828acf901424029154328258a54c0d4090d69f9014240f491efad238a54c0ffa89729f701424071e1e58e238a54c09fce705ef701424089de9854238a54c0ff7a8505f70142404793e6ea228a54c005ae861ff7014240ad8905be228a54c0c97b3084f7014240ad8905be228a54c0e04735ecf7014240",-82.158375875,36.01547602916667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,9.4,5.2,over=0.35)
    s.box(-3.3,3.3,D2,D2+1.4,0,8.45,mat='wall')  # central pedimented entrance bay
    s.pyramid(0,D2+0.65,3.6,1.1,8.45,9.6,mat='roof')
    s.box(-2.0,2.0,-2.0,2.0,8.8,11.0,mat='wall')  # cupola stage 1
    s.box(-1.45,1.45,-1.45,1.45,11.0,12.25,mat='wall')  # cupola stage 2
    s.pyramid(0,0,1.85,1.85,12.25,TOTAL,mat='roof')  # domical roof simplified
    # --- openings/features ---
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for seg in (N,S):
        for i in range(7):
            t=(i+0.5)/7; s.win(seg,t,1.25,1.15,3.55); s.win(seg,t,1.25,4.55,6.95)
    s.win(N,0.5,1.9,0.3,3.5,'door')
    for seg in (E,Wd):
        for i in range(5):
            t=(i+0.5)/5; s.win(seg,t,1.2,1.15,3.55); s.win(seg,t,1.2,4.55,6.95)
    for u in (-7.35,-3.68,0,3.68,7.35): s.box(u-0.3,u+0.3,D2-0.04,D2+0.3,0.7,7.5,mat='trim')  # five-bay Corinthian pilasters
    # --- materials/refinement ---
    s.band(-W2,W2,-D2,D2,0.0,1.05,mat='trim',off=0.12)  # banded rusticated base
    s.band(-W2,W2,-D2,D2,7.3,7.8,mat='trim',off=0.14)
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.07)
    for u,v in ((-W2+0.7,D2-0.7),(W2-0.7,D2-0.7),(-W2+0.7,-D2+0.7),(W2-0.7,-D2+0.7)):
        s.cyl(u,v,1.25,0,EAVE,mat='wall',seg=8)  # turret-like corner bays
    s.win(((-2.0,2.02),(2.0,2.02)),0.5,1.6,9.35,10.85,'arch')
    s.steps(((-2.6,D2+1.45),(2.6,D2+1.45)),0.5,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, hip ridge 9.4m, two-stage cupola domical top 13.4m inferred from documented two stories + cupola; Overture height 4.28m implausible, not used.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
