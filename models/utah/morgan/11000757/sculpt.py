#!/usr/bin/env python3
"""Morgan Union Pacific Depot (98 N. Commercial St., Morgan).
Evidence: Morgan Union Pacific Depot (1926), Spanish Colonial Revival, single-story narrow rectangular stucco building, side-gabled red bar-tile roof, projecting bays on track (NE) and street (SW) sides, bracketed shed roof over track-side entrance and duplicate over street waiting-room window, UP shield over street bay, herringbone red-brick panels under windows, soldier-brick course, SE double doors to raised loading dock, attic door in gable, 'Morgan' letters on gable ends (lettering not modelled), NW double-hung windows. Text Section 7 read; Photos PDF not digitized, photos in Text PDF.
MATCH: REASSIGNED with identity held: nearest 22a0f4f7 (43.9 m, 13.2x8.3 m) rejected - too short/square for the narrow depot and on the commercial frontage; chosen e6ad3b80 (73.7 m from NRHP point, 236 m2, 23.3x10.2 m long axis NW-SE parallel to tracks/Commercial St) is the only long narrow rail-aligned footprint in the NE cluster, convergent with waiting-room/office/baggage linear plan (platform likely in trace). NRHP point appears offset SW to the street. Anchor unverified.
Frame u at 156.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000757"; NAME='Morgan Union Pacific Depot'; GERS="e6ad3b80-1c44-4821-8b4f-1aa3ea867e69"
ANG=156.2; EAVE=3.8; TOTAL=5.9
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stucco"
ANCHOR=(-111.671196525, 41.046213800000004)
FOOTPRINTS=[
 {'gersId': 'e6ad3b80-1c44-4821-8b4f-1aa3ea867e69', 'version': 5, 'outline': [[-111.6710948, 41.0461291], [-111.6710447, 41.046213], [-111.6712988, 41.046298], [-111.6713478, 41.0462151], [-111.6710948, 41.0461291]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000001a19a37f3ea5bc06cf2ef8ee7854440dd297865f2ea5bc035d3bd4eea85444005f63d8ff6ea5bc063efc517ed854440764fc35cf7ea5bc06a8a5b60ea85444001a19a37f3ea5bc06cf2ef8ee7854440",-111.671196525,41.046213800000004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-11.9,11.9,-5.3,5.3,0,0.7,mat='trim')  # raised basement/dock level
    s.walls(-11.6,11.6,-5.0,5.0,0.7,3.8)
    s.walls(-2.2,2.2,5.0,6.0,0.7,3.8)  # street bay (+v SW)
    s.walls(-2.2,2.2,-6.4,-5.0,0.7,3.8)  # track bay (-v NE) projects more, per text
    s.roof_gable(-11.6,11.6,-5.0,5.0,3.8,5.9,axis='u',over=0.3)  # clean medium-pitched red bar-tile planes, shallow eaves
    # openings/features

    W(((-2.2,-6.4),(2.2,-6.4)),[0.5],1.5,0.7,3.1,'door')  # track-side entrance
    W(((-11.6,-5.0),(11.6,-5.0)),[0.14,0.3,0.7,0.86],1.2,1.5,3.3)
    W(((-2.2,6.0),(2.2,6.0)),[0.5],1.8,1.5,3.15)  # street waiting-room window
    W(((-11.6,5.0),(11.6,5.0)),[0.14,0.3,0.7,0.86],1.2,1.5,3.3)
    W(((11.6,-5.0),(11.6,5.0)),[0.35,0.65],1.6,0.7,3.1,'door'); W(((11.6,-5.0),(11.6,5.0)),[0.5],0.9,4.2,5.2)
    W(((-11.6,5.0),(-11.6,-5.0)),[0.3,0.7],1.0,1.5,3.3)  # NW double-hung pair
    W(((-11.6,5.0),(-11.6,-5.0)),[0.5],0.85,4.2,5.1)  # NW attic gable door
    # materials/refinement

    s.roof_shed_v(-2.6,2.6,-6.9,-4.9,3.3,4.05,over=0.12)  # bracketed shed over track entrance, below main eave
    s.roof_shed_v(-2.6,2.6,4.9,6.55,4.05,3.3,over=0.12)  # duplicate over street waiting-room window
    s.brackets(((-2.6,-6.75),(2.6,-6.75)),3.32,n=5); s.brackets(((-2.6,6.4),(2.6,6.4)),3.32,n=5)
    for u in (-8.3,-4.6,4.6,8.3):  # herringbone red-brick panels under windows (roof-red mat)
        s.box(u-0.9,u+0.9,5.02,5.16,0.85,1.45,mat='roof')
        s.box(u-0.9,u+0.9,-5.16,-5.02,0.85,1.45,mat='roof')
    s.box(-1.5,1.5,6.02,6.16,0.85,1.45,mat='roof')  # panel under street bay window
    s.win(((-2.2,6.0),(2.2,6.0)),0.5,0.62,3.28,3.9,'disc')  # UP shield over street bay window
    s.band(-11.6,11.6,-5.0,5.0,0.72,1.0,mat='roof',off=0.06)  # soldier-brick course
    s.box(11.6,14.2,-3.4,3.4,0,0.75,mat='trim')  # SE loading dock
    s.steps(((-2.2,-6.4),(2.2,-6.4)),0.5,w=1.8,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8 m / total 5.9 m from nomination description + photo proportion; Overture height 3.8338534832000732 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
