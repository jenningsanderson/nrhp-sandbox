#!/usr/bin/env python3
"""Vincelette Futuro House (4388 Deep Grass Lane, Houston), Matti Suuronen Futuro installed 1977. Evidence: NPS Text/Photos PDFs not digitized (placeholder); Delaware SHPO nomination form Sept 2023 Sec.7 read in full (photos separate, not embedded). White fiberglass/polyester ellipsoid 26 ft diameter x 13 ft high, cradled 24 in above ground on steel legs/concrete piers, 16 elliptical equidistant acrylic windows above the seam below the widest point, door under a window facing southwest with retractable 5-step stair, 36-inch acrylic skylight dome, two downward windows not separately modelled. MATCH: top candidate score 37.3, dist 2.7 m, circular 8.0 m footprint area 49.7 m2 - exact Futuro diameter. Sheds/solar array noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009680"; NAME="Vincelette Futuro House"; GERS="7fc07c7a-f8d2-4034-a0cf-db0ddaf923b9"
ANG=0; EAVE=2.6; TOTAL=4.8
WALL=[0.92, 0.92, 0.9, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.2, 0.3, 0.38, 1]; TEXTURE="stucco"
ANCHOR=(-75.5144736, 38.920181165)
FOOTPRINTS=[
 {'gersId': '7fc07c7a-f8d2-4034-a0cf-db0ddaf923b9', 'version': 2, 'outline': [[-75.5145166, 38.9201875], [-75.514517, 38.9201758], [-75.5145125, 38.9201646], [-75.5145037, 38.920155], [-75.5144913, 38.9201482], [-75.5144769, 38.9201448], [-75.5144613, 38.9201453], [-75.5144468, 38.9201498], [-75.514435, 38.9201577], [-75.5144273, 38.9201682], [-75.5144244, 38.9201801], [-75.5144268, 38.9201921], [-75.5144341, 38.9202028], [-75.5144455, 38.920211], [-75.5144594, 38.9202158], [-75.5144744, 38.9202168], [-75.5144891, 38.920214], [-75.5145019, 38.9202077], [-75.5145114, 38.9201986], [-75.5145166, 38.9201875]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000014000000f18f08d7ede052c0105839b4c87543401b0fb6d8ede052c00bc91352c87543408638d6c5ede052c0edf71ff4c7754340f24aeda0ede052c01d2098a3c7754340e6e4ea6cede052c0943c8d6ac77543400a038530ede052c0d0ca074ec7754340b0a316efece052c0b8883952c77543400a6245b2ece052c0e135f977c7754340bd3ac780ece052c0cf543ebac7754340da6a7b60ece052c0dbe85212c8754340ec905154ece052c00bf72576c8754340e68b625eece052c0cfc4cfdac87543409fdc007dece052c004d89134c9754340c284d1acece052c0b1355b79c9754340ab871ee7ece052c099219fa1c975434045a80826ede052c0699d02aac975434081a9b063ede052c022a98592c9754340b68e6099ede052c08183ac5dc9754340d41a39c1ede052c099695611c9754340f18f08d7ede052c0105839b4c8754340",-75.5144736,38.920181165)
T,_th=uv_transform(ANG)

CX,CV,R,HZ,CZ=0.25,-0.04,3.96,1.98,2.58   # 26 ft diameter, 13 ft shell, cradled 0.6 m up
def _pt(ang,phi,off=0.0):
    r=(R+off)*math.cos(phi); return (CX+r*math.cos(ang),CV+r*math.sin(ang),CZ+(HZ+off*0.5)*math.sin(phi))
def _tri(s,mat,a,b,c): s.B.g.triangle(mat,P((a[0],a[1]),a[2]),P((b[0],b[1]),b[2]),P((c[0],c[1]),c[2]))
def massing(s):
    phis=[math.radians(x) for x in (-82,-62,-42,-24,-8,8,24,42,62,82)]
    for i in range(len(phis)-1):
        for j in range(36):
            a0,a1=2*math.pi*j/36,2*math.pi*(j+1)/36
            _tri(s,'wall',_pt(a0,phis[i]),_pt(a1,phis[i]),_pt(a1,phis[i+1]))
            _tri(s,'wall',_pt(a0,phis[i]),_pt(a1,phis[i+1]),_pt(a0,phis[i+1]))
    for j in range(36):  # top and bottom caps
        a0,a1=2*math.pi*j/36,2*math.pi*(j+1)/36
        _tri(s,'wall',(CX,CV,CZ+HZ),_pt(a0,phis[-1]),_pt(a1,phis[-1]))
        _tri(s,'wall',(CX,CV,CZ-HZ),_pt(a1,phis[0]),_pt(a0,phis[0]))
    for k in range(4):   # four concrete piers + steel legs cradling the shell
        a=math.radians(45+90*k); u,v=CX+2.25*math.cos(a),CV+2.25*math.sin(a)
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,0.55,mat='trim')
        s.column(u*0.92+CX*0.08,v*0.92+CV*0.08,0.45,1.25,0.09,mat='roof')
def openings(s):
    for k in range(16):  # 16 elliptical equidistant acrylic windows above the seam
        a=2*math.pi*k/16+math.pi/16; phi=math.radians(14)
        c=_pt(a,phi,0.03); tang=(-math.sin(a),math.cos(a))
        pts=[]
        for t in range(12):
            th=2*math.pi*t/12
            pts.append((c[0]+tang[0]*0.5*math.cos(th),c[1]+tang[1]*0.5*math.cos(th),c[2]+0.42*math.sin(th)))
        for t in range(12): _tri(s,'accent',c,pts[t],pts[(t+1)%12])
    # door under a window, facing southwest, with retractable 5-step stair down
    a=math.radians(225); d=(math.cos(a),math.sin(a)); tang=(-math.sin(a),math.cos(a))
    base=(CX+3.55*d[0],CV+3.55*d[1])
    for sgn in (-1,1): pass
    p=[(base[0]+tang[0]*0.46,base[1]+tang[1]*0.46,0.78),(base[0]-tang[0]*0.46,base[1]-tang[1]*0.46,0.78),
       (base[0]-tang[0]*0.40,base[1]-tang[1]*0.40,2.42),(base[0]+tang[0]*0.40,base[1]+tang[1]*0.40,2.42)]
    _tri(s,'accent',p[0],p[1],p[2]); _tri(s,'accent',p[0],p[2],p[3])
    for i in range(5):
        r=3.75+i*0.34; u,v=CX+r*d[0],CV+r*d[1]; h=0.72-i*0.15
        s.B.g.box('trim',[u,h-0.045,-v],[0.95,0.09,0.34],yaw=math.radians(45))
def refine(s):
    for j in range(36):  # seam below the widest point, steel girdle band
        a0,a1=2*math.pi*j/36,2*math.pi*(j+1)/36
        _tri(s,'roof',_pt(a0,math.radians(-13),0.025),_pt(a1,math.radians(-13),0.025),_pt(a1,math.radians(-9),0.025))
        _tri(s,'roof',_pt(a0,math.radians(-13),0.025),_pt(a1,math.radians(-9),0.025),_pt(a0,math.radians(-9),0.025))
    s.cyl(CX,CV,0.47,4.42,4.62,mat='accent',seg=18)      # 36-inch acrylic skylight dome
    s.cone(CX,CV,0.47,4.6,4.82,mat='accent',seg=18)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Shell 13 ft (3.96 m) cradled 0.6 m up: widest point 2.6 m, top 4.56 m, skylight 4.8 m, per nomination dimensions; Overture height 3.88 m close to shell alone.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
