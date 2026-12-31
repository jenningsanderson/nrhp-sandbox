#!/usr/bin/env python3
"""Moon, Owen, Farm (83003231), South Woodstock, Windsor County, VT.
Evidence: 1816 main block 2.5-story 5x4-bay Federal brick house, end chimneys, outstanding central entrance, elliptical gable windows, Palladian window over entry (Section 7).
Evidence: 1938 rambling wood ell rear clapboard/shingle, tall shouldered chimneys, small-paned fenestration Colonial Revival; large north gable porch 3x1 bay columns flat roof.
Evidence: Stone terraces/amphitheater grounds not modelled. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 24.7m, 486m2 merged house+ell+porch; 405m2 candidate is barn, rejected. Chosen 00010f4c-7986-450e-a816-352d3800d33e score 15.3 dist 24.7m.
Footprint problem: assumptive match (score 15.3); merged footprint sub-blocks, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003231"; NAME='Moon, Owen, Farm'; GERS="00010f4c-7986-450e-a816-352d3800d33e"
ANG=88.7; EAVE=7.0; TOTAL=10.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.45, 0.47, 0.46]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.53314464, 43.554875190000004)
FOOTPRINTS=[
 {'gersId': '00010f4c-7986-450e-a816-352d3800d33e', 'version': 1, 'outline': [[-72.5331162, 43.5549558], [-72.5331721, 43.5549568], [-72.5331701, 43.5550248], [-72.5332027, 43.5550254], [-72.5332912, 43.5550268], [-72.5333041, 43.5546195], [-72.5333042, 43.5546178], [-72.5332631, 43.5546178], [-72.5332631, 43.5546195], [-72.5332572, 43.5548128], [-72.5331151, 43.5548098], [-72.5331135, 43.5548666], [-72.5331122, 43.5549112], [-72.5331122, 43.5549128], [-72.5330051, 43.5549112], [-72.5329821, 43.5549108], [-72.5329821, 43.5549112], [-72.5329802, 43.5549968], [-72.5330312, 43.5549976], [-72.5331151, 43.5549988], [-72.5331162, 43.5549558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000f0fd68931e2252c0dedca9ca08c74540f028df7d1f2252c0ae580dd308c7454020ad7b751f2252c0063c7a0d0bc74540e4a837fe1f2252c083b982120bc74540a7cf6971212252c0a733411e0bc74540a71485a7212252c0a81c93c5fdc645407274f0a7212252c0c66350b7fdc6454078aa8dfb202252c0c66350b7fdc6454078aa8dfb202252c0a81c93c5fdc64540d196cee2202252c07bb3171b04c745403ee0cb8e1e2252c00a40ed0104c7454097e315881e2252c0445266de05c745405006a2821e2252c09117885407c745405006a2821e2252c0de10f46107c745407a466cc11c2252c09117885407c745409e36f4601c2252c03e192d5107c745409e36f4601c2252c09117885407c74540981afc581c2252c03cb198220ac74540d9efe42e1d2252c0e3ad4e290ac745403ee0cb8e1e2252c0dda85f330ac74540f0fd68931e2252c0dedca9ca08c74540",-72.53314464,43.554875190000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-7.2,16.5,-2.5,12.2,0,7.0)
    s.roof_gable(-7.2,16.5,-2.5,12.2,7.0,10.4,axis='u')
    s.walls(-28.7,-7.1,8.9,12.2,0,4.8,mat='trim')
    s.roof_gable(-28.7,-7.1,8.9,12.2,4.8,7.4,axis='u',gable='trim')
    s.walls(4.2,13.7,-13.0,-2.1,0,4.6,mat='trim')
    s.roof_gable(4.2,13.7,-13.0,-2.1,4.6,7.0,axis='v',gable='trim')
    # openings / identity features
    W(((-7.2,-2.5),(16.5,-2.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((16.5,12.2),(-7.2,12.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-7.2,12.2),(-7.2,-2.5)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((16.5,-2.5),(16.5,12.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-7.2,-2.5),(16.5,-2.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((16.5,12.2),(-7.2,12.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((-7.2,12.2),(-7.2,-2.5)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((16.5,-2.5),(16.5,12.2)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((-28.7,8.9),(-7.1,8.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,2.9)
    W(((-7.1,12.2),(-28.7,12.2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,2.9)
    W(((-28.7,12.2),(-28.7,8.9)),[0.5],1.05,1.0,2.9)
    W(((-7.1,8.9),(-7.1,12.2)),[0.5],1.05,1.0,2.9)
    W(((4.2,-13.0),(13.7,-13.0)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((13.7,-2.1),(4.2,-2.1)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((4.2,-2.1),(4.2,-13.0)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((13.7,-13.0),(13.7,-2.1)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((4.2,-13.0),(13.7,-13.0)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((13.7,-2.1),(4.2,-2.1)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((4.2,-2.1),(4.2,-13.0)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((13.7,-13.0),(13.7,-2.1)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    s.win(((-7.2,-2.5),(16.5,-2.5)),0.5,1.25,0.25,2.85,'door')
    for u in (-6.4,15.7): s.box(u-0.55,u+0.55,4.25,5.35,6.2,11.7,mat='wall'); s.box(u-0.75,u+0.75,4.05,5.55,8.6,9.1,mat='wall'); s.box(u-0.68,u+0.68,4.12,5.48,11.45,11.8,mat='trim')
    s.win(((-7.2,-2.5),(16.5,-2.5)),0.5,1.7,4.2,6.6,'arch')
    s.box(-7.2,16.5,-4.1,-2.5,3.4,3.65,mat='roof')
    for u in (-6,-1,4,9,15): s.column(u,-3.9,0,3.4,r=0.13)
    # materials / refinement
    s.band(-7.2,16.5,-2.5,12.2,6.5,7.0,mat='trim',off=0.1)

    # stage-5 fix: wood ell in trim, Palladian, elliptical gables, shutters
    for v in (-2.5,12.2): s.box(7.62,7.98,v-0.18,v+0.18,0,7.0,mat='trim')
    for du in (-1.5,1.5):
        s.win(((-7.2,-2.52),(16.5,-2.52)),0.5+du/23.7,0.8,4.2,6.3)
        s.box(4.65+du-0.62,4.65+du-0.42,-2.68,-2.44,4.15,6.7,mat='trim')
        s.box(4.65+du+0.42,4.65+du+0.62,-2.68,-2.44,4.15,6.7,mat='trim')
    s.win(((-7.22,12.2),(-7.22,-2.5)),0.5,1.7,7.6,9.3,'disc')
    s.win(((16.52,-2.5),(16.52,12.2)),0.5,1.7,7.6,9.3,'disc')
    for u in (-24.0,-19.0,-14.0,-9.5):
        for du in (-0.42,0.42):
            s.win(((-28.7,8.88),(-7.1,8.88)),(u+du+28.7)/21.6,0.62,1.0,2.9)
        for du in (-1.05,1.05): s.box(u+du-0.16,u+du+0.16,8.72,8.86,1.0,2.9,mat='accent')
    for u in (-18.0,-11.0): s.box(u-0.15,u+0.15,8.7,9.05,0,4.8,mat='wall')
    s.rail(((-7.0,-4.0),(16.3,-4.0)),0.15,1.05,n=30)
    s.band(-7.2,16.5,-2.5,12.2,0,0.6,mat='roof',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m; Overture height 10.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
