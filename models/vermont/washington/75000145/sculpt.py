#!/usr/bin/env python3
"""Central Vermont Railway Depot (75000145), Northfield, Washington County, VT.
Evidence: Central Vermont Railway Depot: square plan 50x49ft, two stories, common-bond brick on cut stone foundation, medium-pitch gable roof overhanging c.4ft with ornamental rafter tails (nomination description).
Evidence: East front 5 bays, centre entrance with transom/sidelights under gabled canopy on wood outriggers, three-part window above, stick-style gable infill with spool-work sunburst; side elevations 4 bays.
Evidence: West trackside projecting bay window, canopy on six outriggers, loading doors near corners; cut stone sills/lintels, 12/4 ground and 6/1 upper sash.
Match: reassigned by documented size: 88a22d7a (301m2, 18x16.7m) at 22.4m matches 50x49ft depot; 49m2 nearest candidate rejected as too small, named police dept rejected. Chosen 88a22d7a-1bb4-405a-9d90-a8b3f4e36e02 score 17.6 dist 22.4m.
Footprint problem: weak score; size/plan convergence, flagged assumptive
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -19.2 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="75000145"; NAME='Central Vermont Railway Depot'; GERS="88a22d7a-1bb4-405a-9d90-a8b3f4e36e02"
ANG=-19.2; EAVE=7.2; TOTAL=10.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.4, 0.38]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.6576424, 44.14877858333333)
FOOTPRINTS=[
 {'gersId': '88a22d7a-1bb4-405a-9d90-a8b3f4e36e02', 'version': 2, 'outline': [[-72.6576254, 44.148721], [-72.6575633, 44.1487053], [-72.6574936, 44.1488479], [-72.6577052, 44.1489011], [-72.6577748, 44.1487585], [-72.6576921, 44.1487377], [-72.6576254, 44.148721]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("010300000001000000070000003681d888162a52c03d9d2b4a0913464031236184152a52c0f61e78c60813464013550960142a52c0054aaf720d1346402f1a8dd7172a52c0526bf5300f134640828879fb182a52c04240be840a1346409b159ba0172a52c0549742d6091346403681d888162a52c03d9d2b4a09134640",-72.6576424,44.14877858333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-9.3,8.7,-5.6,11.1,0,7.2)
    s.roof_gable(-9.3,8.7,-5.6,11.1,7.2,10.6,axis='v',over=1.2)  # documented c.4ft overhang
    # stage-2 identity/openings
    W(((-9.3,-5.6),(8.7,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.4)
    W(((8.7,11.1),(-9.3,11.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.4)
    W(((-9.3,11.1),(-9.3,-5.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((8.7,-5.6),(8.7,11.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((-9.3,-5.6),(8.7,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.8)
    W(((8.7,11.1),(-9.3,11.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.8)
    W(((-9.3,11.1),(-9.3,-5.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.8)
    W(((8.7,-5.6),(8.7,11.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.8)
    s.win(((8.7,-5.6),(8.7,11.1)),0.5,1.25,0.25,2.85,'door')
    s.box(8.7,10.5,0.9,4.7,3.35,3.75,mat='roof'); s.roof_gable(8.6,10.6,1.4,4.2,3.75,4.7,axis='u',over=0.15)  # gabled entrance canopy
    for v in (1.2,2.8,4.4): s.column(10.3,v,0,3.35,r=0.13)
    s.brackets(((10.4,0.9),(10.4,4.7)),3.35,n=5)  # wood outriggers
    s.box(-11.2,-9.3,0.6,5.0,0,3.6,mat='wall'); s.box(-11.6,-9.1,0.2,5.4,3.6,4.05,mat='roof')  # trackside bay + canopy
    for t in (0.22,0.5,0.78): s.win(((-11.2,5.0),(-11.2,0.6)),t,1.15,0.9,3.2)
    s.win(((-11.2,0.6),(-9.3,0.6)),0.5,1.1,0.9,3.2); s.win(((-9.3,5.0),(-11.2,5.0)),0.5,1.1,0.9,3.2)
    for v in (0.5,1.7,2.8,3.9,5.1): s.column(-11.4,v,0,3.6,r=0.11)  # canopy outrigger posts
    # stage-3 materials/refinement
    s.band(-9.3,8.7,-5.6,11.1,6.8,7.2,mat='trim',off=0.14); s.chimney(-2,9.5,9.6,11.6,w=0.85,mat='wall'); s.chimney(6,9.8,8.8,10.8,w=0.8,mat='wall')

    # stage-5: rafter tails, stick-style spool-work gable infill, loading doors
    s.brackets(((-9.3,-5.6),(-9.3,11.1)),7.05,n=14); s.brackets(((8.7,-5.6),(8.7,11.1)),7.05,n=14)
    for v in (-5.6,11.1):
        s.win(((-9.3,v),(8.7,v)),0.5,1.7,8.0,9.7,'disc')  # spool-work sunburst
        for u in (-3.2,-1.6,0,1.6,3.2): s.box(u-0.09,u+0.09,v-0.12,v+0.12,7.25,9.9,mat='trim')  # stick infill
    for t in (0.12,0.88): s.win(((-9.3,11.1),(-9.3,-5.6)),t,1.7,0.2,3.3,'door')  # loading doors
    s.win(((8.7,-5.6),(8.7,11.1)),0.5,2.6,4.6,6.9)  # three-part window above entrance
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.6m from 2 stories; Overture height 6.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
