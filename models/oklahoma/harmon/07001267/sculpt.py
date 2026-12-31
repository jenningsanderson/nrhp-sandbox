#!/usr/bin/env python3
"""Hollis City Hall and Jail (07001267), 101 W. Jones St., Hollis.
Evidence: 1939 WPA two-story stone flat-roof Modern Movement city hall/jail, east front with recessed limestone-surround entry, CITY AND COUNTY JAIL panel, corner pilasters, single 6/6 windows flanking entry and three second-floor windows, long north elevation with eight second-floor 6/6 windows, parapet with limestone caps. Photos viewed (east front, north side).
MATCH: Chosen nearest candidate 0 (score 30.6, dist 9.4m, area 134.1m2); front width fits photo but footprint depth is truncated vs documented long north elevation (ML split/too-small), so identity_held and footprint too-small flagged. Candidate 1 west (364.7m2 L-shape, wrong orientation) rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="07001267"; NAME='Hollis City Hall and Jail'; GERS="7a9495ce-76a1-4270-a186-1645a2473df4"
ANG=0; EAVE=7.2; TOTAL=7.6
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.3, 0.27, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-99.91750623,34.68262647)
FOOTPRINTS=[{'gersId': '7a9495ce-76a1-4270-a186-1645a2473df4', 'version': 4, 'outline': [[-99.9175033, 34.6826709], [-99.917573, 34.6826703], [-99.9175714, 34.6825578], [-99.9174427, 34.682559], [-99.917444, 34.6826507], [-99.917503, 34.6826501], [-99.9175033, 34.6826709]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000037dec25fb8fa58c027b792c26157414054ac1a84b9fa58c0aa398abd61574140adaf647db9fa58c09a50d20d5e5741400d1d9661b7fa58c0944be3175e57414055fa0967b7fa58c0b78b1f1961574140d7be805eb8fa58c0390e17146157414037dec25fb8fa58c027b792c261574140",-99.91750623,34.68262647)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix: documented long north elevation (eight 2nd-floor windows ~6ft apart) extends west beyond truncated ML footprint; east front stays rooted, footprint too-small still flagged
    s.walls(-17,5.9,-7.5,2.7,0,EAVE); s.walls(-6.2,0.3,2.7,4.9,0,EAVE)
    s.box(-17.2,6.1,-7.7,2.9,EAVE,TOTAL,mat='roof'); s.box(-6.4,0.5,2.5,5.1,EAVE,TOTAL,mat='roof')
#STAGE2
    Ef=((5.9,-7.5),(5.9,2.7)); Nf=((-17,2.7),(5.9,2.7)); Sf=((5.9,-7.5),(-17,-7.5))
    s.win(Ef,0.5,1.9,0.35,3.0,'door')
    for t in (0.18,0.82): s.win(Ef,t,1.0,1.2,3.0)
    for t in (0.18,0.5,0.82): s.win(Ef,t,1.0,4.4,6.3)
    for i in range(8): s.win(Nf,0.06+i*0.08,0.9,4.4,6.3)  # eight at ~1.83m (6ft) spacing
    s.win(Nf,0.88,0.9,4.4,6.3); s.win(Nf,0.88,0.9,1.2,3.0)  # east-end pair, one each floor
    s.win(Nf,0.72,1.0,0.2,2.9,'door'); s.win(Nf,0.62,0.9,1.2,3.0)  # off-centre north door + boarded window
    for t in (0.15,0.35,0.55,0.75,0.9): s.win(Sf,t,0.9,4.4,6.3); s.win(Sf,t,0.9,1.2,3.0)
#STAGE3
    s.box(5.9,6.15,-2.9,-1.9,3.15,3.85,mat='trim')  # entry inscription panel, lettering not modelled
    for v in (-7.5,2.7): s.box(5.75,6.05,v-0.35,v+0.35,0,7.35,mat='trim')  # corner pilasters
    s.band(-17,5.9,-7.5,2.7,6.9,7.2,mat='trim',off=0.07)  # limestone parapet cap, full length
    s.steps(Ef,0.5,w=2.6,top=0.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 7.6m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
