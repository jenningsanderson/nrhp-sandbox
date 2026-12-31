#!/usr/bin/env python3
"""Hawley's Ferry House (78000224), Ferrisburg, Addison County, VT.
Evidence: Hawley's Ferry House c.1790: 2.5-story Panton stone/red sandstone, five bays, gabled roof on Kingsland Bay (Sec.7).
Evidence: c.1900 three-story central entry tower: stone pillar supports lower tiers, wood-shingled third story, corner projections, wooden crenellations, paired 2/2 round-arch windows, Villa Elmire plaque.
Evidence: One-story wooden veranda with shed roof around south side; paired interior end stone chimneys in gable ends; fanlight entries.
Match: assumptive (nearest footprint 35.4m, 17x8.5m stone house plan converges; score 4.6 weak reassessed). Chosen 6264ec8f-f264-4746-93d0-5ccd0e5e4dda score 4.6 dist 35.4m.
Footprint problem: weak match flagged; tower/veranda not in footprint rectangle, modelled as additions
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -45.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="78000224"; NAME="Hawley's Ferry House"; GERS="6264ec8f-f264-4746-93d0-5ccd0e5e4dda"
ANG=-45.8; EAVE=6.8; TOTAL=12.6
WALL=[0.6, 0.5, 0.42]; ROOF=[0.46, 0.37, 0.28]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-73.297073175, 44.2410564)
FOOTPRINTS=[
 {'gersId': '6264ec8f-f264-4746-93d0-5ccd0e5e4dda', 'version': 1, 'outline': [[-73.2970374, 44.2409749], [-73.2969614, 44.2410279], [-73.2971084, 44.2411379], [-73.2971855, 44.2410849], [-73.2970374, 44.2409749]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000016ac27a9025352c01454f943d81e4640294b636a015352c037f69100da1e46407b57f3d2035352c0be29519bdd1e46401bd65416055352c09b87b8dedb1e464016ac27a9025352c01454f943d81e4640",-73.297073175,44.2410564)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.5,8.5,-4.2,4.3,0,6.8)
    s.roof_gable(-8.5,8.5,-4.2,4.3,6.8,9.8,axis='u')
    # stage-2 identity/openings
    W(((-8.5,-4.2),(8.5,-4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((8.5,4.3),(-8.5,4.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((-8.5,4.3),(-8.5,-4.2)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((8.5,-4.2),(8.5,4.3)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((-8.5,-4.2),(8.5,-4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((8.5,4.3),(-8.5,4.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((-8.5,4.3),(-8.5,-4.2)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    W(((8.5,-4.2),(8.5,4.3)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    s.win(((-8.5,-4.2),(8.5,-4.2)),0.5,1.35,0.2,2.9,'door')
    # stage-5: tower on stone pillar supports, wood-shingled 3rd story (not solid block)
    for u in (-1.55,1.55):
        for v in (-5.95,-4.45): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,6.6,mat='wall')
    s.box(-1.25,1.25,-5.9,-4.5,0,6.6,mat='wall'); s.box(-1.8,1.8,-6.2,-4.2,6.6,9.6,mat='accent')
    s.box(-2.0,2.0,-6.4,-4.0,9.6,10.1,mat='trim')
    for t in (0.3,0.7): s.win(((-1.8,-6.2),(1.8,-6.2)),t,0.9,7.2,9.2,'arch')
    for u in (-1.8,1.8):
        for v in (-6.2,-4.2): s.box(u-0.25,u+0.25,v-0.25,v+0.25,10.1,11.0,mat='trim')
    s.box(-8.5,8.5,-5.8,-4.2,2.9,3.2,mat='roof')
    for u in (-7.5,-4.5,4.5,7.5): s.column(u,-5.6,0,2.9,r=0.12)
    # stage-3 materials/refinement
    for u in (-8.0,8.0): s.chimney(u,0,8.8,10.8,w=0.9,mat='accent')
    s.band(-8.5,8.5,-4.2,4.3,0,0.6,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: veranda wraps SE/SW + half NW, shutters, fanlight/sidelights, plaque
    for u0,u1,v0,v1 in [(-10.1,-8.5,-5.8,1.0),(8.5,10.1,-5.8,1.0),(-10.1,-8.5,1.0,4.3)]:
        s.box(u0,u1,v0,v1,2.9,3.2,mat='roof')
    for u,v in [(-9.9,-5.4),(-9.9,-2.0),(-9.9,1.0),(9.9,-5.4),(9.9,-2.0),(9.9,1.0),(-9.9,4.0)]:
        s.column(u,v,0,2.9,r=0.12)
    for t in (0.1,0.3,0.7,0.9):
        for dt in (-0.035,0.035): POLY(((-8.5,-4.2),(8.5,-4.2)),t+dt,0.55,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'accent')
    s.win(((-8.5,-4.2),(8.5,-4.2)),0.5,1.5,2.9,3.7,'arch')
    for t in (0.455,0.545): s.win(((-8.5,-4.2),(8.5,-4.2)),t,0.35,0.3,2.9)
    s.box(-0.75,0.75,-6.32,-6.18,5.2,6.0,mat='trim')  # Villa Elmire plaque (plain panel, no lettering)
    for t in (0.3,0.7): s.win(((-1.8,-6.2),(1.8,-6.2)),t,0.9,4.6,6.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m/tower 12.6m; Overture height 7.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
