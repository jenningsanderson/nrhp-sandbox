#!/usr/bin/env python3
"""Leavitt, Thomas, House (160 S. First West St., Bunkerville).
Evidence: Leavitt, Thomas, House (1896, Bunkerville). NPS Text Section 7 + Photos 1-2 viewed: two-story brick, T plan, intersecting composition-shingle gable roof, random rubble foundation, three brick chimneys one at each gable end, inside T corners infilled two-story shed-roofed, principal (west) facade four bays: outer paired double-hung segmental-arch windows both floors, inner transom doors both floors opening to full-length wooden second-floor porch, outside stairs south, single windows other elevations. Stone granary east (contributing ancillary) not modelled as main house.
MATCH: REASSIGNED: top 93f22dbe (77.2 m2, 10x8 m) too small for two-story T-plan brick house, treated as ancillary/granary-side footprint; chosen 680ee169, 171.0 m2, 13.6x12.5 m, 5.8 m, score 59.8, polygon-overlap 0.85, size/form convergent. Margin over top only 4.0 - flagged, anchor unverified.
Frame u at 90 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001653"; NAME='Leavitt, Thomas, House'; GERS="680ee169-5f21-4428-bf81-4befcc2fa187"
ANG=90; EAVE=6.0; TOTAL=8.6
WALL=[0.66, 0.38, 0.3, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.32, 0.27, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-114.1278634, 36.7708266)
FOOTPRINTS=[
 {'gersId': '680ee169-5f21-4428-bf81-4befcc2fa187', 'version': 2, 'outline': [[-114.1277904, 36.7708859], [-114.1279426, 36.7708805], [-114.1279364, 36.7707673], [-114.1277842, 36.7707727], [-114.1277904, 36.7708859]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000892fc9b72d885cc049b9a063ac624240f9b0283630885cc0e34f5436ac624240f37d271c30885cc0c229bd80a862424083fcc79d2d885cc0279309aea8624240892fc9b72d885cc049b9a063ac624240",-114.1278634,36.7708266)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-6.9,6.9,-6.4,6.4,0,0.5,mat='trim')
    s.walls(-6.7,6.7,-6.2,1.8,0.5,6.0)  # principal block, facade W (v=-6.2)
    s.walls(-2.2,2.2,1.8,6.2,0.5,6.0)  # T stem rear
    s.roof_gable(-6.7,6.7,-6.2,1.8,6.0,8.3,axis='u',over=0.45)
    s.roof_gable(-2.2,2.2,1.8,6.2,6.0,8.0,axis='v',over=0.4)
    s.walls(-6.7,-2.2,1.8,4.6,0.5,5.4,sides='NESW')  # infilled T corner N
    s.walls(2.2,6.7,1.8,4.6,0.5,5.4,sides='NESW')  # infilled T corner S
    s.box(-6.7,6.7,-7.7,-6.2,2.95,3.2,mat='trim')  # full-length porch deck, W
    W((-6.7,-6.2),(6.7,-6.2),[0.09,0.175,0.825,0.91],0.78,1.15,2.85,'arch')  # paired segmental windows
    W((-6.7,-6.2),(6.7,-6.2),[0.09,0.175,0.825,0.91],0.78,3.9,5.6,'arch')
    W((-6.7,-6.2),(6.7,-6.2),[0.38,0.62],1.15,0.5,2.85,'door')
    W((-6.7,-6.2),(6.7,-6.2),[0.38,0.62],1.15,3.2,5.6,'door')  # porch doors
    W((6.7,-6.2),(6.7,4.6),[0.3,0.7],1.0,1.15,2.85); W((6.7,-6.2),(6.7,4.6),[0.3,0.7],1.0,3.9,5.6)
    W((-6.7,4.6),(-6.7,-6.2),[0.3,0.7],1.0,1.15,2.85)
    W((-2.2,6.2),(2.2,6.2),[0.5],1.0,1.15,2.85)
    for u in (-6.4,-3.2,0.0,3.2,6.4): s.column(u,-7.55,0.5,2.95,0.11)
    s.rail(((-6.6,-7.6),(6.6,-7.6)),3.2,4.15,n=18)  # porch balustrade
    s.chimney(-6.5,-2.2,7.0,8.6,0.8,mat='accent'); s.chimney(6.5,-2.2,7.0,8.6,0.8,mat='accent')
    s.chimney(0,5.9,6.8,8.4,0.8,mat='accent')
    s.steps(((6.7,-7.7),(6.7,-6.2)),0.5,w=1.4,top=3.2,n=8)  # outside stairs S approx

    # Stage-5 fix: west four-bay facade -- paired segmental-arch windows,
    # transom doors both floors, full-length upper porch, outside stairs.
    # Reassigned-footprint flag retained (house vs granary assignment unverified).
    for u in (-1.61,1.61):
        s.box(u-0.62,u+0.62,-6.38,-6.14,2.88,3.18,mat='trim')  # transoms, ground
        s.box(u-0.62,u+0.62,-6.38,-6.14,5.62,5.92,mat='trim')  # transoms, porch floor
    for u in (-6.4,-3.2,0.0,3.2,6.4):
        s.column(u,-7.55,3.2,5.95,0.09)  # upper porch posts to eave
    s.box(-6.85,6.85,-7.85,-6.1,5.9,6.08,mat='roof')  # porch roof slab
    s.rail(((6.55,-7.6),(6.55,-6.2)),3.2,4.15,n=5)  # stair rail, S end
    s.band(-6.7,6.7,-6.2,1.8,0.5,0.95,mat='accent',off=0.06)  # rubble foundation
    s.roof_shed_u(-6.7,-2.2,1.8,4.6,5.9,5.4,over=0.25)  # shed roof, infilled T corner N
    s.roof_shed_u(2.2,6.7,1.8,4.6,5.4,5.9,over=0.25)  # shed roof, infilled T corner S
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m (two stories), ridge/chimneys 8.6 m from photos; Overture height 5.24 m consistent with eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
