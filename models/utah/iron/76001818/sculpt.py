#!/usr/bin/env python3
"""Parowan Meetinghouse (Center block of Main St., between Center and 100 South St., Parowan).
Evidence: Parowan Meetinghouse 1862-66, center block Main St: rectangular box 45x50 ft, 28 ft high, native red/orange-brown sandstone coursed rubble walls/foundation, low-pitched gable roof, louvered belfry with steep spire over entry, symmetrical front with two entrances (men/women), circular medallion upper front gable, simply moulded cornice/frieze, 16/16 double-hung windows 3 per side regularly spaced, 8/8 lower windows below, paneled entry doors c.2x8 ft, split-level interior. Text Section 7 + Photo p.1 (east side) viewed.
MATCH: Point-in-footprint top candidate 4e2405dc named 'Parowan's Old Rock Church' (score 90, 252 m2, 14.3x17.6 m vs documented 13.7x15.2 m); name/size convergence.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='76001818'; NAME='Parowan Meetinghouse'; GERS='4e2405dc-7cc0-4ee0-a0e2-ae5a096dc430'
ANG=0; EAVE=6.2; TOTAL=15.0
WALL=[0.66, 0.48, 0.36, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='ashlar'
ANCHOR=(-112.828814775, 37.84122845)
FOOTPRINTS=[
 {'gersId': '4e2405dc-7cc0-4ee0-a0e2-ae5a096dc430', 'version': 3, 'outline': [[-112.8288962, 37.8411488], [-112.8287333, 37.8411489], [-112.8287334, 37.8413081], [-112.8288962, 37.841308], [-112.8288962, 37.8411488]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000005000000d6b1a5a20c355cc0ea888dc3aaeb4240cb2665f709355cc07f4864c4aaeb42409686d0f709355cc011aedbfbafeb4240d6b1a5a20c355cc07cee04fbafeb4240d6b1a5a20c355cc0ea888dc3aaeb4240',-112.828814775,37.84122845)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-7.1,7.1,-7.9,7.9,0,0.5,mat='trim')
    s.walls(-6.85,6.85,-7.6,7.6,0.5,6.2)
    s.roof_gable(-6.85,6.85,-7.6,7.6,6.2,8.5,axis='v',over=0.5)
 
    W((6.85,-7.6),(6.85,7.6),[0.25,0.5,0.75],1.3,2.6,5.4)
    W((6.85,-7.6),(6.85,7.6),[0.25,0.5,0.75],1.1,0.9,2.3)
    W((-6.85,-7.6),(-6.85,7.6),[0.25,0.5,0.75],1.3,2.6,5.4)
    W((-6.85,-7.6),(-6.85,7.6),[0.25,0.5,0.75],1.1,0.9,2.3)
    W((-6.85,7.6),(6.85,7.6),[0.3,0.7],1.25,0.5,3.3,'door')
    W((-6.85,7.6),(6.85,7.6),[0.5],1.35,6.55,7.9,'disc')
    W((-6.85,-7.6),(6.85,-7.6),[0.35,0.65],1.2,2.6,5.4)
    s.box(-1.45,1.45,5.1,7.55,7.5,10.6,mat='wall')
    W((-1.45,7.55),(1.45,7.55),[0.5],1.2,8.2,10.1,'arch')
    W((1.45,5.1),(1.45,7.55),[0.5],1.2,8.2,10.1,'arch')
    W((-1.45,5.1),(-1.45,7.55),[0.5],1.2,8.2,10.1,'arch')
    s.pyramid(0,6.32,1.85,1.85,10.6,14.2,mat='roof')
    s.cone(0,6.32,0.18,14.1,15.0,mat='roof',seg=8)
 
    s.band(-6.85,6.85,-7.6,7.6,5.85,6.22,mat='trim',off=0.1)
    s.band(-6.85,6.85,-7.6,7.6,0.5,0.95,mat='trim',off=0.08)
    s.steps(((-6.85,7.6),(6.85,7.6)),0.3,w=1.8,top=0.5,n=3)
    s.steps(((-6.85,7.6),(6.85,7.6)),0.7,w=1.8,top=0.5,n=3)

    # stage-5: 16/16 + 8/8 side rhythm with sash bars, twin entrances, medallion, cornice/frieze
    for u in (-6.85,6.85):
        for v in (-3.8,0,3.8):
            for h in (3.55,4.5): s.box(u-0.1,u+0.1,v-0.68,v+0.68,h,h+0.09,mat='trim')
            s.box(u-0.1,u+0.1,v-0.68,v+0.68,5.42,5.68,mat='trim')
    for u in (-2.74,2.74):
        for du in (-0.78,0.78): s.box(u+du-0.13,u+du+0.13,7.55,7.82,0.5,3.55,mat='trim')
        s.box(u-0.9,u+0.9,7.55,7.82,3.35,3.62,mat='trim')
    W((-6.85,7.6),(6.85,7.6),[0.5],1.1,2.6,5.4); W((-6.85,-7.6),(6.85,-7.6),[0.5],1.1,0.9,2.3)
    s.band(-6.85,6.85,-7.6,7.6,5.45,5.85,mat='trim',off=0.07)
    for h in (1.8,3.0,4.2): s.band(-6.85,6.85,-7.6,7.6,h,h+0.09,mat='trim',off=0.045)
    for u,v in ((-6.85,-7.6),(6.85,-7.6),(-6.85,7.6),(6.85,7.6)):
        s.box(u-0.26,u+0.26,v-0.26,v+0.26,0.5,6.2,mat='trim')
    s.band(-1.45,1.45,5.1,7.55,10.25,10.62,mat='trim',off=0.09)
    W((-1.45,5.1),(1.45,5.1),[0.5],1.2,8.2,10.1,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented height 28 ft (8.5 m) to ridge; eave 6.2/ridge 8.5, belfry/steeple total 13.5 m from photo. Overture height 2.2 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
