#!/usr/bin/env python3
"""Johnson's Grocery Store (85000885), 301 N. Picacho, Casa Grande.
Evidence: Johnson's Grocery c.1907 adobe commercial, rectangular 1.5-storey gabled roof with basement, corner-oriented modified diagonal entry one pipe column, late L-shaped porch grilled ironwork columns, flat-roofed L addition rear, north facade two openings each paired double-hung, west infilled windows + 3-panel/4-light door, gable-end vents, small high east/west windows.
MATCH: point-in-footprint score 90, 294m2; modelled block inset within footprint with rear flat addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 57.4deg, modelled rect fractions (0.04, 0.96, 0.04, 0.96) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="85000885"; NAME="Johnson's Grocery Store"; GERS="30bf4cf6-9bd2-4697-a909-12a931c1f206"
ANG=57.42; EAVE=4.3; TOTAL=6.6
WALL=[0.92, 0.88, 0.79, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.32, 0.26, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.75125030,32.87668833)
FOOTPRINTS=[{'gersId': '30bf4cf6-9bd2-4697-a909-12a931c1f206', 'version': 1, 'outline': [[-111.7511264, 32.876731], [-111.7512571, 32.8768006], [-111.7513742, 32.8766457], [-111.7512435, 32.876576], [-111.7511264, 32.876731]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000062ca767412f05bc0d731aeb838704040d2d8a89814f05bc07d0e87003b704040b903d08316f05bc0ead621ed3570404049f59d5f14f05bc0b03a72a43370404062ca767412f05bc0d731aeb838704040",-111.75125030,32.87668833)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-10.21, 10.21, -7.22, 7.22)
a=U0+(U1-U0)*0.04; b=U0+(U1-U0)*0.96; c=V0+(V1-V0)*0.04; d=V0+(V1-V0)*0.96
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: block/porch pulled inside footprint, chamfered diagonal
    # corner entry with single pipe column, iron porch columns/grille.
    x0,x1=a+0.8,b-3.0; y0,y1=c+2.6,d-1.6; ch=1.9
    pts=[(x0,y0),(x1,y0),(x1,y1-ch),(x1-ch,y1),(x0,y1)]
    s.prism(pts,0,EAVE,mat='wall')
    s.roof_gable(x0,x1,y0,y1,EAVE,TOTAL,axis='v',over=0.3)
    s.walls(x0,b-0.8,c+0.4,y0,0,3.2)                    # rear flat L addition
    s.box(x0-0.1,b-0.7,c+0.3,y0+0.1,3.05,3.3,mat='roof')
    s.box(x0,b-0.8,y1,d,0,0.22,mat='trim'); s.box(x1,b-0.8,y0,y1,0,0.22,mat='trim')
    front=((x0,y1),(x1-ch,y1))
    for t in (0.28,0.72):
        s.win(front,t-0.065,0.9,1.05,2.95); s.win(front,t+0.065,0.9,1.05,2.95)
    s.win(front,0.5,0.8,5.0,5.9)                        # gable vent
    s.win(((x1-ch,y1),(x1,y1-ch)),0.5,1.15,0.22,2.8,'door')  # diagonal entry
    for t in (0.3,0.7):
        s.win(((x1,y0),(x1,y1-ch)),t,0.8,2.7,3.7)       # small high east windows
        s.win(((x0,y1),(x0,y0)),t,0.8,2.7,3.7)
        s.win(((b-0.8,c+0.4),(x0,c+0.4)),t,1.0,1.05,2.8)
    s.box(x0-0.14,x0-0.02,y0+1.2,y1-1.2,0.9,2.9,mat='trim')  # west infill panel
    s.win(((x0-0.14,y0+1.2),(x0-0.14,y1-1.2)),0.5,1.0,0.22,2.7,'door')
    # L porch inside footprint: flat roofs with fascia, iron columns + grille
    s.box(x0-0.15,b-0.65,y1-0.05,d-0.05,3.0,3.24,mat='roof')
    s.box(x1-0.05,b-0.65,y0-0.1,y1+0.1,3.0,3.24,mat='roof')
    s.box(x0-0.15,b-0.65,d-0.28,d-0.05,2.78,3.02,mat='trim')
    s.box(b-0.88,b-0.65,y0-0.1,y1+0.1,2.78,3.02,mat='trim')
    for u in (x0+0.3,cx-2.2,cx+1.6,b-1.05): s.column(u,d-0.45,0.22,3.0,0.055,mat='accent')
    for v in (y0+0.4,cy,y1-0.5): s.column(b-1.05,v,0.22,3.0,0.055,mat='accent')
    s.column(x1-0.55,y1-0.55,0.22,3.0,0.07,mat='accent')  # single pipe column at diagonal
    s.rail(((x0+0.3,d-0.45),(cx-2.2,d-0.45)),0.25,1.05,n=9)
    s.rail(((b-1.05,y0+0.4),(b-1.05,cy)),0.25,1.05,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.6m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
