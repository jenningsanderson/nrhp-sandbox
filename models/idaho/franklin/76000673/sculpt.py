#!/usr/bin/env python3
"""Cowley, Matthias, House (76000673), 110 S. 1st St., E., Preston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1895 locally quarried stone house, two-and-a-half-story gabled forms at right angles making a T plan, entry porch at the intersection (formerly longer; small south-door porch removed), shingled shed dormers lighting upstairs bedrooms, segmental stone arches over rectangular double-hung sash, two chimneys in photo. Photo 1 viewed: front gable facing street (west, 110 S. 1st E.), cross-gable wing behind, dormer on front-gable slope, entry recessed at T intersection south of front gable.
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 182.7 m2, 14.4x12.7 m; margin over next candidate (25.1, a 45 m2 outbuilding west).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: all pointed/round arch windows replaced with rectangular sash under shallow segmental heads; entry porch rebuilt as a real recessed porch (deck, posts, shed roof) inside the footprint outline instead of a flat canopy outside it; shed (not gabled) dormers; invented regular N/E upper grid broken to sparse photo-rhythm openings. T-plan massing, chimneys and west gable front retained.
STAGE-6 (2026-12-30): E-W mirror inside the same rectangular footprint per the
'Looking Southwest' photo caption (camera NE): front gable now faces east,
cross wing and recessed entry porch mirrored to the south-west, dormers,
chimneys and sparse rear openings mirrored with it. No massing, opening or
material change beyond the mirror."""
import math, sys
from pathlib import Path
REF="76000673"; NAME="Cowley, Matthias, House"; GERS="b7cbaa6e-152b-497a-b999-0d874f2a4429"
ANG=0.0; EAVE=5.2; TOTAL=8.2
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-111.87447, 42.0938695)
FOOTPRINTS=[
 {'gersId': "b7cbaa6e-152b-497a-b999-0d874f2a4429", 'version': 1, 'outline': [[-111.874557, 42.093812], [-111.874383, 42.093812], [-111.874383, 42.093927], [-111.874557, 42.093927], [-111.874557, 42.093812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000395fecbdf8f75bc076fc1708020c45406a4b1de4f5f75bc076fc1708020c45406a4b1de4f5f75bc00f9bc8cc050c4540395fecbdf8f75bc00f9bc8cc050c4540395fecbdf8f75bc076fc1708020c4540",-111.87447,42.0938695)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-7.19,7.19,-6.36,6.36
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def segwin(s,seg,t,w,h0,h1):
    # Rectangular sash with a shallow segmental (not pointed/round) head.
    a,b=s.T(*seg[0]),s.T(*seg[1])
    def out(hh0,hh1,rise):
        o=[(-.5,hh0),(.5,hh0),(.5,hh1-rise)]
        for i in range(1,6):
            ang=math.pi*i/6; o.append((0.5*math.cos(ang),hh1-rise+rise*math.sin(ang)))
        o.append((-.5,hh1-rise)); return o
    s.B.poly(a,b,t,w+0.26,out(h0-0.04,h1+0.13,0.16),"trim",0.055)
    s.B.poly(a,b,t,w,out(h0,h1,0.13),"accent",0.075)
    s.B.poly(a,b,t,0.06,[(-.5,h0),(.5,h0),(.5,h1-0.1),(-.5,h1-0.1)],"trim",0.09)
    s.B.poly(a,b,t,w+0.24,[(-.5,h0-0.14),(.5,h0-0.14),(.5,h0-0.02),(-.5,h0-0.02)],"trim",0.09)
def flatwin(s,seg,t,w,h0,h1):
    # Square/flat-headed window with a plain soldier-course lintel strip.
    s.win(seg,t,w,h0,h1)
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.3,[(-.5,h1+0.02),(.5,h1+0.02),(.5,h1+0.2),(-.5,h1+0.2)],"trim",0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE-6 E-W mirror of the stage-5 T plan inside the same outline:
    # front-gable block on the EAST (gable/porch face toward NE/E per the
    # 'Looking Southwest' caption), cross wing + porch to the south-west.
    s.walls(-0.41,U1,V0+1.2,V1,0,EAVE)
    s.roof_gable(-0.41,U1,V0+1.2,V1,EAVE,TOTAL,axis="u",over=0.4)
    s.walls(U0,1.79,V0+1.4,V0+8.6,0,EAVE-0.4)
    s.roof_gable(U0,1.79,V0,V0+8.6,EAVE-0.4,TOTAL-0.7,axis="v",over=0.4)
    # Real entry porch inside the outline (deck, posts, shed roof, door behind)
    s.box(-1.81,1.79,V0,V0+1.4,0,0.35,mat="accent")
    s.roof_shed_v(-1.91,1.89,V0-0.05,V0+1.5,2.75,3.35,over=0.12)
    for u in (-1.46,1.44): s.column(u,V0+0.3,0.35,2.75,0.13)
    s.box(-1.66,1.64,V0+0.18,V0+0.42,2.5,2.78,mat="trim")
    s.win(((U0,V0+1.4),(1.79,V0+1.4)),0.72,1.1,0.35,2.65,"door")
    segwin(s,((U0,V0+1.4),(1.79,V0+1.4)),0.28,0.95,1.05,2.9)
    # Segmental-headed rectangular sash throughout (photo rhythm, sparse rear)
    segwin(s,((U1,V0+1.2),(U1,V1)),0.5,0.95,3.9,5.55)
    segwin(s,((U1,V0+1.2),(U1,V1)),0.5,1.1,1.0,3.1)
    for t in (0.32,0.7): segwin(s,((-0.41,V0+1.2),(U1,V0+1.2)),t,0.9,1.05,2.95)
    segwin(s,((-0.41,V1),(U1,V1)),0.68,0.9,1.05,2.95)
    segwin(s,((-0.41,V1),(U1,V1)),0.34,0.9,3.75,5.35)
    segwin(s,((U0,V0),(U0,V0+8.6)),0.38,0.9,1.05,2.9)
    segwin(s,((U0,V0),(U0,V0+8.6)),0.72,0.9,3.6,5.1)
    # Shingled shed dormers (not gabled) on both slopes of the front block
    for face,vv,sgn in (("S",V0+2.5,1),("N",V1-2.5,-1)):
        s.walls(2.89,4.29,min(vv,vv+sgn*1.5),max(vv,vv+sgn*1.5),4.3,5.55,
                sides="EW"+face)
        s.roof_shed_v(2.79,4.39,min(vv,vv+sgn*1.6),max(vv,vv+sgn*1.6),
                      5.55 if face=="S" else 6.0,6.0 if face=="S" else 5.55,over=0.1)
        s.win(((2.89,vv),(4.29,vv)),0.5,0.8,4.55,5.4)
    s.chimney(1.59,V0+6.6,6.4,9.0,0.75)
    s.chimney(-4.99,V0+4.4,5.9,8.4,0.75)
    s.steps(((-1.81,V0),(1.79,V0)),0.5,w=1.8,top=0.35,n=2)
    s.band(-0.41,U1,V0+1.2,V1,0,0.55,mat="accent",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.2m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
