#!/usr/bin/env python3
"""Twing, Joshua, Gristmill (78000248), Barre, Washington County, VT.
Evidence: Joshua Twing Gristmill 1844: five-bay brick-veneer Greek Revival mill, asphalt gable roof, projecting wood cornice with gable returns front/rear, rock-faced granite foundation, three stories plus attic, 45x41ft (nomination description).
Evidence: Central projecting stair tower on front with open wagon way at first level, Fairbanks scale, trap door above; granite quoins, second-floor double-leaf doors, marble 1844 plaque, 12/8 window above.
Evidence: Three connected 1940s industrial buildings at right angles are non-contributing and inside merged footprint, not modelled; mill modelled at documented scale.
Match: confident point-in-footprint but merged: b3111253 (2547m2) covers mill + Hill-Martin industrial buildings; mill sub-block inferred at footprint centre, flagged. Chosen b3111253-f8a4-4e8b-8a12-3c00547e92bd score 90.0 dist 0.0m.
Footprint problem: severely merged footprint; partition/anchor approximate, flagged for judge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -37.9 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="78000248"; NAME='Twing, Joshua, Gristmill'; GERS="b3111253-f8a4-4e8b-8a12-3c00547e92bd"
ANG=-37.9; EAVE=10.6; TOTAL=14.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.4, 0.4, 0.42]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.512174725, 44.2048286625)
FOOTPRINTS=[
 {'gersId': 'b3111253-f8a4-4e8b-8a12-3c00547e92bd', 'version': 1, 'outline': [[-72.5115902, 44.2047182], [-72.512483, 44.2052192], [-72.5126333, 44.2050816], [-72.5123812, 44.2049401], [-72.5125248, 44.2048086], [-72.5120995, 44.2045699], [-72.5119506, 44.2047063], [-72.5117352, 44.2045854], [-72.5115902, 44.2047182]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("01030000000100000009000000107dd2e4bd2052c0b0f2ba34341a464062307f85cc2052c072416c9f441a4640cc95e6fbce2052c07481261d401a4640744584daca2052c0ca91297a3b1a4640e498d134cd2052c043780f2b371a46401233fb3cc62052c07d1fb3582f1a4640ba0a73ccc32052c080e4e7d0331a4640920dff44c02052c09a1eb9da2f1a4640107dd2e4bd2052c0b0f2ba34341a4640",-72.512174725,44.2048286625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7,7,-7,7,0,10.6)
    s.roof_gable(-7,7,-7,7,10.6,14.2,axis='v')
    # stage-2 identity/openings
    W(((-7,-7),(7,-7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.0)
    W(((7,7),(-7,7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.0)
    W(((-7,7),(-7,-7)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,4.0)
    W(((7,-7),(7,7)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,4.0)
    W(((-7,-7),(7,-7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.4,8.0)
    W(((7,7),(-7,7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.4,8.0)
    W(((-7,7),(-7,-7)),[0.125, 0.375, 0.625, 0.875],1.05,5.4,8.0)
    W(((7,-7),(7,7)),[0.125, 0.375, 0.625, 0.875],1.05,5.4,8.0)
    W(((-7,-7),(7,-7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.2)
    W(((7,7),(-7,7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,9.0,10.2)
    W(((-7,7),(-7,-7)),[0.125, 0.375, 0.625, 0.875],1.05,9.0,10.2)
    W(((7,-7),(7,7)),[0.125, 0.375, 0.625, 0.875],1.05,9.0,10.2)
    s.win(((-7,-7),(7,-7)),0.5,1.25,0.25,2.85,'door')
    s.walls(-2.3,2.3,-10.3,-7,0,12.4,mat='trim')  # projecting central stair tower, wood-clad contrast
    s.roof_gable(-2.3,2.3,-10.3,-7,12.4,14.5,axis='v',over=0.3)
    s.win(((-2.3,-10.3),(2.3,-10.3)),0.5,3.0,0.15,3.7,'arch')  # open wagon way
    s.win(((-2.3,-10.3),(2.3,-10.3)),0.5,1.9,5.0,8.1,'door')  # double-leaf doors / trap above
    s.win(((-2.3,-10.3),(2.3,-10.3)),0.5,1.35,9.0,11.5)  # 12/8 window above
    s.box(-0.65,0.65,-10.55,-10.3,8.35,9.05,mat='trim'); s.win(((-2.3,-10.3),(2.3,-10.3)),0.5,0.7,8.45,8.95,'disc')  # marble 1844 plaque
    # stage-3 materials/refinement
    s.band(-7,7,-7,7,10.15,10.6,mat='trim',off=0.12); s.band(-7,7,-7,7,0,1.4,mat='trim',off=0.1)
    # undocumented chimney removed (stage-5 fix)

    # stage-5: granite quoins + gable returns
    for (u,v) in ((-7,-7),(7,-7),(-7,7),(7,7)):
        for h in (1.6,4.4,7.2,10.0): s.box(u-0.4,u+0.4,v-0.4,v+0.4,h,h+1.4,mat='trim')
    for u in (-7,7):
        s.box(u-0.18,u+0.18,-7.7,-6.2,10.25,10.65,mat='trim'); s.box(u-0.18,u+0.18,6.2,7.7,10.25,10.65,mat='trim')  # gable returns
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/ridge 14.2m from 3 stories + attic; Overture height 10.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
