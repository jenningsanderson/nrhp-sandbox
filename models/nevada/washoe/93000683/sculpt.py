#!/usr/bin/env python3
"""Southside School (190 E. Liberty, Reno).
Evidence: 1936 tall two-story red brick Art Deco school annex, angled corner lot central entrance toward corner, main gabled roof ridge N-S bisected by five-sloped hipped roof, two-story one-bay north wing, one-story seven-sided south wing, concrete basement, brick quoins, recessed spandrels crest 'S', large glass 3/3 + 9-lite awning windows (Section 7; photo corner front).
MATCH: ACCEPT top: score 90, point-in, 562 m2.
Frame u at -42 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="93000683"; NAME="Southside School"; GERS="0ec9d1c7-bd47-412a-9f97-33488ad8b166"
ANG=-42; EAVE=7.6; TOTAL=10.4
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.808825665, 39.52227256)
FOOTPRINTS=[
 {'gersId': '0ec9d1c7-bd47-412a-9f97-33488ad8b166', 'version': 3, 'outline': [[-119.8088743, 39.5221966], [-119.8087836, 39.5221654], [-119.8087321, 39.5221655], [-119.8087032, 39.5221799], [-119.8087005, 39.5222048], [-119.8087053, 39.5222193], [-119.8086865, 39.5222587], [-119.8087193, 39.522271], [-119.8087059, 39.5222958], [-119.8088024, 39.522333], [-119.8087917, 39.5223558], [-119.8087917, 39.5223765], [-119.8088475, 39.5223993], [-119.8088716, 39.5223973], [-119.8088909, 39.5223641], [-119.808995, 39.5224035], [-119.8090674, 39.5222711], [-119.808966, 39.5222379], [-119.8089794, 39.5221903], [-119.808899, 39.5221654], [-119.8088743, 39.5221966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000cb44b698c4f35dc08c8a9356d7c24340a2e2491cc3f35dc0270dda50d6c243406d2e4844c2f35dc0bcccb051d6c24340ea0a11cbc1f35dc074907ccad6c2434091f0bdbfc1f35dc038e85c9bd7c2434085e6dfd3c1f35dc0866bff14d8c24340de8d0585c1f35dc09746825fd9c243403849980ec2f35dc01a53b0c6d9c24340442564d6c1f35dc049ebb996dac24340493b246bc3f35dc0904fc8cedbc24340ae31433ec3f35dc01ef00a8edcc24340ae31433ec3f35dc077d9af3bddc24340e3fc4d28c4f35dc0057af2faddc24340722a638dc4f35dc065822beaddc243400c6256dec4f35dc05f0dabd3dcc2434029e8f692c6f35dc071e82d1edec24340a0d0a1c2c7f35dc0ae1287c7d9c24340dc645419c6f35dc0a99d06b1d8c24340d0888851c6f35dc0eb64ba21d7c2434018b14f00c5f35dc0270dda50d6c24340cb44b698c4f35dc08c8a9356d7c24340",-119.808825665,39.52227256)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-14.32,8.49,-11.56,6.46,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-14.15,8.32,-11.38,6.28,0.45,7.6)  # main block rooted in footprint
    s.roof_gable(-14.15,8.32,-11.38,6.28,7.6,10.4,axis='v',over=0.4)
    W((-14.15,-11.38),(8.32,-11.38),[0.12, 0.5, 0.88],1.09,0.90,3.38,'rect')  # front floor 1
    W((8.32,6.28),(-14.15,6.28),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.38,'rect')  # rear floor 1 (documented rhythm)
    W((8.32,-11.38),(8.32,6.28),[0.12, 0.373, 0.627, 0.88],1.01,0.90,3.38,'rect')  # side E floor 1
    W((-14.15,6.28),(-14.15,-11.38),[0.12, 0.373, 0.627, 0.88],1.01,0.90,3.38,'rect')  # side W floor 1
    W((-14.15,-11.38),(8.32,-11.38),[0.12, 0.5, 0.88],1.09,5.03,6.96,'rect')  # front floor 2
    W((8.32,6.28),(-14.15,6.28),[0.12, 0.373, 0.627, 0.88],0.95,5.03,6.96,'rect')  # rear floor 2 (documented rhythm)
    W((8.32,-11.38),(8.32,6.28),[0.12, 0.373, 0.627, 0.88],1.01,5.03,6.96,'rect')  # side E floor 2
    W((-14.15,6.28),(-14.15,-11.38),[0.12, 0.373, 0.627, 0.88],1.01,5.03,6.96,'rect')  # side W floor 2
    W((-14.15,-11.38),(8.32,-11.38),[0.5],1.22,0.45,3.10,'door')  # main entrance front centre
    s.box(-4.48,-1.35,-12.03,-11.38,0.45,9.60,mat='wall')  # Art Deco entrance frontispiece
    W((-4.48,-12.03),(-1.35,-12.03),[0.5],1.16,0.45,3.2,'door')
    W((-4.48,-12.03),(-1.35,-12.03),[0.5],0.95,7.00,9.00,'rect')  # frontispiece upper window
    s.steps(((-14.15,-11.38),(8.32,-11.38)),0.5,w=2.04,top=0.45,n=4)
    s.band(-14.15,8.32,-11.38,6.28,7.18,7.52,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-14.15,8.32,-11.38,6.28,3.86,4.04,mat='trim',off=0.055)  # stringcourse floor 2
    s.box(-14.34,-13.96,-11.58,-11.18,0.45,7.60,mat='trim')  # corner quoin/pilaster
    s.box(8.13,8.51,-11.58,-11.18,0.45,7.60,mat='trim')  # corner quoin/pilaster
    s.box(-14.34,-13.96,6.08,6.48,0.45,7.60,mat='trim')  # corner quoin/pilaster
    s.box(8.13,8.51,6.08,6.48,0.45,7.60,mat='trim')  # corner quoin/pilaster
    s.band(-14.15,8.32,-11.38,6.28,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((-14.15,-11.38),(8.32,-11.38)),7.55,n=15)  # eave brackets/dentils front
    # stage-5: two-story north wing, seven-sided south wing, crest medallion
    s.walls(-14.15,-9.50,6.28,11.50,0.45,7.60)  # north wing
    s.roof_gable(-14.15,-9.50,6.28,11.50,7.60,9.40,axis='v',over=0.35)
    s.cyl(6.50,-9.50,3.10,0.45,4.20,mat='wall',seg=7)  # seven-sided south wing
    s.cone(6.50,-9.50,3.45,4.20,5.60,seg=7)
    W((-4.48,-12.10),(-1.35,-12.10),[0.5],0.95,5.60,6.60,'disc')  # crest 'S' medallion (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 m, total 10.4 m from Section 7 story count/dimensions + photo proportion; Overture height 9.837252616882324 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
