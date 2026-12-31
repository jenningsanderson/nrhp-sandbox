#!/usr/bin/env python3
"""Starksboro Village Meeting House (85002768), Starksboro Village, Addison County, VT.
Evidence: Starksboro Village Meeting House: rectangular 3x3-bay 1-story clapboard on high fieldstone basement, centre gable-front entrance, asphalt roof returned eaves (Sec.7).
Evidence: Pointed-arch sash with curved intersecting muntins, louvered shutters, Greek Revival cornice, Federal entry surround with pilasters/entablature, pointed-arch sash above door and in gable.
Evidence: Two-stage clapboard belfry on front roof peak with pointed-arch louvered shutters, cresting, brick chimney near NW corner.
Match: confident (named Starksboro Village Meeting House, score 56.4, 8.6m). Chosen bece34d9-f73a-4e4d-a21c-f9d583a59625 score 56.4 dist 8.6m.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="85002768"; NAME='Starksboro Village Meeting House'; GERS="bece34d9-f73a-4e4d-a21c-f9d583a59625"
ANG=4.5; EAVE=5.8; TOTAL=15.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.057357275, 44.225884175000004)
FOOTPRINTS=[
 {'gersId': 'bece34d9-f73a-4e4d-a21c-f9d583a59625', 'version': 1, 'outline': [[-73.0572557, 44.225945], [-73.057471, 44.2259327], [-73.0574588, 44.2258233], [-73.0572436, 44.2258357], [-73.0572557, 44.225945]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009dc0cf13aa4352c0edd808c4eb1c4640fb5dd89aad4352c06accda5ceb1c464084b7ac67ad4352c0601624c7e71c4640f1790fe1a94352c077e2282fe81c46409dc0cf13aa4352c0edd808c4eb1c4640",-73.057357275,44.225884175000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.6,8.6,-6.1,6.1,0,5.8)
    s.roof_gable(-8.6,8.6,-6.1,6.1,5.8,9.2,axis='u')
    # stage-2 identity/openings
    W(((-8.6,-6.1),(8.6,-6.1)),[0.167, 0.5, 0.833],1.05,1.6,5.0,'gothic')
    W(((8.6,6.1),(-8.6,6.1)),[0.167, 0.5, 0.833],1.05,1.6,5.0,'gothic')
    W(((-8.6,6.1),(-8.6,-6.1)),[0.167, 0.5, 0.833],1.05,1.6,5.0,'gothic')
    W(((8.6,-6.1),(8.6,6.1)),[0.167, 0.5, 0.833],1.05,1.6,5.0,'gothic')
    s.win(((8.6,-6.1),(8.6,6.1)),0.5,1.35,0.2,2.9,'door')
    s.box(6.0,8.6,-1.7,1.7,8.8,11.4,mat='trim'); s.box(6.3,8.4,-1.4,1.4,11.4,13.8,mat='trim')
    s.win(((8.4,-1.4),(8.4,1.4)),0.5,1.1,11.8,13.3,'gothic'); s.pyramid(7.35,0,1.45,1.45,13.8,15.4,mat='roof')
    s.win(((8.6,-6.1),(8.6,6.1)),0.5,1.0,6.4,7.8,'gothic')
    # stage-3 materials/refinement
    s.chimney(-7.8,3.5,8.2,10.2,w=0.8,mat='accent')
    s.band(-8.6,8.6,-6.1,6.1,5.35,5.8,mat='trim',off=0.11); s.band(-8.6,8.6,-6.1,6.1,0,1.4,mat='accent',off=0.08)
    s.steps(((8.6,-6.1),(8.6,6.1)),0.5,w=2.2,top=1.0,n=4)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: belfry cresting/finial, intersecting muntins, shutters, stone basement
    for i in range(7):
        u=6.45+i*0.3; s.box(u,u+0.14,-0.08,0.08,14.55,14.95,mat='trim')
    s.cone(7.35,0,0.18,15.35,15.75,mat='trim',seg=8)
    for seg in [((8.6,-6.1),(8.6,6.1)),((-8.6,-6.1),(8.6,-6.1)),((8.6,6.1),(-8.6,6.1))]:
        for t in (0.167,0.5,0.833):
            POLY(seg,t,0.09,[(-.5,1.6),(.5,1.6),(.5,5.0),(-.5,5.0)],'trim')
            for z in (2.7,3.8): POLY(seg,t,1.0,[(-.5,z),(.5,z),(.5,z+0.11),(-.5,z+0.11)],'trim')
            for dt in (-0.045,0.045): POLY(seg,t+dt,0.48,[(-.5,1.7),(.5,1.7),(.5,4.9),(-.5,4.9)],'accent')
    for z in (0.35,0.7,1.05):
        s.band(-8.6,8.6,-6.1,6.1,z,z+0.13,mat='trim',off=0.12)
    for t in (0.25,0.75): s.win(((8.6,-6.1),(8.6,6.1)),t,0.8,0.45,1.25)
    for seg in [((8.4,-1.4),(8.4,1.4)),((6.3,1.4),(8.4,1.4)),((8.4,-1.4),(6.3,-1.4))]:
        s.win(seg,0.5,0.95,11.75,13.35,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/ridge 9.2m/belfry 15.4m; Overture height 15.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
