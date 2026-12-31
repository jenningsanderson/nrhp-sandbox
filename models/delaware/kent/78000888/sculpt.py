#!/usr/bin/env python3
"""Cherbourg Round Barn (SW of Little Creek off DE 9, Little Creek).
Evidence: NPS Text Sec.7 + Photos (2 exterior, 3 interior) viewed. Quote: 'circular building with a two-story, cast, reinforced concrete wall surmounted by a grand two-pitched conical frame roof'; 'wall is approximately 72 feet in diameter, with front and rear main entrances closed by green painted, wooden, double sliding doors. Two lesser access doors... at 90 degrees'; 'seventeen nine-pane casement windows' first floor, 'Six evenly spaced, six-pane casement windows' in loft wall; 'circular cupola with a conical roof'; composition shingles over wood; 'flanked by two sets of paired, cast concrete silos'. Photos: pale concrete drum, dark two-pitch cone, white cupola, big sliding door, domed silos flanking.
MATCH: Top candidate chosen: exact Overture name 'Cherbourg Round Barn', score 60.5, dist 4.5 m, area 379.2 m2, 12-gon outline 22.5 m across matching 72 ft diameter. Silos are outside this footprint and NOT modelled (flagged; no defensible silo footprint in candidates - neighbours are other farm buildings). Identity confident by exact name+round plan.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="78000888"; NAME="Cherbourg Round Barn"; GERS="af226fb4-d78f-4331-a604-f7f72082360d"
ANG=0; EAVE=6.5; TOTAL=15.2
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.3, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.45689153076923, 39.15106952307693)
FOOTPRINTS=[
 {'gersId': 'af226fb4-d78f-4331-a604-f7f72082360d', 'version': 1, 'outline': [[-75.4567872, 39.1510228], [-75.4567698, 39.1510734], [-75.4567872, 39.151124], [-75.456835, 39.1511611], [-75.4569002, 39.1511746], [-75.4569655, 39.1511611], [-75.4570132, 39.151124], [-75.4570307, 39.1510734], [-75.4570132, 39.1510228], [-75.4569655, 39.1509858], [-75.4569002, 39.1509722], [-75.456835, 39.1509858], [-75.4567872, 39.1510228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000cf4e61003cdd52c0a57911b7549343403b3366b73bdd52c0d425885f56934340cf4e61003cdd52c003d2fe0758934340c32adec83cdd52c0b576363f599343404c2256da3ddd52c0317e75b0599343409e7939ec3edd52c0b576363f59934340c8f54ab43fdd52c003d2fe07589343402771b1fd3fdd52c0d425885f56934340c8f54ab43fdd52c0a57911b7549343409e7939ec3edd52c08894b080539343404c2256da3ddd52c076cd9a0e53934340c32adec83cdd52c08894b08053934340cf4e61003cdd52c0a57911b754934340",-75.45689153076923,39.15106952307693)
T,_th=uv_transform(ANG)
def at(s,seg,positions,w,h0,h1,kind="rect"):
    """Openings at absolute u/v positions along seg (hand-specified bays)."""
    (x0,y0),(x1,y1)=seg
    for p in positions:
        t=(p-x0)/(x1-x0) if abs(x1-x0)>abs(y1-y0) else (p-y0)/(y1-y0)
        s.win(seg,t,w,h0,h1,kind)

CX,CY,R=-0.75,0.43,11.1  # drum centre/radius from footprint 12-gon (72 ft dia.)
def massing(s):
    s.cyl(CX,CY,R,0,6.5,mat='wall',seg=28)  # two-story cast concrete drum
    _frustum(s,R+0.45,6.5,6.9,10.9)  # lower steep pitch of two-pitched cone
    _frustum(s,6.9,10.9,1.9,13.7)  # upper shallower pitch (break ~2/3 up, text)
    s.cyl(CX,CY,1.85,13.6,14.45,mat='trim',seg=16)  # circular cupola
    s.cone(CX,CY,2.15,14.45,15.2,mat='roof',seg=16)
def _frustum(s,r0,h0,r1,h1,seg=28):
    for i in range(seg):
        a1,a2=2*math.pi*i/seg,2*math.pi*(i+1)/seg
        q=lambda r,a,h: P(s.T(CX+r*math.cos(a),CY+r*math.sin(a)),h)
        s.B.g.quad('roof',q(r0,a1,h0),q(r0,a2,h0),q(r1,a2,h1),q(r1,a1,h1),u=3,v=2)
def _around(s,n,phase,w,h0,h1,kind="rect",skip=()):
    for i in range(n):
        a=phase+2*math.pi*i/n
        if any(abs((a-b+math.pi)%(2*math.pi)-math.pi)<0.24 for b in skip): continue
        px,py=CX+R*math.cos(a),CY+R*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        s.win(((px-tx*1.4,py-ty*1.4),(px+tx*1.4,py+ty*1.4)),0.5,w,h0,h1,kind)
def openings(s):
    for a in (math.pi/2,-math.pi/2):  # front/rear main entrances, green double sliding doors
        px,py=CX+R*math.cos(a),CY+R*math.sin(a); tx,ty=-math.sin(a),math.cos(a)
        s.win(((px-tx*2.2,py-ty*2.2),(px+tx*2.2,py+ty*2.2)),0.5,3.6,0.1,3.9,"door")
    for a in (0,math.pi):  # lesser doors at 90 degrees
        px,py=CX+R*math.cos(a),CY+R*math.sin(a); tx,ty=-math.sin(a),math.cos(a)
        s.win(((px-tx*1.2,py-ty*1.2),(px+tx*1.2,py+ty*1.2)),0.5,1.4,0.1,2.6,"door")
    _around(s,17,0.18,0.95,1.5,2.7,skip=(0,math.pi/2,math.pi,-math.pi/2))  # 17 nine-pane casements
    _around(s,6,0.52,0.85,4.9,5.9)  # six loft casements
def refine(s):
    s.cyl(CX,CY,R+0.14,6.25,6.55,mat='trim',seg=28)  # cantilevered concrete plate at wall top
    s.cyl(CX,CY,R+0.08,3.15,3.35,mat='trim',seg=28)  # floor lip / formwork band
    s.cyl(CX,CY,2.0,13.45,13.65,mat='trim',seg=16)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Concrete wall eave 6.5 m (two stories), cone break ~11.0 m at 2/3 height, cupola top 15.2 m, from Photos proportions vs 22 m diameter; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
