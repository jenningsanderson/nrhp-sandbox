#!/usr/bin/env python3
"""Woodman Institute (80000317), 182 Central Ave., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
Complex of 3: modelled building is Woodman House (1818, Federal, 3-story brick, hip roof, rectangular lintels/sills, louvered shutters, 6/6 sash 1st/2nd smaller 3rd, five-bay east front central portico Doric columns + turned-spindle balustrade, semi-elliptical fanlight, south one-story Doric porch). Hale House (1813, similar, north), Damme Garrison (c.1675 log, behind under lattice shelter) and later Keefe House are NOT modelled. Photo viewed: 3-story brick Federal house, hip roof, shutters, tall chimneys, side ell.
MATCH: Top candidate d6ab2f5d dist 12.1 m area 185.7 m2 east of Central Ave in institute cluster, L-plan with south ell matching Woodman House south porch; assumptive identity_held (complex: Hale House is northern neighbour 93a099b7, named 'Woodman Institute Museum' footprint 2195ce13 94.5 m north rejected as Keefe/north building, 46f58848 west across Central Ave rejected).
Anchor = footprint ring vertex-mean (-70.8738172,43.1888826), never NRHP point.
Frame: u at 88.8 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000317"; NAME="Woodman Institute"; GERS="d6ab2f5d-d4d0-4000-9898-e7a7fd9c3974"
ANG=88.8; EAVE=9.4; TOTAL=12.4
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.16, 0.18, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-70.8738172,43.1888826)
FOOTPRINTS=[{'gersId': 'd6ab2f5d-d4d0-4000-9898-e7a7fd9c3974', 'version': 2, 'outline': [[-70.873798, 43.188868], [-70.873739, 43.188867], [-70.8737364, 43.188955], [-70.8739133, 43.1889578], [-70.8739172, 43.1888249], [-70.8737993, 43.188823], [-70.873798, 43.188868]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000da53724eecb751c066a19dd32c984540588ffb56ebb751c096253acb2c984540c9d4134cebb751c035b56cad2f98454086c20c32eeb751c07ca9e9c42f9845405c5a6842eeb751c0d215116a2b9845402231e653ecb751c0c6dd205a2b984540da53724eecb751c066a19dd32c984540",-70.8738172,43.1888826)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD, complex/identity assumptive): identity among
    # Hale/Woodman/Keefe cannot be settled in geometry and the other
    # complex buildings are NOT invented as context mass. Honest geometry
    # fixes instead: louvered shutters (prominent in photo, were missing),
    # semi-elliptical fanlight, 4-column portico, south porch detail.
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.5,8.1,-6.3,5.5,0,EAVE)
    s.roof_hip(-2.5,8.1,-6.3,5.5,EAVE,11.1,3.0,over=0.4)
    s.walls(-6.6,-2.5,-1.6,5.5,0,3.6)
    s.roof_hip(-6.6,-2.5,-1.6,5.5,3.6,4.9,1.4,over=0.3)
    F=((8.1,-6.3),(-2.5,-6.3)); Bk=((-2.5,5.5),(8.1,5.5)); N=((8.1,5.5),(8.1,-6.3)); S=((-2.5,-6.3),(-2.5,5.5))
    for u in (-1.2,0.9,4.7,6.8):
        s.win(F,(8.1-u)/10.6,0.9,1.2,3.4); s.win(F,(8.1-u)/10.6,0.9,4.4,6.6)
    for u in (-1.2,0.9,2.8,4.7,6.8): s.win(F,(8.1-u)/10.6,0.85,7.5,8.8)
    s.win(F,(8.1-2.8)/10.6,1.2,0.6,3.5,'arch')
    s.win(F,(8.1-2.8)/10.6,1.1,3.55,4.15,'disc')  # semi-elliptical fanlight
    for seg in (N,S):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,0.9,1.2,3.4); s.win(seg,t,0.9,4.4,6.6); s.win(seg,t,0.85,7.5,8.8)
    for t in (0.2,0.45,0.7,0.9):
        s.win(Bk,t,0.9,1.2,3.4); s.win(Bk,t,0.9,4.4,6.6)
    # louvered shutters flanking front windows (all three storeys)
    for u in (-1.2,0.9,4.7,6.8):
        for du in (-0.68,0.68):
            s.box(u+du-0.2,u+du+0.2,-6.45,-6.3,1.2,3.4,mat='accent')
            s.box(u+du-0.2,u+du+0.2,-6.45,-6.3,4.4,6.6,mat='accent')
    for u in (-1.2,0.9,2.8,4.7,6.8):
        for du in (-0.65,0.65):
            s.box(u+du-0.18,u+du+0.18,-6.45,-6.3,7.5,8.8,mat='accent')
    # shutters on side elevations (window v centres -3.35, 0.19, 3.73)
    for uu in (8.1,-2.5):
        sgn=1 if uu>0 else -1
        for v in (-3.35,0.19,3.73):
            for dv in (-0.68,0.68):
                s.box(min(uu,uu+sgn*0.15),max(uu,uu+sgn*0.15),v+dv-0.2,v+dv+0.2,1.2,3.4,mat='accent')
                s.box(min(uu,uu+sgn*0.15),max(uu,uu+sgn*0.15),v+dv-0.2,v+dv+0.2,4.4,6.6,mat='accent')
    # central portico: Doric columns (4) + turned-spindle balustrade above
    s.box(1.5,4.1,-7.6,-6.3,3.85,4.12,mat='trim')
    for uu in (1.75,2.45,3.15,3.85): s.column(uu,-7.35,0.6,3.85,0.13)
    s.rail(((1.6,-7.45),(4.0,-7.45)),4.12,4.75,n=8)
    s.steps(F,(8.1-2.8)/10.6,w=2.0,top=0.6,n=3)
    # south one-storey Doric porch/ell: columns + regular windows
    for vv in (-0.8,1.9,4.6): s.column(-6.35,vv,0,3.6,0.12)
    for t in (0.25,0.55,0.85): s.win(((-6.6,5.5),(-6.6,-1.6)),t,0.9,1.0,2.9)
    s.chimney(6.8,-0.4,10.2,TOTAL,w=0.95); s.chimney(-0.8,-0.4,10.2,TOTAL,w=0.95)
    s.band(-2.5,8.1,-6.3,5.5,0,0.6,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/roof 11.1m, total 12.4m incl. chimneys; from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
