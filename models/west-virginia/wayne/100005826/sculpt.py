#!/usr/bin/env python3
"""First Congregational Church of Ceredo (600 C St., Ceredo).
Evidence: 1886 one-story wood-frame Queen Anne church (Samuel Floyd Hoard), 1926 eastern annex; white horizontal siding above black round-shingle skirt to sill level, stone foundation, irregular hipped roof (black composite shingles) with cross-gable wall dormers/cruciform form, prominent square bell tower on SW corner with shingle skirt, tall shingled flared spire and metallic foliate finial, sawed spandrels/decorative arches, original bell. South facade: entrances west (under tower) and east, stone steps, double wood doors, 4 stained-glass windows centre + 5 east; west 4 stained + 2 small above; north 4 stained + 3+3 square plain; east 5 stained + 2 plain above + 1 square. NPS Text/Photos PDFs are 1965-byte not-digitized placeholders; full nomination read from WV SHPO PDF (mapwv.gov) incl. site/floor plans and south/southwest photos (white walls, dark spire/roof, black skirt).
MATCH: Top candidate score 62.8, dist 2.2 m, name-sim 1.00 'First Congregational Church of Ceredo', 356.5 m2, margin ~43 over next; exact name + 600 C St. corner siting + E-W plan with SW tower notch converge. Accepted, high confidence.
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100005826"; NAME='First Congregational Church of Ceredo'; GERS="119ff51f-4374-447f-8fb2-1cbfca2a1521"
ANG=-10; EAVE=5.2; TOTAL=16.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.16, 0.2, 0.18, 1]; ACCENT=[0.2, 0.38, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-82.55943306956522, 38.39675336521739)
FOOTPRINTS=[
 {'gersId': '119ff51f-4374-447f-8fb2-1cbfca2a1521', 'version': 2, 'outline': [[-82.5593343, 38.3968201], [-82.5593357, 38.3968139], [-82.5594418, 38.396829], [-82.5594464, 38.396809], [-82.5594871, 38.3968148], [-82.5594916, 38.3967955], [-82.5595614, 38.3968055], [-82.5595786, 38.396731], [-82.5595495, 38.3967268], [-82.5595546, 38.3967049], [-82.5595204, 38.3967001], [-82.5595186, 38.3967075], [-82.5595076, 38.3967059], [-82.5595079, 38.3967045], [-82.5594336, 38.3966939], [-82.5594348, 38.3966887], [-82.5593974, 38.3966834], [-82.5593977, 38.3966821], [-82.5592887, 38.3966666], [-82.5592572, 38.3968027], [-82.5592914, 38.3968076], [-82.55929, 38.3968138], [-82.5593343, 38.3968201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000fd811722cca354c09ef24300cb3243400fbff627cca354c0928c41ccca324340fcc0fae4cda354c05c8dec4acb3243405bf745f8cda354c015e126a3ca3243402b42fba2cea354c0ce48ced3ca324340c018dbb5cea354c099d9e731ca324340a8469edacfa354c0bcafca85ca324340a7a2c222d0a354c09a27d714c832434090bfb4a8cfa354c02fb99bf1c7324340e3d418becfa354c0dcd4e539c732434078dca62ecfa354c0f3e8a111c73243403d201a27cfa354c0f949b54fc732434043f7f6f8cea354c0ac504942c7324340a21639facea354c088d68a36c7324340261296c2cda354c0e8829fddc6324340a38f9ec7cda354c0ac9800b2c6324340ea9dc02acda354c0dcee8a85c63243404abd022ccda354c04d34a37ac63243406ee1d462cba354c030359df8c53243405d03b6decaa354c075bb4d6eca324340c8fb276ecba354c0f2666897ca324340b6be4868cba354c0fdcc6acbca324340fd811722cca354c09ef24300cb324340",-82.55943306956522,38.39675336521739)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # massing: 1886 western sanctuary + 1926 eastern annex (u east, v north)
    s.walls(-12.0,1.1,-7.1,3.7,0,5.2)
    s.walls(1.1,14.2,-7.2,8.1,0,5.0)
    s.roof_hip(-12.0,1.1,-7.1,3.7,5.2,8.2,inset=4.5,over=0.45)  # irregular hip, cruciform read
    s.roof_hip(1.1,14.2,-7.2,8.1,5.0,8.4,inset=5.5,over=0.45)
    s.dormer(-5.5,-7.1,'S',4.6,w=3.2,h=1.9,depth=2.2)  # south cross-gable wall dormer
    s.dormer(-5.5,3.7,'N',4.6,w=3.2,h=1.9,depth=2.2)
    s.dormer(7.5,-7.2,'S',4.5,w=3.0,h=1.8,depth=2.0)
    s.walls(-12.3,-9.2,-7.5,-4.3,0,10.4)  # square SW bell tower
    s.pyramid(-10.75,-5.9,1.78,1.78,10.4,15.7)  # tall flared shingled spire
    s.cone(-10.75,-5.9,0.22,15.6,16.0,mat='trim')  # foliate finial approx.
    # openings/features
    W(((-9.2,-7.1),(1.1,-7.1)),[0.22,0.42,0.62,0.82],1.0,1.5,4.3)  # south centre 4 stained glass
    W(((1.1,-7.2),(14.2,-7.2)),[0.18,0.36,0.54,0.72,0.90],1.0,1.5,4.2)  # south annex 5 stained glass
    W(((-12.0,-7.1),(-12.0,3.7)),[0.3,0.48,0.66,0.84],1.0,1.5,4.3)  # west 4 stained glass
    W(((-12.0,-7.1),(-12.0,3.7)),[0.42,0.72],0.8,4.55,5.35)
    W(((-12.0,3.7),(1.1,3.7)),[0.15,0.32,0.49,0.66],1.0,1.5,4.3)  # north-west 4 stained
    W(((1.1,8.1),(14.2,8.1)),[0.16,0.32,0.48,0.68,0.84,0.95],0.95,1.7,3.4)  # north square plain + annex
    W(((14.2,-7.2),(14.2,8.1)),[0.16,0.30,0.44,0.58,0.72],1.0,1.5,4.2)  # east 5 stained
    W(((14.2,-7.2),(14.2,8.1)),[0.36,0.62],0.8,4.45,5.2); W(((14.2,-7.2),(14.2,8.1)),[0.88],0.85,1.8,2.7)
    W(((-12.3,-7.5),(-9.2,-7.5)),[0.5],1.7,0.35,2.9,'door')  # west entrance under tower
    W(((10.5,-7.2),(14.2,-7.2)),[0.55],1.7,0.35,2.9,'door')  # east entrance (overlaps bay rhythm, door at SE)
    for seg in [((-12.3,-7.5),(-9.2,-7.5)),((-12.3,-4.3),(-12.3,-7.5))]:
        W(seg,[0.5],1.15,7.6,9.9,'arch')  # belfry arched openings
    W(((-12.3,-7.5),(-9.2,-7.5)),[0.5],0.95,3.6,5.8)  # tower south stained glass above entrance
    W(((-12.3,-4.3),(-12.3,-7.5)),[0.25,0.55,0.85],0.8,2.2,4.6)  # tower west 3 stained glass
    # materials/refinement
    s.band(-12.0,1.1,-7.1,3.7,0,1.35,mat='roof',off=0.09)  # black shingle skirt to sill
    s.band(1.1,14.2,-7.2,8.1,0,1.35,mat='roof',off=0.09)
    s.band(-12.3,-9.2,-7.5,-4.3,0,1.35,mat='roof',off=0.09)
    s.band(-12.3,-9.2,-7.5,-4.3,9.9,10.4,mat='trim',off=0.12)  # tower cornice/spandrel band
    s.band(-12.0,14.2,-7.2,3.7,4.95,5.2,mat='trim',off=0.07)
    s.roof_shed_v(-12.1,-9.4,-8.3,-7.4,3.35,3.05,over=0.1)  # shed roof over west entrance
    s.roof_gable(11.2,13.4,-8.2,-7.1,3.3,4.1,axis='v',over=0.12)  # extended gable over east entrance
    s.steps(((-12.3,-7.5),(-9.2,-7.5)),0.5,w=2.0,top=0.35,n=3)
    s.steps(((10.5,-7.2),(14.2,-7.2)),0.55,w=2.0,top=0.35,n=3)
    s.brackets(((-12.2,-7.6),(-9.3,-7.6)),9.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2 m / total 16.0 m (tower spire+finial) from one tall story and photo tower proportion (~3x eave); Overture height 5.50 m consistent with eave, not tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
