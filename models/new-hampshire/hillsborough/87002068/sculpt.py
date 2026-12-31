#!/usr/bin/env python3
"""Straw, William Parker, House (87002068), 282 N. River Rd., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1923 William Parker Straw House, Tudor Revival, 2.5-story red brick, laterally extended plan in 3 cubic volumes with smaller garage/garden-porch end volumes, steep grey slate hip roof, 4 tall rectangular brick chimneys, projecting eaves/copper gutters, stucco + half-timber gable dormers and entry pavilion, leaded casements + irregular 6/6 sash, belt course at first-story window heads, east facade to N River Rd with entry hidden under porte cochere on brick piers with copper roof. Photo 1 east facade (tree-obscured) viewed.
MATCH: Chosen 95ad7f6f 381.4m2 dist8.1m score31.9, long N-S laterally-extended outline with east porte-cochere projection (u -1.3..3.1, v to -9.3), 2 floors/hipped in Overture; rejected 4d0f96d0 737.1m2 dist13m (oversize, other named occupant). Assumptive nearest <=25m, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 97.7deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002068"; NAME="Straw, William Parker, House"; GERS="95ad7f6f-5ca1-4a58-9d1a-e24e3c11bd41"
ANG=97.7; EAVE=6.4; TOTAL=9.6
WALL=[0.5, 0.24, 0.19, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.75, 0.7, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-71.46875383888889,43.007515644444446)
FOOTPRINTS=[
 {'gersId': '95ad7f6f-5ca1-4a58-9d1a-e24e3c11bd41', 'version': 2, 'outline': [[-71.46875, 43.0077281], [-71.4688603, 43.0077173], [-71.4688266, 43.0075335], [-71.4688571, 43.0075305], [-71.4688492, 43.0074872], [-71.4688284, 43.0074893], [-71.4688031, 43.0073516], [-71.4687483, 43.007357], [-71.468759, 43.0074153], [-71.4687314, 43.007418], [-71.4687371, 43.0074488], [-71.4686853, 43.0074539], [-71.4686956, 43.0075101], [-71.4686381, 43.0075157], [-71.4686452, 43.0075544], [-71.4687071, 43.0075483], [-71.4687188, 43.0076118], [-71.4687285, 43.0076108], [-71.46875, 43.0077281]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000000000000000de51c04f61003cfd80454023b9a1ce01de51c0858e67e1fc804540ac9f484101de51c0ed0f94dbf6804540d5bf35c101de51c07c9c69c2f68045405e3013a001de51c0be912f57f5804540e85bd54801de51c0f448cd68f5804540dcb0b7de00de51c061c9b0e5f08045408fa3def8ffdd51c0c632fd12f18045402aadbf2500de51c0b97e0bfcf2804540ee66fcb1ffdd51c06cb3b112f380454000bbe4c9ffdd51c07d321015f48045406ce7a0f0fedd51c0245dd83ff4804540dd71d41bffdd51c0e1f14817f6804540374aa82afedd51c070da4246f68045405adb6f48fedd51c06f78e68af7804540cb79104cffdd51c0f9d1ba57f78045404e41237dffdd51c02708686cf9804540008dd2a5ffdd51c0578c0464f98045400000000000de51c04f61003cfd804540",-71.46875383888889,43.007515644444446)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # u north along facade, east front at -v; stage 5: three cubic volumes
    # made legible by stepped eaves/ridges + smaller garage/garden end volume
    s.walls(-7.5,1.2,-4.6,6.4,0,6.4); s.roof_hip(-7.5,1.2,-4.6,6.4,6.4,9.6,3.6,over=0.45)
    s.walls(1.2,10.2,-4.3,6.1,0,6.1); s.roof_hip(1.2,10.2,-4.3,6.1,6.1,9.1,3.6,over=0.45)
    s.box(1.05,1.35,-4.65,6.45,0,6.4,mat='wall')  # brick pier marking volume break
    s.walls(10.2,23.2,-3.5,5.6,0,6.0); s.roof_hip(10.2,23.2,-3.5,5.6,6.0,9.0,3.8,over=0.45)
    s.walls(-12.5,-7.5,-1.5,6.4,0,5.2); s.roof_hip(-12.5,-7.5,-1.5,6.4,5.2,7.4,2.6,over=0.4)  # garden-porch end volume
    s.walls(-17.4,-7.5,1.9,6.4,0,4.6); s.roof_hip(-17.4,-7.5,1.9,6.4,4.6,6.6,2.0,over=0.4)  # garage/garden end
    s.walls(-2.1,2.8,6.4,8.1,0,4.2); s.roof_shed_v(-2.1,2.8,6.4,8.1,4.6,4.0,over=0.2)  # rear service wing

    F=((-7.5,-4.6),(1.2,-4.6))  # east facade, first cubic volume
    # stage 5: irregular documented rhythm -- paired leaded casements low,
    # taller irregular 6/6 sash above, no regular grid
    for u in (-6.4,-5.5): s.win(F,(u+7.5)/8.7,0.72,1.05,3.35)  # leaded pair
    s.win(F,(-3.4+7.5)/8.7,1.05,0.95,3.45)
    s.win(F,(-6.0+7.5)/8.7,1.15,4.15,5.95); s.win(F,(-3.5+7.5)/8.7,0.9,4.35,5.8)
    F2=((1.2,-4.3),(10.2,-4.3))  # east facade, second cubic volume (recessed)
    for u in (5.0,5.9): s.win(F2,(u-1.2)/9.0,0.72,1.0,3.3)  # leaded pair
    s.win(F2,(8.3-1.2)/9.0,1.1,0.95,3.4)
    s.win(F2,(5.45-1.2)/9.0,1.2,4.1,5.75); s.win(F2,(8.3-1.2)/9.0,0.95,4.3,5.65)
    G=((10.2,-3.5),(23.2,-3.5))  # third cubic volume
    for u,w,h1 in ((12.6,1.35,3.35),(15.9,0.95,3.15),(19.4,1.45,3.4),(22.1,0.9,3.1)):
        s.win(G,(u-10.2)/13.0,w,1.0,h1)
    for u,w in ((12.6,1.1),(16.2,0.85),(19.4,1.2),(22.1,0.85)):
        s.win(G,(u-10.2)/13.0,w,4.15,5.7)
    for seg in (((23.2,-3.5),(23.2,5.6)),((-17.4,6.4),(-17.4,1.9))):
        for t in (0.3,0.7): s.win(seg,t,1.1,1.1,3.2); s.win(seg,t,1.0,4.0,5.5)
    for t in (0.2,0.45,0.7,0.9):
        s.win(((23.2,5.6),(-7.5,6.4)),t,1.15,1.1,3.3); s.win(((23.2,5.6),(-7.5,6.4)),t,1.05,4.2,5.8)

    s.band(-7.5,10.2,-4.6,6.4,3.45,3.75,mat='accent',off=0.08)  # stretcher belt course
    s.band(10.2,23.2,-3.5,5.6,3.4,3.68,mat='accent',off=0.08)
    # porte cochere east, brick piers + copper hip roof, inside footprint projection
    s.box(-1.3,3.1,-9.3,-4.6,3.55,3.8,mat='accent')
    s.roof_hip(-1.3,3.1,-9.3,-4.6,3.8,4.9,1.6,over=0.15)
    for u in (-1.0,2.8):
        for v in (-9.0,-5.0): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,3.55,mat='wall')
    # stage 5: stucco + half-timber entry pavilion projecting under the
    # porte cochere around the door, dark timber strips on light stucco
    s.walls(-0.7,1.9,-5.5,-4.55,0,3.55,mat='trim')
    s.roof_gable(-0.7,1.9,-5.5,-4.4,3.55,4.35,axis='v',over=0.15)
    s.win(((-0.7,-5.5),(1.9,-5.5)),0.5,1.25,0.25,2.95,'door')
    for u in (-0.55,0.6,1.75): s.box(u-0.07,u+0.07,-5.58,-5.46,0,3.55,mat='roof')
    s.box(-0.7,1.9,-5.58,-5.46,3.18,3.38,mat='roof')
    for u,v,hb in ((-5.0,-4.0,6.1),(6.5,-3.7,5.8),(16.5,-2.9,5.7)):
        s.dormer(u,v,'S',hb,w=1.7,h=1.7,depth=1.6)  # gable dormers
        # stucco/half-timber dormer face: light panel + dark timber cross
        s.box(u-0.8,u+0.8,v-0.09,v-0.02,hb+0.05,hb+1.65,mat='trim')
        s.box(u-0.07,u+0.07,v-0.13,v-0.05,hb+0.05,hb+1.65,mat='roof')
        s.box(u-0.8,u+0.8,v-0.13,v-0.05,hb+1.45,hb+1.62,mat='roof')
        s.win(((u-0.85,v-0.06),(u+0.85,v-0.06)),0.5,0.72,hb+0.3,hb+1.35)  # leaded casement
    for u,v in ((-6.5,2.0),(2.0,3.5),(9.0,1.5),(19.0,2.5)):
        s.chimney(u,v,8.2,10.6,0.95,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m ridge (chimneys 10.6m), 2.5-story steep slate hip from photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
