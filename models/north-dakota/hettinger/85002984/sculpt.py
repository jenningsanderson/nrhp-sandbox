#!/usr/bin/env python3
"""Hettinger County Courthouse (1934), 336 Pacific St, Mott. Section 7 + Photo 10 viewed: generally rectangular 3 stories + raised basement, light Hebron brick + Kasota limestone, flat roof, windows/spandrels equal width vertical emphasis, projecting 2-story corner bays stepped profile, limestone framing outer window banks + entrance, central window bank/stair shaft front (north), Art Deco/Moderne piers. Match: score 39.1 margin, 0.9m, footprint 21.9x23.7m courthouse block. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="85002984"; NAME='Hettinger County Courthouse'; GERS="9a5c92a4-2495-4043-8c73-c3b87242d1df"
ANG=0; EAVE=15.5; TOTAL=16.3
WALL=[0.74, 0.62, 0.47, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-102.32909717999999,46.37477928)
FOOTPRINTS=[
 {"gersId": "9a5c92a4-2495-4043-8c73-c3b87242d1df", "version": 2, "outline": [[-102.3289858, 46.3748652], [-102.3292673, 46.3748633], [-102.3292642, 46.3746504], [-102.3289828, 46.3746523], [-102.3289858, 46.3748652]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004cf6741a0e9559c04a343795fb2f47401a4927b7129559c03efc4685fb2f474097af26aa129559c077b7578bf42f474094bcdf0d0e9559c083ef479bf42f47404cf6741a0e9559c04a343795fb2f4740",-102.32909717999999,46.37477928)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-2.1),v+(-2.3)),_th)  # stage-5: centred on footprint extent


def massing(s):
    s.walls(-10.5,10.5,-11.4,11.4,0,15.5)
    s.box(-10.7,10.7,-11.6,11.6,15.5,16.3,mat="roof")
    for sx in (-1,1):
        for sy in (-1,1):  # projecting stepped corner bays (stage-5: protrude + step)
            x0,x1=(sx*10.5-0.75,sx*10.5+0.75) if sx>0 else (sx*10.5-0.75,sx*10.5+0.75)
            y0,y1=(sy*11.4-2.6,sy*11.4+0.75)
            s.walls(min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1),0,12.5)
            s.box(min(x0,x1)-0.12,max(x0,x1)+0.12,min(y0,y1)-0.12,max(y0,y1)+0.12,12.5,13.1,mat="trim")
            s.walls(min(x0,x1)+0.35,max(x0,x1)-0.35,min(y0,y1)+0.35,max(y0,y1)-0.35,13.1,14.6)
def identity(s):
    for u in (-8,-5,-2,2,5,8):  # wide window/spandrel strips, segmented per floor
        for h0,h1 in ((3.2,6.4),(7.0,10.2),(10.8,14.6)):
            s.win(((-10.5,11.4),(10.5,11.4)),(u+10.5)/21,2.0,h0,h1)
            s.win(((10.5,-11.4),(-10.5,-11.4)),(10.5-u)/21,2.0,h0,h1)
    for v in (-8,-4,0,4,8):
        for h0,h1 in ((3.2,6.4),(7.0,10.2),(10.8,14.6)):
            s.win(((10.5,-11.4),(10.5,11.4)),(v+11.4)/22.8,2.0,h0,h1)
            s.win(((-10.5,11.4),(-10.5,-11.4)),(11.4-v)/22.8,2.0,h0,h1)
    for h0,h1 in ((4.2,6.4),(7.0,10.2),(10.8,14.6)):  # central stair bank, north front
        s.win(((-10.5,11.4),(10.5,11.4)),0.5,3.0,h0,h1)
    s.win(((-10.5,11.4),(10.5,11.4)),0.5,2.8,0.2,3.6,"door")
    for u in (-8,-4,4,8): s.win(((-10.5,11.4),(10.5,11.4)),(u+10.5)/21,1.4,0.7,2.3)
def finish(s):
    s.band(-10.5,10.5,-11.4,11.4,14.9,15.5,mat="trim",off=0.12)
    s.band(-10.5,10.5,-11.4,11.4,2.55,2.95,mat="trim",off=0.1)
    for h in (6.4,10.2): s.band(-10.5,10.5,-11.4,11.4,h,h+0.55,mat="trim",off=0.07)  # spandrel bands
    for u in (-9.5,-6.5,-3.5,3.5,6.5,9.5): s.box(u-0.32,u+0.32,11.3,11.72,2.9,15.5,mat="trim")  # piers N
    for u in (-9.5,-6.5,-3.5,-1.8,1.8,3.5,6.5,9.5): s.box(u-0.3,u+0.3,-11.72,-11.3,2.9,15.5,mat="trim")
    s.box(-2.5,2.5,11.35,11.85,0,4.35,mat="trim")       # limestone entrance framing
    s.box(-2.9,2.9,11.3,11.95,4.35,4.8,mat="trim")
    s.win(((-10.5,11.85),(10.5,11.85)),0.5,2.4,0.2,3.7,"door")
    s.steps(((-10.5,11.85),(10.5,11.85)),0.5,w=3.8,top=0.6,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.5m from photo (basement+3 tall stories); Overture height 8.81m mean rejected.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
