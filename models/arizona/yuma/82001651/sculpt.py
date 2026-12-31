#!/usr/bin/env python3
"""Pancrazi House (82001651), 432 S. Madison Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. 1905 one-and-a-half-story brick cottage, rectangular 55x25ft, pitched shingled gable extending across entire front width, shed roof below over porch on five turned columns, two-story rear addition c.1925 with sleeping porch, brick garage at rear (not modelled). Photo: front facade from east, shingled gable with small window.
MATCH: score>=34 nearest; footprint includes rear addition zone, modelled as lower rear mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.3m at -90.1deg, v depth 16.1m, front facade at +v (front E). Modelled main mass u -5.0..4.9, v 0.2..8.8; openings are on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001651"; NAME="Pancrazi House"; GERS="f5c7748f-9344-4c3c-ab26-af0941ba7e6e"
ANG=-90.12; EAVE=3.7; TOTAL=6.3; W=10.28; D=16.09
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-114.61977165,32.71988829)
U0,U1,V0,V1=-4.95,4.91,0.23,8.76  # modelled main mass
FOOTPRINTS=[
 {'gersId': 'f5c7748f-9344-4c3c-ab26-af0941ba7e6e', 'version': 2, 'outline': [[-114.6197876, 32.719935], [-114.6198464, 32.7199339], [-114.6198446, 32.7198421], [-114.6197785, 32.7198423], [-114.6197789, 32.7198463], [-114.6196748, 32.7198451], [-114.6196752, 32.7199307], [-114.6197872, 32.7199309], [-114.6197876, 32.719935]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d81d9c99aaa75cc0751f80d4265c4040c6223c90aba75cc010e445cb265c40408a66af88aba75cc059e432c9235c4040e4107173aaa75cc08363e0ca235c40400e901e75aaa75cc0c4526eec235c4040f1097ec0a8a75cc0ca575de2235c40401b892bc2a8a75cc075f16db0265c4040af9eee97aaa75cc09f701bb2265c4040d81d9c99aaa75cc0751f80d4265c4040",-114.61977165,32.71988829)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.95,4.91,0.23,8.76,0,3.7)  # mass 0
    s.roof_gable(-4.95,4.91,0.23,8.76,3.7,6.3,axis='v',over=0.32)
    s.walls(-3.62,3.58,-6.69,0.23,0,5.2)  # mass 1
    s.roof_gable(-3.62,3.58,-6.69,0.23,5.2,6.0,axis='u',over=0.32)
    s.win(((-4.95,8.76),(4.91,8.76)),0.2,1.0,0.9,2.9,'rect')
    s.win(((-4.95,8.76),(4.91,8.76)),0.8,1.0,0.9,2.9,'rect')
    s.win(((-4.95,8.76),(4.91,8.76)),0.5,1.1,0.15,2.8,'door')
    s.win(((-4.95,8.76),(4.91,8.76)),0.5,0.8,4.3,5.3,'rect')
    s.win(((-4.95,0.23),(-4.95,8.76)),0.5,0.9,1.0,2.8,'rect')
    s.win(((4.91,8.76),(4.91,0.23)),0.5,0.9,1.0,2.8,'rect')
    s.win(((3.58,-6.69),(-3.62,-6.69)),0.3,0.9,3.4,4.9,'rect')
    s.win(((3.58,-6.69),(-3.62,-6.69)),0.7,0.9,3.4,4.9,'rect')
    s.win(((-3.62,-6.69),(-3.62,0.23)),0.5,0.9,1.0,2.6,'rect')
    s.win(((3.58,0.23),(3.58,-6.69)),0.5,0.9,1.0,2.6,'rect')
    s.roof_shed_v(U0-0.2,U1+0.2,V1,V1+1.7,3.05,3.55)  # porch shed roof below gable
    [s.column(U0+(U1-U0)*t,V1+1.5,0,3.05,0.08) for t in (0.06,0.28,0.5,0.72,0.94)]  # five turned columns
    s.chimney(U1-0.7,V0+0.8,4.6,6.9,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.3m from nomination form, story count and photo proportion; Overture height 6.047738075256348 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
