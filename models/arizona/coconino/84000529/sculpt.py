#!/usr/bin/env python3
"""Ashurst House (84000529), 417-421 W. Aspen Ave., Flagstaff.
Evidence: Section 7 + Photos viewed: 1897 1.5-story vernacular Queen Anne brick cottage ca.54x30 ft, full-width north veranda (three-bay, turned posts, wrought-iron railings), central stained-glass doorway with transom flanked by tall paired 1/1 segmental-arch windows, dogtooth corbelling, boxed cornice, pyramidal hip roof (asbestos shingles) with central gabled dormer + offset pedimented gable end (imbricated shingles, 1/1 windows), corbelled brick chimney at hip apex + secondary west chimney, raised painted-brick water table. Stanfill Cottage to rear is separate candidate, not modelled.
MATCH: GERS 4a44dcae-87f5-47a9-aea3-74af490e2546 v2 score 61.2 dist 3.8m area 142.9m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 15deg, modelled block 9.5x16.0m centred at (OU,OV)=(-0.5,0.5) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000529"; NAME="Ashurst House"; GERS="4a44dcae-87f5-47a9-aea3-74af490e2546"
ANG=-15; EAVE=4.4; TOTAL=8.6; W=9.5; D=16.0; OU=-0.5; OV=0.5
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.6541252,35.199899200000004)
FOOTPRINTS=[
 {'gersId': '4a44dcae-87f5-47a9-aea3-74af490e2546', 'version': 2, 'outline': [[-111.6540822, 35.1998854], [-111.6540422, 35.1999762], [-111.6541412, 35.200006], [-111.6542082, 35.1998524], [-111.6541682, 35.1998406], [-111.6541522, 35.1998777], [-111.6541082, 35.1998647], [-111.6540992, 35.1998906], [-111.6540822, 35.1998854]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005479967bdce95bc054f943d8959941400dcdd0d3dbe95bc03b7df3d198994140d63d0d73dde95bc07c80eecb999941409af1118cdee95bc0780371c39499414053454ce4dde95bc0deb4746094994140d06630a1dde95bc09059ac9795994140e8c2a3e8dce95bc0fb0f9f2a95994140bf15e4c2dce95bc090e3e203969941405479967bdce95bc054f943d895994140",-111.6541252,35.199899200000004)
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
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(W,D)*0.32,over=0.4)
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.3,0.35,2.9,'door')
    for _t in (0.12,0.25,0.75,0.88):  # tall paired segmental-arch 1/1 flanking entry
        s.win(F,_t,0.74,0.9,3.2,'arch')
    s.win(F,0.5,0.95,2.98,3.62,'arch')  # stained-glass transom over central door
    s.win(Lf,0.18,0.95,0.9,3.1,'arch')
    s.win(Lf,0.42,0.95,0.9,3.1,'arch')
    s.win(Lf,0.66,0.95,0.9,3.1,'arch')
    s.win(Lf,0.88,0.95,0.9,3.1,'arch')
    s.win(Rt,0.25,0.95,0.9,3.1,'arch')
    s.win(Bk,0.35,1.1,0.35,2.7,'door')
    s.win(Bk,0.7,0.95,0.9,3.0,'arch')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,3.95,4.25,mat='trim',off=0.09)
    s.brackets(F,4.32,n=14)  # dogtooth corbelling course, front
    s.brackets(Lf,4.32,n=18)
    s.band(U0,U1,V0,V1,0.25,0.6,mat='trim',off=0.07)
    # full-width veranda attached to front wall
    s.box(U0,U1,V1,V1+2.2,0,0.35,mat='trim')
    s.roof_shed_v(U0,U1,V1,V1+2.3,3.75,3.35,over=0.25)
    for t in (0.03,0.36,0.64,0.97):
        s.column(U0+(U1-U0)*t,V1+2.05,0.35,3.35,0.09)
    s.rail(((U0,V1+2.05),(U1,V1+2.05)),0.35,1.15,n=14)
    s.steps(((U0,V1+2.2),(U1,V1+2.2)),0.5,w=2.0,top=0.45,n=3)
    s.dormer(OU-1.9,V1-1.6,'N',5.4,w=1.9,h=1.8,depth=2.3)  # central gabled dormer
    # offset pedimented gable END (not a dormer): shingled projecting gable bay
    s.box(OU+1.5,OU+4.1,V1-2.7,V1-0.1,4.35,6.25,mat='roof')
    s.roof_gable(OU+1.5,OU+4.1,V1-2.7,V1-0.1,6.25,7.45,axis='v',over=0.22,gable='roof')
    s.win(((OU+1.5,V1-0.1),(OU+4.1,V1-0.1)),0.5,0.95,4.75,6.05,'rect')
    s.chimney(OU,OV+0.5,7.6,9.6,0.85)
    s.chimney(U0+0.6,OV-3.0,5.8,8.2,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.6m from documented stories/form + photo proportion; Overture height 4.993893623352051 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
