#!/usr/bin/env python3
"""Sawyer--Medlicott House (91001757), Jct. of Bradford and River Rds., Piermont.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). c.1820 2.5-story brick main block facing east, common bond, granite foundation, gable roof metal/asphalt, four tall interior brick chimneys, moulded eaves/cornice returns, 6/6 sash soapstone lintels louvered blinds, five-bay east facade centered Federal doorway granite steps sidelights elliptical fanlight fluted pilasters, north/south 4-bay with 6/3 attic sash, rear irregular; attached clapboard ell west (angled junction, 12/8 sash, door), garage west of ell 3 modern doors north, 1982 stable + older shed at right angles NW, gable asphalt roofs. Photo north/rear view viewed (brick main right, white ell left).
MATCH: Confident: score37.4 dist2.6m, 520.2m2 ML outline 53m E-W = main+ell+garage+stable/shed connected complex as nominated; modelled as series within outline. Others 105m+ rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001757"; NAME="Sawyer--Medlicott House"; GERS="5836f641-606a-42e4-aca6-238e87b54459"
ANG=0.0; EAVE=7.0; TOTAL=10.2
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.13, 0.13, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-72.105459675,43.97780826666667)
FOOTPRINTS=[
 {'gersId': '5836f641-606a-42e4-aca6-238e87b54459', 'version': 4, 'outline': [[-72.1053307, 43.9778962], [-72.1053223, 43.9778273], [-72.1057348, 43.9778011], [-72.1057428, 43.9778662], [-72.1058237, 43.9778611], [-72.1058077, 43.9777308], [-72.1053952, 43.977757], [-72.1053942, 43.9777494], [-72.1053171, 43.9777543], [-72.1053189, 43.9777696], [-72.1051566, 43.9777799], [-72.1051721, 43.9779063], [-72.1053307, 43.9778962]]},
]
E=((23.0,-4.5),(23.0,9.0)); N=((8.0,9.0),(23.0,9.0)); S=((23.0,-4.5),(8.0,-4.5))
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f2f0f9bcbd0652c0fcf0e2b32bfd45408782be99bd0652c06851e97129fd45402403e55bc40652c0153f219628fd454066f2727dc40652c0916e3ab82afd454012a9c4d0c50652c0ea43728d2afd45408fcaa88dc50652c05e25694826fd4540f24982cbbe0652c0b037312427fd45400a8c50c7be0652c0815770e426fd4540690def83bd0652c0fe028b0d27fd4540a5c97b8bbd0652c0f282e38d27fd4540597dbfe2ba0652c0d4974ae427fd4540e87cc223bb0652c0b4869c082cfd4540f2f0f9bcbd0652c0fcf0e2b32bfd4540",-72.105459675,43.97780826666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(8.0,23.0,-4.5,9.0,0,EAVE)
    s.roof_gable(8.0,23.0,-4.5,9.0,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-13.0,8.0,-4.0,5.5,0,4.3,mat='trim')
    s.roof_gable(-13.0,8.0,-4.0,5.5,4.3,6.4,axis='u',over=0.35)
    s.walls(-21.0,-13.0,-5.0,6.0,0,3.7,mat='trim')
    s.roof_gable(-21.0,-13.0,-5.0,6.0,3.7,5.7,axis='u',over=0.3)
    s.walls(-28.5,-21.0,-7.0,6.0,0,3.9,mat='trim')
    s.roof_gable(-28.5,-21.0,-7.0,6.0,3.9,6.1,axis='v',over=0.3)
    for i,v in enumerate((-3.2,-0.2,2.25,4.7,7.7)):
        if i==2: s.win(E,(v+4.5)/13.5,1.25,0.3,2.9,'arch')
        else: s.win(E,(v+4.5)/13.5,1.0,1.0,3.1)
        s.win(E,(v+4.5)/13.5,1.0,4.1,6.3)
    for u in (10.5,14.0,17.5,21.0):
        s.win(N,(u-8.0)/15.0,1.0,1.0,3.1); s.win(N,(u-8.0)/15.0,1.0,4.1,6.3)
        s.win(S,(23.0-u)/15.0,1.0,1.0,3.1); s.win(S,(23.0-u)/15.0,1.0,4.1,6.3)
    for u in (-10,-6,-2,2,5.5):
        s.win(((-13.0,5.5),(8.0,5.5)),(u+13.0)/21.0,0.95,1.1,3.2)
        s.win(((8.0,-4.0),(-13.0,-4.0)),(8.0-u)/21.0,0.95,1.1,3.2)
    s.win(((-13.0,5.5),(8.0,5.5)),0.62,1.05,0.2,2.6,'door')
    for u in (-19.5,-17.0,-14.5): s.win(((-21.0,6.0),(-13.0,6.0)),(u+21.0)/8.0,2.0,0.1,2.7,'door')
    s.win(((-28.5,6.0),(-21.0,6.0)),0.5,1.6,0.2,2.8,'door')
    s.band(8.0,23.0,-4.5,9.0,0,0.55,mat='trim',off=0.06)
    for u,v in ((11.5,-1.5),(11.5,6.0),(19.5,-1.5),(19.5,6.0)): s.chimney(u,v,7.5,11.0,w=0.95,mat='wall')
    s.chimney(-2.0,0.8,5.0,7.6,w=0.85,mat='wall')
    for v in (-3.2,-0.2,4.7,7.7):
        s.box(23.02,23.1,v-0.85,v-0.55,1.0,3.1,mat='accent')
        s.box(23.02,23.1,v+0.55,v+0.85,1.0,3.1,mat='accent')
    s.steps(E,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.0m/ridge 10.2m 2.5 stories; ell/garage/shed lower per text+photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
