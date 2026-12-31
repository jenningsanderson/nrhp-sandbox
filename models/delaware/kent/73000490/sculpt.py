#!/usr/bin/env python3
"""Tyn Head Court (E of Dover on S. Little Creek Rd., Dover). Evidence: NPS Text Sec.7 + Photos pp.1-4 viewed (south wall, north wall). Sec.7: 'Wethered Court, a three-bay gambrel-roofed structure, is constructed of brick and completely stuccoed'; front/west facade shallow box cornice, bevelled water table, three shed-roofed dormers, rectangular light over entry, segmental-arch basement windows; rear/east facade matches front except no water table/entry light and only two dormers (center and south bays); north facade two asymmetrically placed windows; south facade evidence of removed lower wing, two first-floor windows; south wing removed 1954. Photos: white stucco gambrel house, shed dormers, entry with steps/railing, chimney at north gable.
MATCH: Top candidate score 35.4, dist 4.6 m, area 75.7 m2, 9.2x8.2 m - fits a three-bay gambrel house (car in north-wall photo gives scale). Larger candidates 34 m west (119.8 and 306.7 m2) are farm buildings, rejected by size/form. Front (west) modelled on NW long side (v-max), gambrel gables at u ends. Anchor unverified.
Frame u at 29 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000490"; NAME="Tyn Head Court"; GERS="88753ecc-3f54-4185-b5c5-121105fec8ac"
ANG=29; EAVE=3.5; TOTAL=7.5
WALL=[0.89, 0.86, 0.8, 1]; ROOF=[0.27, 0.26, 0.27, 1]; ACCENT=[0.13, 0.14, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-75.476253875, 39.154497649999996)
FOOTPRINTS=[
 {'gersId': '88753ecc-3f54-4185-b5c5-121105fec8ac', 'version': 4, 'outline': [[-75.4762309, 39.1545502], [-75.4763237, 39.15451], [-75.4762768, 39.1544451], [-75.4761841, 39.1544853], [-75.4762309, 39.1545502]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000f362b917ade52c08e4b0b4dc8934340d27366167cde52c0d673d2fbc6934340fcf5af517bde52c083c366dbc49343400318e0cc79de52c03b9b9f2cc69343400f362b917ade52c08e4b0b4dc8934340",-75.476253875,39.154497649999996)
T,_th=uv_transform(ANG)

def gambrel(s,u0,u1,v0,v1,eave,brk,ridge):
    # bespoke gambrel: lower steep slopes to break inset, upper slopes to ridge along u
    vm=(v0+v1)/2; inset=(v1-v0)*0.30
    for a,b,va,vb in ((u0,u1,v0,v0+inset),(u1,u0,v1,v1-inset)):
        s.B.roof_quad("roof",(s.T(a,va-0.25 if va==v0 else va+0.25),eave),(s.T(b,va-0.25 if va==v0 else va+0.25),eave),
                      (s.T(b,vb),brk),(s.T(a,vb),brk))
        s.B.roof_quad("roof",(s.T(b,vb),brk),(s.T(a,vb),brk),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
    for u in (u0,u1):  # pentagonal gambrel gable ends
        pts=[(v0,eave),(v0+inset,brk),(vm,ridge),(v1-inset,brk),(v1,eave)]
        for i in range(1,4):
            s.B.g.triangle("wall",P(s.T(u,pts[0][0]),pts[0][1]),P(s.T(u,pts[i][0]),pts[i][1]),P(s.T(u,pts[i+1][0]),pts[i+1][1]))
def shed_dormer(s,u,vface,sgn):
    # sgn +1: faces v-max (front); body extends toward ridge
    v1=vface-sgn*1.15  # shallow shed dormer in steep gambrel slope (photo p.1)
    s.walls(u-0.62,u+0.62,min(vface,v1),max(vface,v1),4.35,5.45,sides="EW"+("N" if sgn>0 else "S"))
    s.roof_shed_v(u-0.72,u+0.72,min(vface,v1)-0.1,max(vface,v1)+0.1,
                  5.7 if sgn<0 else 5.45,5.45 if sgn<0 else 5.7,over=0.1)
    s.win(((u-0.62,vface),(u+0.62,vface)),0.5,0.75,4.6,5.35)
def massing(s):
    s.box(-4.7,4.7,-4.2,4.2,0,0.5,mat='trim')           # raised basement / water table
    s.walls(-4.6,4.6,-4.1,4.1,0,3.5)                    # stuccoed brick, front v=4.1 (west nominal)
    gambrel(s,-4.6,4.6,-4.1,4.1,3.5,5.7,7.5)
def openings(s):
    F=((-4.6,4.1),(4.6,4.1)); B=((4.6,-4.1),(-4.6,-4.1))
    for u in (0.0,3.0): s.win(F,(u+4.6)/9.2,0.95,1.25,3.05)  # windows center+north bays
    s.win(F,1.6/9.2,1.15,0.55,2.95,"door")              # entry in south end bay (photo p.1)
    s.win(F,1.6/9.2,0.85,3.08,3.42)                     # rectangular light over entry
    for u in (-3.0,0.0,3.0): s.win(B,(4.6-u)/9.2,0.95,1.25,3.05)
    for u in (-3.0,3.0):
        s.win(F,(u+4.6)/9.2,0.75,0.1,0.7,"arch"); s.win(B,(4.6-u)/9.2,0.75,0.1,0.7,"arch")
    N=((4.6,4.1),(4.6,-4.1)); S=((-4.6,-4.1),(-4.6,4.1))
    s.win(N,0.30,0.9,1.25,3.0); s.win(N,0.72,0.85,1.25,3.0)  # north two asymmetric first-floor windows (photo p.3)
    s.win(S,0.32,0.9,1.25,3.0); s.win(S,0.72,0.9,1.25,3.0)  # south two first-floor windows; no centre attic windows
def refine(s):
    s.band(-4.6,4.6,-4.1,4.1,3.28,3.52,mat='trim',off=0.08)      # shallow box cornice
    s.band(-4.6,4.6,-4.1,4.1,0.62,0.8,mat='trim',off=0.07)       # bevelled water table
    for u in (-3.0,0.0,3.0): shed_dormer(s,u,3.55,1)              # three front shed dormers
    for u in (-3.0,0.0): shed_dormer(s,u,-3.55,-1)                # two rear dormers (center+south)
    s.chimney(4.35,0,6.4,8.35,w=0.85)                            # north gable chimney only (photos)
    s.box(-3.95,-2.05,4.1,5.15,0,0.55,mat='trim')                # stoop at south end-bay entry
    s.rail(((-3.9,5.05),(-2.1,5.05)),0.55,1.35,n=7)
    s.steps(((-4.6,4.1),(4.6,4.1)),1.6/9.2,w=1.7,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wall eave 3.5 m, gambrel break 5.7 m, ridge 7.5 m (Photos south/north walls: one full story + gambrel attic story, raised basement). Overture height 3.65 m is near eave only, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
