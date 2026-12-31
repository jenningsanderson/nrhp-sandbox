#!/usr/bin/env python3
"""Dinker-Irvin Cottage (Sussex County, Delaware).
Evidence: NPS Text Sec.7 + embedded historic photos/figures viewed (separate Photos PDF is a not-digitized placeholder). Built 1904, moved 1911, moved again 13 Jun 2017 from 310 to 318 Garfield Pkwy Extended (geographic amendment). 35x43 ft white cut-shingle 1.5-story cottage, rock-faced concrete-block foundation, north 3-bay projected cross-gable enclosed by 1-story wrap-around screened porch, hipped porch roof, 8 tapered columns, 2'4" knee wall, 4 concrete steps, 1/1 sash with green paneled shutters, double window in cross gable, paired sash in E/W gables, SW shed addition, south 2-bay shed dormer, asphalt roof.
MATCH REASSIGNED: matcher top d7bbf3ef (score 34.5, 5.5m from stale NRHP point at old 310 site, 206m2) REJECTED - cottage left that site in 2017. Chosen 89ced6e3 at 318: nomination coords 38.537867,-75.061023 fall inside footprint, centroid ~4.6m away, 176m2, 12.1x14.5m ML rectangle (oversize vs 35x43ft=140m2, porch/deck merged). Anchor unverified.
Frame u at -7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import sys
from pathlib import Path
REF="100001259"; NAME="Dinker-Irvin Cottage"; GERS="89ced6e3-ae56-46d4-8a80-b6bd6f77828d"
ANG=-7; EAVE=4.4; TOTAL=7.2
WALL=[0.94, 0.93, 0.88, 1]; ROOF=[0.36, 0.37, 0.38, 1]; ACCENT=[0.12, 0.32, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.06098585000001, 38.5378385)
FOOTPRINTS=[
 {'gersId': '89ced6e3-ae56-46d4-8a80-b6bd6f77828d', 'version': 4, 'outline': [[-75.0609266, 38.5377668], [-75.0609065, 38.5378971], [-75.0610451, 38.5379102], [-75.0610652, 38.5377799], [-75.0609266, 38.5377668]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000379dae38e6c352c0f26fe18ad5444340496760e4e5c352c07f8eeacfd94443403005b529e8c352c0a897ce3dda4443401e3b037ee8c352c01b79c5f8d5444340379dae38e6c352c0f26fe18ad5444340",-75.06098585000001,38.5378385)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    # Stage 5: plan rescaled to documented 35x43 ft (10.67x13.11 m), centred
    # on the anchor, instead of filling the oversize ML rectangle.
    s.box(-5.25,5.25,-6.5,6.5,0,0.45,mat='trim')  # sand rock-faced block foundation
    s.walls(-4.7,4.7,-6.55,3.45,0.45,4.4)
    s.roof_gable(-4.7,4.7,-6.55,3.45,4.4,7.2,axis='u',over=0.35)
    s.walls(-2.05,2.05,3.45,5.55,0.45,4.4)
    s.roof_gable(-2.05,2.05,3.45,5.55,4.4,6.4,axis='v',over=0.3)
    s.box(-5.33,5.33,3.45,6.55,0.35,0.5,mat='trim')
    s.box(-5.33,-4.7,-1.8,6.55,0.35,0.5,mat='trim'); s.box(4.7,5.33,-1.8,6.55,0.35,0.5,mat='trim')
    s.roof_hip(-5.33,5.33,3.3,6.55,2.95,3.55,1.5,over=0.25)
    # Wrap-around porch roofs over the side porches (were roofless knee walls)
    s.roof_shed_u(-5.33,-4.7,-1.8,3.45,2.85,3.35,over=0.18)
    s.roof_shed_u(4.7,5.33,-1.8,3.45,3.35,2.85,over=0.18)
    s.walls(-5.33,-4.7,-6.55,-3.9,0.45,2.6)
    s.roof_shed_u(-5.33,-4.7,-6.55,-3.9,2.3,2.9,over=0.15)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k='rect':[s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-2.05,5.55),(2.05,5.55),[0.5],1.05,0.5,2.6,'door')
    W((-2.05,5.55),(2.05,5.55),[0.18,0.82],0.8,1.1,2.5)
    W((-2.05,5.55),(2.05,5.55),[0.5],1.5,4.7,5.7)
    W((-4.7,3.45),(-2.05,3.45),[0.5],0.85,1.1,2.5); W((2.05,3.45),(4.7,3.45),[0.5],0.85,1.1,2.5)
    # East: regular 1st-floor sash, recessed porch entrance, paired gable sash
    W((4.7,-6.55),(4.7,3.45),[0.195,0.395,0.595],0.85,1.1,2.5)
    W((4.7,-6.55),(4.7,3.45),[0.835],0.95,0.5,2.6,'door')
    W((4.7,-6.55),(4.7,3.45),[0.455,0.545],0.7,4.7,5.65)
    # West: paired NW-corner sash, single SW sash, porch entrance, paired gable sash, shed sash
    W((-4.7,3.45),(-4.7,-6.55),[0.045,0.12,0.68],0.85,1.1,2.5)
    W((-4.7,3.45),(-4.7,-6.55),[0.235],0.95,0.5,2.6,'door')
    W((-4.7,3.45),(-4.7,-6.55),[0.455,0.545],0.7,4.7,5.65)
    W((-5.33,-6.55),(-5.33,-3.9),[0.5],0.75,1.1,2.3)
    W((-4.7,-6.55),(4.7,-6.55),[0.2,0.5,0.8],0.85,1.1,2.5)
    W((-4.7,-6.55),(4.7,-6.55),[0.5],0.7,5.2,6.1)
    # Green paneled shutters on every documented sash group
    for u in (-3.38,-1.31,1.31,3.38):
        s.box(u-0.72,u-0.44,3.45,3.53,1.1,2.5,mat='accent'); s.box(u+0.44,u+0.72,3.45,3.53,1.1,2.5,mat='accent')
    for u in (-1.05,1.05):
        s.box(u-0.28,u,5.55,5.63,4.7,5.7,mat='accent'); s.box(u,u+0.28,5.55,5.63,4.7,5.7,mat='accent')
    for v in (-4.6,-2.6,-0.6):
        s.box(4.7,4.78,v-0.72,v-0.44,1.1,2.5,mat='accent'); s.box(4.7,4.78,v+0.44,v+0.72,1.1,2.5,mat='accent')
    for v in (3.0,2.25,-3.35):
        s.box(-4.78,-4.7,v-0.72,v-0.44,1.1,2.5,mat='accent'); s.box(-4.78,-4.7,v+0.44,v+0.72,1.1,2.5,mat='accent')
    # 2'4" knee walls, screening above, tapered columns wrapping the sides
    s.box(-5.33,5.33,6.37,6.55,0.5,1.21,mat='wall')
    s.box(-5.33,-5.15,-1.8,6.55,0.5,1.21,mat='wall'); s.box(5.15,5.33,-1.8,6.55,0.5,1.21,mat='wall')
    for a,b in ((-5.05,-3.6),(-3.6,-2.15),(-2.15,-0.7),(0.7,2.15),(2.15,3.6),(3.6,5.05)):
        s.box(a+0.14,b-0.14,6.4,6.46,1.21,2.9,mat='roof')  # dark screening
    for a,b in ((-1.5,0.2),(0.2,1.9),(1.9,3.4),(3.4,5.0),(5.0,6.35)):
        s.box(-5.3,-5.24,a+0.14,b-0.14,1.21,2.82,mat='roof')
        s.box(5.24,5.3,a+0.14,b-0.14,1.21,2.82,mat='roof')
    for u in (-5.05,-3.6,-2.15,-0.7,0.7,2.15,3.6,5.05):
        s.column(u,6.4,1.21,2.95,r=0.13)
        s.box(u-0.17,u+0.17,6.23,6.57,1.21,1.38,mat='trim'); s.box(u-0.17,u+0.17,6.23,6.57,2.78,2.95,mat='trim')
    for v in (-1.5,0.2,1.9,3.4,5.0):
        for u in (-5.18,5.18):
            s.column(u,v,1.21,2.88,r=0.13)
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,1.21,1.38,mat='trim')
    s.steps(((-5.33,6.55),(5.33,6.55)),0.5,w=1.8,top=0.5,n=4)
    s.walls(-1.95,0.15,-6.55,-5.15,4.6,5.9,sides='EWS')
    s.roof_shed_v(-1.95,0.15,-6.55,-5.15,5.9,6.5,over=0.15)
    W((-1.95,-6.55),(0.15,-6.55),[0.28,0.72],0.75,4.85,5.7)
def finish(s):
    s.band(-4.7,4.7,-6.55,3.45,4.15,4.4,mat='trim',off=0.07)
    # Inferred chimney removed in stage 5: not described in Sec.7 / not
    # verified in photos, so no invented silhouette detail.
    for h in (1.4,2.3,3.2): s.band(-4.7,4.7,-6.55,3.45,h,h+0.07,mat='trim',off=0.03)

def build():
    s=_sculptor(); massing(s); openings(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.2m from 1.5-story form + historic photo proportion; Overture height 5.63m noted, below ridge.',photo_credit='NRHP nomination Text PDF (photos embedded; separate Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
