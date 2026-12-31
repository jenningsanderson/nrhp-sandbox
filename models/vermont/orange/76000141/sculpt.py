#!/usr/bin/env python3
"""Goshen Church (76000141), Bradford, Orange County, VT.
Evidence: 1834 Goshen Church, 1.5-story clapboard rectangular post-and-beam, pier foundation, metal gable roof (Sec.7). West main: twin paneled doors flanked sidelights, triple drop-arch tympanum over each, 15/15 window centered over each door, louvered opening under gable. Triple-tier tower from ridge at front: square clapboard tier, square flushboard louvered tier, balustrade with tall pyramidal finials on corner posts. Three 20/20 windows south/east/north with drop-arch drip moldings. Photos 1-2 viewed.
Match: named 'Goshen Church', score 58.7, 6.3m.
Footprint problem: outline offset/merged northward (221m2); church modelled in southern portion of outline, offset inferred.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -90.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='76000141'; NAME='Goshen Church'; GERS='7f65e422-c4d6-47ba-901f-aab8c8f8a361'
ANG=-90.0; EAVE=5.4; TOTAL=14.8
WALL=[0.94, 0.93, 0.9]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.3, 0.3, 0.3]; TEXTURE='clapboard'
ANCHOR=(-72.1477754875, 44.0478351375)
FOOTPRINTS=[
 {'gersId': '7f65e422-c4d6-47ba-901f-aab8c8f8a361', 'version': 1, 'outline': [[-72.1478601, 44.047796], [-72.147859, 44.047796], [-72.1477541, 44.047798], [-72.147688, 44.0477993], [-72.1476551, 44.0478], [-72.1476601, 44.047921], [-72.1478651, 44.047917], [-72.1478624, 44.0478538], [-72.1478601, 44.047796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000008878358a760952c09770e82d1e064640d55a9885760952c09770e82d1e06464065d69ccd740952c03868af3e1e064640bf805eb8730952c0c72297491e0646409b65602e730952c0d95f764f1e064640241b5943730952c054e57b4622064640112e2e9f760952c012f6ed2422064640b713db93760952c0a2fec412200646408878358a760952c09770e82d1e064640',-72.1477754875,44.0478351375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.5,3.5,-7,9,0,5.4)
    s.roof_gable(-9.5,3.5,-7,9,5.4,9.0,axis="v")
    s.walls(-4.7,-1.3,-7.4,-4.2,7.6,10.4,mat="trim")
    s.walls(-4.35,-1.65,-7.05,-4.55,10.4,12.9,mat="trim")
    for u in (-5.6,-0.4):
        s.win(((-9.5,-7),(3.5,-7)),(u+9.5)/13,1.15,0.15,2.6,"door")
        s.win(((-9.5,-7),(3.5,-7)),(u+9.5)/13,1.15,3.2,5.0)
        s.steps(((-9.5,-7),(3.5,-7)),(u+9.5)/13,w=1.6,top=0.45,n=3)
    s.win(((-9.5,-7),(3.5,-7)),0.5,1.15,6.0,7.8)
    for x in (-9.5,3.5):
        for v in (-3.5,1,5.5): s.win(((x,-7),(x,9)),(v+7)/16,1.2,1.1,3.9)
    for u in (-7,-3,1): s.win(((-9.5,9),(3.5,9)),(u+9.5)/13,1.2,1.1,3.9)
    for seg in (((-4.35,-7.05),(-1.65,-7.05)),((-4.35,-4.55),(-1.65,-4.55)),((-4.35,-7.05),(-4.35,-4.55)),((-1.65,-7.05),(-1.65,-4.55))):
        s.win(seg,0.5,0.95,11.0,12.5,"arch")

    s.band(-9.5,3.5,-7,9,0,0.4,mat="accent",off=0.05)
    s.band(-9.5,3.5,-7,9,5.05,5.4,mat="trim",off=0.1)
    for u in (-5.6,-0.4):  # triple drop-arch tympanum over each doorway
        s.win(((-9.5,-7),(3.5,-7)),(u+9.5)/13,1.05,2.62,3.22,"disc",mat="trim")
        for du in (-0.82,0.82): s.win(((-9.5,-7),(3.5,-7)),(u+du+9.5)/13,0.62,2.62,3.02,"disc",mat="trim")
    s.band(-4.7,-1.3,-7.4,-4.2,10.05,10.4,mat="trim",off=0.13)
    s.band(-4.35,-1.65,-7.05,-4.55,12.55,12.9,mat="trim",off=0.13)
    s.rail(((-4.35,-7.05),(-1.65,-7.05)),12.9,13.75,n=7); s.rail(((-4.35,-4.55),(-4.35,-7.05)),12.9,13.75,n=7)
    s.rail(((-1.65,-7.05),(-1.65,-4.55)),12.9,13.75,n=7); s.rail(((-1.65,-4.55),(-4.35,-4.55)),12.9,13.75,n=7)
    for u in (-4.35,-1.65):
        for v in (-7.05,-4.55): s.cone(u,v,0.24,13.7,14.9,mat="trim",seg=4)

    # --- stage-5 fix: sidelights, drop-arch drip moldings, 15/15 + louver ---
    for u in (-5.6,-0.4):
        for du in (-0.88,0.88): s.win(((-9.5,-7),(3.5,-7)),(u+du+9.5)/13,0.4,0.3,2.55)  # sidelights
        for du in (-1.22,1.22): s.box(u+du-0.13,u+du+0.13,-7.24,-7.02,0.05,3.3,mat="trim")  # rectangular surround
        s.box(u-1.35,u+1.35,-7.28,-7.02,3.22,3.44,mat="trim")  # doorway cornice
        for h0,h1 in ((0.4,1.15),(1.4,2.35)): s.box(u-0.42,u+0.42,-7.2,-7.08,h0,h1,mat="trim")  # door panels
        for i in range(1,5): s.box(u-0.58,u+0.58,-7.18,-7.08,3.2+i*1.8/5,3.25+i*1.8/5,mat="trim")  # 15/15 muntins
        s.box(u-0.03,u+0.03,-7.18,-7.08,3.2,5.0,mat="trim")
        s.win(((-9.5,-7),(3.5,-7)),(u+9.5)/13,1.45,5.02,5.5,"disc",mat="trim")  # drop-arch drip molding
    s.win(((-9.5,-7),(3.5,-7)),0.5,1.15,6.0,7.8,mat="accent")  # louvered gable opening (dark)
    for i in range(6): s.box(-3.52,-2.48,-7.2,-7.06,6.2+i*0.26,6.28+i*0.26,mat="trim")  # louver slats
    s.win(((-9.5,-7),(3.5,-7)),0.5,1.5,7.82,8.32,"disc",mat="trim")
    for x in (-9.5,3.5):  # side 20/20 muntins + drop-arch drip moldings
        o=0.12 if x>0 else -0.12
        for v in (-3.5,1,5.5):
            for i in range(1,6): s.box(x+o-0.05,x+o+0.05,v-0.6,v+0.6,1.1+i*2.8/6,1.16+i*2.8/6,mat="trim")
            s.box(x+o-0.05,x+o+0.05,v-0.03,v+0.03,1.1,3.9,mat="trim")
            s.win(((x,-7),(x,9)),(v+7)/16,1.5,3.92,4.42,"disc",mat="trim")
    for u in (-7,-3,1):  # rear 20/20
        for i in range(1,6): s.box(u-0.6,u+0.6,9.08,9.18,1.1+i*2.8/6,1.16+i*2.8/6,mat="trim")
        s.win(((-9.5,9),(3.5,9)),(u+9.5)/13,1.5,3.92,4.42,"disc",mat="trim")
    for h in (11.25,11.65,12.05): s.box(-3.48,-2.52,-7.22,-7.06,h,h+0.09,mat="trim")  # tower louver slats, front
    for u in (-4.55,-1.45): s.box(u-0.12,u+0.12,-7.55,-7.38,7.7,10.35,mat="trim")  # tower tier paneling
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m, metal gable ridge 9.0m, triple-tier tower/balustrade/finials to 14.8m from photos; Overture height 9.6m near ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
