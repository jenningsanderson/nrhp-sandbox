#!/usr/bin/env python3
"""Fromme-Birney Round Barn (87001253), SW of Mullinville, Kiowa County.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (east elevation
photo 1 of 19 viewed). c.1908-1912 one-story sixteen-sided frame barn, facade
entry facing east on an east-west axis, 70 ft across opposite corners, each
exterior bay 14 ft, almost 50 ft tall, wall panels 10 ft tall sided with clear
white pine with corner posts. Double-pitch domical roof in sixteen units,
wood shingles bounded by galvanized metal strips; sixteen-sided cupola vent
with miniature double-pitch domical roof and metal weathervane. Facade double
door flanked by wall panels with central windows; door panels surmounted by a
small window alternate between single-window panels; many shutters/doors gone
in 1987. Interior central granary/stalls not modelled (exterior model).
MATCH: sole candidate, score 29.6, dist 10.4 m, area 255.4 m2, Microsoft ML
Buildings, height 9.0 m. Its 13.07x19.46 m rectangle is a clipped ML outline
of the round plan (documented diameter 21.34 m): identity is corroborated by
the isolated rural site and 10.4 m proximity, but the footprint is too small
and rectangular, so the 16-gon is scaled to the footprint bounds (E-W
compressed) and flagged identity_held/footprint-clipped. Anchor = footprint
ring vertex-mean, never the NRHP point.
Frame: u east (13.07 m footprint width), v north (19.46 m), facade panel at +u.
Heights are the documented 10 ft walls / almost 50 ft total.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001253"; NAME="Fromme-Birney Round Barn"; GERS="92dd62ca-4bb8-4bf9-844b-ffe164ea6a9b"
ANG=0.0; EAVE=3.05; TOTAL=15.24; W=13.07; D=19.46
WALL=[0.55,0.48,0.40,1]; ROOF=[0.42,0.36,0.30,1]; ACCENT=[0.18,0.16,0.14,1]; TEXTURE="clapboard"
ANCHOR=(-99.508958,37.526795)
FOOTPRINTS=[
 {'gersId': '92dd62ca-4bb8-4bf9-844b-ffe164ea6a9b', 'version': 4, 'outline': [[-99.509032, 37.526707], [-99.508884, 37.526707], [-99.508884, 37.526883], [-99.509032, 37.526883], [-99.509032, 37.526707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008527f4fa93e058c082c98d226bc342404a5d328e91e058c082c98d226bc342404a5d328e91e058c0c0e8f2e670c342408527f4fa93e058c0c0e8f2e670c342408527f4fa93e058c082c98d226bc34240",-99.508958,37.526795)
T,_th=uv_transform(ANG)
RX,RY=W/2,D/2
def ring(scale):
    # 16 vertices, clockwise from +11.25 deg so a flat facade panel faces east
    return [(RX*scale*math.cos(math.radians(11.25-22.5*k)),
             RY*scale*math.sin(math.radians(11.25-22.5*k))) for k in range(16)]
def frustum(s,scale0,h0,scale1,h1,mat="roof"):
    a,b=ring(scale0),ring(scale1)
    for k in range(16):
        j=(k+1)%16
        s.B.g.triangle(mat,P(T(*a[k]),h0),P(T(*a[j]),h0),P(T(*b[j]),h1))
        s.B.g.triangle(mat,P(T(*a[k]),h0),P(T(*b[j]),h1),P(T(*b[k]),h1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (16-sided walls, double-pitch domical
    # roof, sixteen-sided cupola with miniature domical roof)
    v=ring(1.0)
    for k in range(16):
        s.seg(v[k],v[(k+1)%16],0,EAVE)
    frustum(s,1.04,EAVE,0.62,7.6)          # lower roof pitch, slight eave overhang
    frustum(s,0.62,7.6,0.21,11.6)          # upper roof pitch to cupola base
    c=ring(0.21)
    for k in range(16):
        s.seg(c[k],c[(k+1)%16],11.6,12.7,mat="trim")   # cupola vent walls
    frustum(s,0.25,12.7,0.12,13.6)         # cupola roof, lower pitch
    frustum(s,0.12,13.6,0.01,14.4)         # cupola roof, upper pitch to apex
    # Stage 2: openings/features (east double door; alternating window panels
    # and door panels with a small window above, per Section 7)
    for k in range(16):
        seg=(v[k],v[(k+1)%16])
        if k==0:
            s.win(seg,0.5,2.6,0.05,2.75,'door')        # east facade double door
        elif k%2==1:
            s.win(seg,0.5,0.75,1.55,2.3)               # single central window panel
        else:
            s.win(seg,0.5,1.05,0.05,2.15,'door')       # stall door panel
            s.win(seg,0.5,0.6,2.35,2.85)               # small window above door
    # Stage 3: materials/refinement (corner posts, eave trim ring, cupola
    # trim, weathervane; galvanized roof strips are panel seams, not modelled)
    for p in v:
        s.column(p[0],p[1],0,EAVE,0.09,mat='trim')
    frustum(s,1.05,2.92,1.045,3.08,mat="accent")
    frustum(s,0.23,11.5,0.215,11.65,mat="accent")
    s.column(0,0,14.35,TOTAL,0.035,mat='accent')       # weathervane rod
    s.box(-0.45,0.45,-0.03,0.03,14.95,15.12,mat='accent')  # vane arrow (form inferred)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.05m (10ft wall panels) / total 15.24m (almost 50ft) from nomination Section 7; Overture height 9.0m not used (clipped ML outline).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
