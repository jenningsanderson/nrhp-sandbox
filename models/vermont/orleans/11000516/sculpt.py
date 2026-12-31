#!/usr/bin/env python3
"""White, Ai J., Duplex (11000516), Newport, Orleans County, VT.
Evidence: 2.5-story wood-frame pedimented gable-front cruciform-plan Queen Anne duplex c.1897, 3x4-bay main block, 1.5-story gable rear wing, granite foundation, asphalt roof, broad overhang, molded cornice.
Evidence: Two-story bay windows on front corners: polygonal west, canted rectangular east with picture window; decorative shingle bands between floors, wide frieze/corner boards.
Evidence: Side entry porches: single-story west, two-story east with turned balusters; cross-gables east/west; chimneys north ridge and south rear. Text-PDF photos show front bays, east porch, rear wing.
Match: Chosen 72777151 score42.9 name Ai J. White Duplex dist14.7m, L/cruciform footprint; rejected point-in e575339f (score90) as adjacent tenement described in nomination (east/west apartment buildings).
Footprint problem: reassigned: NRHP point falls in unnamed neighbour e575339f; chosen named footprint 72777151 matches nomination address 343 Main St and cruciform plan
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 21 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="11000516"; NAME='White, Ai J., Duplex'; GERS="72777151-e41a-4d3f-a341-111d9cf4a905"
ANG=21; EAVE=7.0; TOTAL=10.4
WALL=[0.58, 0.62, 0.58]; ROOF=[0.34, 0.32, 0.31]; ACCENT=[0.15, 0.18, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.21266731666667, 44.93438923333334)
FOOTPRINTS=[
 {'gersId': '72777151-e41a-4d3f-a341-111d9cf4a905', 'version': 2, 'outline': [[-72.212551, 44.9343444], [-72.2126351, 44.9345013], [-72.2127748, 44.9344638], [-72.2127135, 44.9343495], [-72.2126762, 44.9343595], [-72.2126533, 44.9343169], [-72.212551, 44.9343444]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000db6e826f9a0d52c0b299e89898774640d41e40d09b0d52c0e5c814bd9d7746406eda311a9e0d52c0e02582829c774640bc7a15199d0d52c059c4b0c398774640cee8a27c9c0d52c07c9a931799774640bc38961c9c0d52c0d0cc38b297774640db6e826f9a0d52c0b299e89898774640",-72.21266731666667,44.93438923333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-5,6.8,-2.8,10.7,0,7.0); s.roof_gable(-5,6.8,-2.8,10.7,7.0,10.4,axis="v")
    s.walls(-1.8,6.8,-7.9,-2.8,0,4.8); s.roof_gable(-1.8,6.8,-7.9,-2.8,4.8,7.4,axis="v")
    # deep cross-gable arms (1.9 m), full height, one bay wide/deep
    s.walls(-6.9,-5,2.5,6.5,0,7.0); s.roof_gable(-6.9,-5,2.5,6.5,7.0,8.9,axis="u")
    s.walls(6.8,8.7,2.5,6.5,0,7.0); s.roof_gable(6.8,8.7,2.5,6.5,7.0,8.9,axis="u")
    # identity / openings
    # west polygonal bay: three narrow sash per floor on angled faces
    s.prism([(-5,10.7),(-4.85,11.35),(-4.15,11.78),(-2.35,11.78),(-1.75,11.35),(-1.6,10.7)],
            0,6.4,mat="wall")
    s.roof_hip(-5.05,-1.55,10.6,11.85,6.4,7.35,inset=0.95,over=0.1)
    s.band(-4.9,-1.7,10.75,11.72,3.35,3.85,mat="accent",off=0.05)  # shingle band
    for h0 in (1.0,4.1):
        W(((-4.15,11.78),(-2.35,11.78)),(0.5,),0.95,h0,h0+2.2)
        W(((-4.85,11.35),(-4.15,11.78)),(0.5,),0.6,h0,h0+2.2)
        W(((-2.35,11.78),(-1.75,11.35)),(0.5,),0.6,h0,h0+2.2)
    # east canted bay: side sash, paired front sash, ground picture window
    s.prism([(3.4,10.7),(3.8,11.72),(6.35,11.72),(6.8,10.7)],0,6.4,mat="wall")
    s.roof_hip(3.3,6.9,10.6,11.82,6.4,7.35,inset=0.95,over=0.1)
    s.band(3.45,6.75,10.75,11.68,3.35,3.85,mat="accent",off=0.05)
    W(((3.8,11.72),(6.35,11.72)),(0.5,),2.0,1.0,3.2)  # picture window
    W(((3.8,11.72),(6.35,11.72)),(0.3,0.7),0.85,4.1,6.3)  # paired sash
    for h0 in (1.0,4.1):
        W(((3.4,10.7),(3.8,11.72)),(0.55,),0.62,h0,h0+2.2)
        W(((6.35,11.72),(6.8,10.7)),(0.45,),0.62,h0,h0+2.2)
    # centre front: single ground sash, none above (per text), pediment pair
    W(((-5,10.7),(6.8,10.7)),(0.5,),1.05,1.1,3.2)
    W(((-5,10.7),(6.8,10.7)),(0.42,0.58),0.85,7.55,9.05)
    s.box(6.8,8.6,6.5,10.7,0,0.45,mat="trim"); s.box(6.8,8.6,6.5,10.7,3.45,3.75,mat="trim")
    s.box(6.8,8.7,6.4,10.8,6.7,7.0,mat="roof")
    for v in (6.8,10.4): s.column(8.4,v,0.45,6.7,r=0.12)
    s.rail(((8.6,6.5),(8.6,10.7)),3.75,4.75,n=7)
    s.box(-6.7,-5,6.5,10.2,0,0.45,mat="trim"); s.roof_hip(-6.7,-5,6.5,10.2,3.5,4.4,inset=0.9)
    for v in (6.8,9.9): s.column(-6.5,v,0.45,3.5,r=0.11)
    for h0 in (1.1,4.2):
        W(((-5,-2.8),(-5,10.7)),(0.1,0.3,0.72,0.9),1.0,h0,h0+2.0)  # west 4 bays
        W(((6.8,-2.8),(6.8,10.7)),(0.1,0.9),1.0,h0,h0+2.0)  # east flanking bays
        W(((-6.9,2.5),(-6.9,6.5)),(0.5,),1.0,h0,h0+2.0)  # cross-gable faces
        W(((8.7,2.5),(8.7,6.5)),(0.5,),1.0,h0,h0+2.0)
        W(((-1.8,-7.9),(-1.8,-2.8)),(0.3,0.7),1.0,h0,h0+1.9)  # rear wing sides
        W(((6.8,-7.9),(6.8,-2.8)),(0.3,0.7),1.0,h0,h0+1.9)
    W(((-6.9,2.5),(-6.9,6.5)),(0.5,),0.8,7.5,8.45)  # cross-gable peak sash
    W(((8.7,2.5),(8.7,6.5)),(0.5,),0.8,7.5,8.45)
    s.win(((-5,-2.8),(-5,10.7)),0.52,1.1,0.35,2.65,"door")  # west entry
    W(((-1.8,-7.9),(6.8,-7.9)),(0.24,0.5,0.76),1.0,1.1,2.9)
    W(((-1.8,-7.9),(6.8,-7.9)),(0.36,0.64),0.9,3.6,5.2)
    # materials / refinement
    s.chimney(0.9,8.5,9.0,11.1,w=0.75,mat="accent"); s.chimney(2.5,-5.5,6.2,8.1,w=0.75,mat="accent")
    s.band(-5,6.8,-2.8,10.7,6.6,7.0,mat="trim",off=0.11)
    s.box(-2.6,4.4,10.65,10.95,6.55,7.05,mat="trim")  # pediment base/frieze
    # pediment triangle proud of the gable, with raking trim band below
    s.B.g.triangle("accent",P(s.T(-2.45,10.73),7.05),P(s.T(4.25,10.73),7.05),P(s.T(0.9,10.73),10.15))
    s.box(-5,6.8,10.62,10.86,6.15,6.55,mat="accent")  # front shingle/frieze band
    s.steps(((6.8,6.5),(6.8,10.7)),0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m from 2.5-story Queen Anne duplex photos; Overture height 4.91m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
