#!/usr/bin/env python3
"""Jensen, Arendt, House (1431 Ezell St., Gardnerville).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Arendt Jensen House 2-story narrow wood siding cornerboards stylized capitals, 3x2 bay paired 1/1 sash hoods/sills, projecting central bay SW under central gable dormer, entry sidelights/transom, full 1st-story porch Neo-Classical columns turned balusters flat roof dentil cornice balustrade, semicircular SE porch, brick exterior-end chimneys corbelled caps. Garage NE not modelled (Photo 1).
MATCH: score 36.2 at 3.8m margin 16.7. Chosen GERS 03b32f41-b1b2-4bb5-9158-c896ccc5cde0 v2, 227.2 m2,
dist 3.8 m, score 36.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.8m'].
Anchor = footprint ring vertex-mean (-119.74222433333334, 38.942092), never NRHP point.
Frame u at 180 deg (footprint long axis), front -v. Heights eave 6.8 /
total 9.6 m from text/photos/Overture height 5.10815954208374.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="89000126"; NAME="Jensen, Arendt, House"; GERS="03b32f41-b1b2-4bb5-9158-c896ccc5cde0"
ANG=180; EAVE=6.8; TOTAL=9.6
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.62, 0.36, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-119.74222433333334, 38.942092)
FOOTPRINTS=[
 {'gersId': '03b32f41-b1b2-4bb5-9158-c896ccc5cde0', 'version': 2, 'outline': [[-119.742353, 38.942154], [-119.742353, 38.942033], [-119.742187, 38.942033], [-119.742187, 38.942089], [-119.742133, 38.942089], [-119.742133, 38.942154], [-119.742353, 38.942154]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000994528b682ef5dc0d6e5948098784340994528b682ef5dc05b608f89947843400c21e7fd7fef5dc05b608f89947843400c21e7fd7fef5dc0ef75525f967843401212691b7fef5dc0ef75525f967843401212691b7fef5dc0d6e5948098784340994528b682ef5dc0d6e5948098784340",-119.74222433333334,38.942092)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: projecting bay + porch at full scale on principal (SW/-v) face.
    s.box(-7.01,10.25,-6.30,5.97,0,0.35,mat='trim')
    s.walls(-6.76,10.00,-6.05,5.72,0.35,6.80)
    s.roof_hip(-6.76,10.00,-6.05,5.72,6.80,9.60,3.9,over=0.45)
    for cx,cy in [(-6.76,-6.05),(10.0,-6.05),(10.0,5.72),(-6.76,5.72)]:
        s.box(cx-0.17,cx+0.17,cy-0.17,cy+0.17,0.35,6.80,mat='trim')  # cornerboards
        s.box(cx-0.28,cx+0.28,cy-0.28,cy+0.28,6.25,6.80,mat='trim')  # stylized capitals
    # projecting central bay full height under central gable dormer
    s.walls(-0.28,3.52,-7.45,-6.05,0.35,6.55)
    s.roof_hip(-0.28,3.52,-7.45,-6.05,6.55,7.35,1.1,over=0.3)
    s.dormer(1.62,-5.55,'S',7.15,w=1.7,h=1.55,depth=1.6)  # central gable dormer, full scale
    for h0,h1 in [(1.05,3.05),(4.05,6.05)]:
        s.win(((3.52,-7.45),(-0.28,-7.45)),0.5,1.9,h0,h1,'rect')  # paired sash in bay
        for t in [0.16,0.84]:
            s.win(((10.00,-6.05),(-6.76,-6.05)),t,1.7,h0,h1,'rect')  # paired 1/1
            u=10.0-16.76*t; s.box(u-0.95,u+0.95,-6.32,-6.08,h1,h1+0.22,mat='trim')  # hoods
    for t in [0.3,0.7]:
        s.win(((-6.76,-6.05),(-6.76,5.72)),t,1.15,1.05,3.05,'rect')
        s.win(((-6.76,5.72),(10.00,5.72)),t,1.15,1.05,3.05,'rect')
    s.win(((10.00,-6.05),(-6.76,-6.05)),0.30,1.35,0.35,2.95,'door')  # entry w/ sidelight cue
    s.win(((10.00,-6.05),(-6.76,-6.05)),0.30,1.9,2.95,3.45,'rect')  # transom
    # full 1st-story porch: flat roof, dentil cornice, balustrade, Neo-Classical columns
    s.box(-6.76,10.00,-8.85,-6.05,0.30,0.55,mat='trim')
    s.box(-6.95,10.19,-9.05,-6.05,3.50,3.82,mat='trim')  # flat porch roof
    s.brackets(((-6.76,-9.05),(10.00,-9.05)),3.50,n=18)  # dentil cornice
    for u in [-6.4,-3.1,0.2,3.5,6.8,9.7]: s.column(u,-8.70,0.55,3.50,0.19)
    s.rail(((-6.76,-8.90),(10.00,-8.90)),3.82,4.72,n=26)  # roof balustrade, turned balusters
    # semicircular SE porch
    s.cyl(9.2,-8.2,2.3,0.30,0.55,mat='trim',seg=16)
    s.cyl(9.2,-8.2,2.45,3.50,3.82,mat='trim',seg=16)
    for a in [200,240,280,320]:
        import math as _m; s.column(9.2+2.15*_m.cos(_m.radians(a)),-8.2+2.15*_m.sin(_m.radians(a)),0.55,3.50,0.15)
    s.chimney(-6.95,-0.17,0.35,10.35,0.85,mat='accent')  # exterior-end chimneys, corbelled caps
    s.chimney(10.19,-0.17,0.35,10.35,0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/total 9.6 m from Section 7/photos; Overture height 5.10815954208374. Match: score 36.2 at 3.8m margin 16.7",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
