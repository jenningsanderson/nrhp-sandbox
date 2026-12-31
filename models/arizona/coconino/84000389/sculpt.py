#!/usr/bin/env python3
"""Milligan House (84000389), 323 W. Aspen, Flagstaff.
Evidence: Section 7 + Photos viewed: ca.1904 two-story vernacular Queen Anne brick house; north front with one-story NE arcaded corner porch (dual Romanesque arches, brick corner post), two-story bay windows north and west with tripartite 1/1 windows and shingled gable/hip caps, segmental-arch windows, sandstone sills/belt course, asphalt-shingle gable roof, brick chimneys east/north/southeast/west, one-story ca.1940 south addition.
MATCH: GERS 6e3115ab-1f12-4f92-88cc-a93347983d84 v2 score 38.1 dist 1.9m area 143.9m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 15deg, modelled block 10.0x12.5m centred at (OU,OV)=(1.5,1.25) + 1-story south addition in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000389"; NAME="Milligan House"; GERS="6e3115ab-1f12-4f92-88cc-a93347983d84"
ANG=-15; EAVE=6.6; TOTAL=9.8; W=10.0; D=12.5; OU=1.5; OV=1.25
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.32, 0.27, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.65308892857142,35.19961814285715)
FOOTPRINTS=[
 {'gersId': '6e3115ab-1f12-4f92-88cc-a93347983d84', 'version': 2, 'outline': [[-111.6529906, 35.1996611], [-111.6530847, 35.1996893], [-111.6530991, 35.1996642], [-111.6531202, 35.1996333], [-111.6531324, 35.1995871], [-111.6531447, 35.1995606], [-111.6530508, 35.1995314], [-111.6529906, 35.1996611]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000001be61599cae95bc04664b37e8e9941402601c523cce95bc03a6e426b8f99414003e32a60cce95bc04c97b4988e994140d9d6aab8cce95bc0a6587f958d994140507dd6ebcce95bc00c9af1118c99414091836d1fcde95bc0fa48a5338b9941401b289595cbe95bc036c3b23e8a9941401be61599cae95bc04664b37e8e994140",-111.65308892857142,35.19961814285715)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def panel_walls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.8m panels) vs painter-sort shards on single quads
    for a,b in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
        n=max(1,int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/1.8)+1)
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    # Stage 1: footprint lock + massing
    panel_walls(s,U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.box(U0,U0+3.4,V1-0.2,V1+0.9,0,6.6,mat='wall')
    s.box(U0-0.9,U0+0.2,OV-2.2,OV+1.2,0,6.6,mat='wall')
    # Stage 2: openings on modelled walls
    for _t in (0.08,0.20,0.32):  # north bay tripartite 1/1, both floors, on bay face
        s.win(((U0,V1+0.9),(U0+3.4,V1+0.9)),(_t-0.08)/0.34+0.18,0.72,0.9,2.9,'rect')
        s.win(((U0,V1+0.9),(U0+3.4,V1+0.9)),(_t-0.08)/0.34+0.18,0.72,3.9,5.9,'rect')
    s.win(F,0.55,0.9,0.9,2.9,'rect')
    s.win(F,0.55,0.9,3.9,5.9,'rect')
    for _t in (0.22,0.5,0.78):  # west bay tripartite 1/1, both floors, on bay face
        s.win(((U0-0.9,OV-2.2),(U0-0.9,OV+1.2)),_t,0.72,0.9,2.9,'rect')
        s.win(((U0-0.9,OV-2.2),(U0-0.9,OV+1.2)),_t,0.72,3.9,5.9,'rect')
    s.win(Lf,0.75,0.9,0.9,2.9,'arch')
    s.win(Lf,0.75,0.9,3.9,5.9,'arch')
    s.win(Rt,0.3,0.9,0.9,2.9,'arch')
    s.win(Rt,0.3,0.9,3.9,5.9,'arch')
    s.win(Rt,0.62,1.1,0.2,2.7,'door')
    s.win(Rt,0.62,0.9,3.9,5.9,'rect')
    s.win(Rt,0.85,0.9,0.9,2.9,'arch')
    s.win(Bk,0.3,0.9,0.9,2.9,'rect')
    s.win(Bk,0.5,0.9,0.9,2.9,'rect')
    s.win(Bk,0.7,0.9,0.9,2.9,'rect')
    s.win(Bk,0.3,0.9,3.9,5.9,'rect')
    s.win(Bk,0.5,0.9,3.9,5.9,'rect')
    s.win(Bk,0.7,0.9,3.9,5.9,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.08)
    s.roof_gable(U0,U0+3.4,V1-0.2,V1+0.9,6.6,7.9,axis='v',over=0.25)
    s.roof_hip(U0-0.9,U0+0.2,OV-2.2,OV+1.2,6.6,7.8,0.5,over=0.25)
    # arcaded NE corner porch: brick piers + arched openings on porch walls, flat cap
    s.roof_hip(U1-3.2,U1,V1,V1+1.6,3.3,4.15,0.9,over=0.22)  # arcaded porch cap
    s.box(U1-0.55,U1,V1+1.05,V1+1.6,0,3.3,mat='wall')  # brick corner post
    s.box(U1-3.2,U1-2.75,V1+1.15,V1+1.6,0,3.3,mat='wall')
    s.walls(U1-3.2,U1,V1,V1+1.6,0,3.3,sides='NE')
    s.win(((U1-3.2,V1+1.6),(U1,V1+1.6)),0.28,1.15,0.15,2.85,'arch')
    s.win(((U1-3.2,V1+1.6),(U1,V1+1.6)),0.72,1.15,0.15,2.85,'arch')
    s.win(((U1,V1),(U1,V1+1.6)),0.5,1.15,0.15,2.85,'arch')
    s.chimney(U1-0.7,OV+2.5,7.4,10.3,0.8)
    s.chimney(U1-0.7,V0+0.8,7.2,10.0,0.8)
    s.chimney(U0+0.7,OV-3.5,7.4,10.1,0.8)
    s.chimney(OU+1.2,V1-1.4,7.6,10.2,0.8)  # 4th (north) brick chimney
    # ca.1940 1-story south addition, attached, shed roof, regular panes
    panel_walls(s,U0+0.6,U1-0.4,V0-2.8,V0,0,3.3)
    s.roof_shed_v(U0+0.6,U1-0.4,V0-2.8,V0,3.05,3.55,over=0.2)
    s.win(((U1-0.4,V0-2.8),(U0+0.6,V0-2.8)),0.3,0.9,0.9,2.7,'rect')
    s.win(((U1-0.4,V0-2.8),(U0+0.6,V0-2.8)),0.7,0.9,0.9,2.7,'rect')
    s.steps(F,0.85,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m from documented stories/form + photo proportion; Overture height 4.427803039550781 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
