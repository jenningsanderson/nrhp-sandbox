#!/usr/bin/env python3
"""Presbyterian Church Parsonage (86000911), 15 E. Cherry, Flagstaff.
Evidence: Text not digitized; Photos PDF = inventory form + photo viewed: Presbyterian Church Parsonage 1893, Queen Anne, 2 stories, 60x40 ft, wood/clapboard, stone foundation, gable roof asphalt shingles, box cornice, 1/1 double-hung wood + casement/fixed windows, recessed/offset entry, pedimented hip-roof porch with wood posts, flat-roof south addition post-historic. Photo: two-story clapboard house, front gable dormer-like cross gable, wide porch.
MATCH: GERS 869bba8a-08fa-4c4d-88e2-ef2dbe058939 v2 score 29.6 dist 10.4m area 260.5m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 180deg, modelled block 18.0x12.2m (documented 60x40ft) centred at (OU,OV)=(-0.5,-0.5) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000911"; NAME="Presbyterian Church Parsonage"; GERS="869bba8a-08fa-4c4d-88e2-ef2dbe058939"
ANG=-180; EAVE=6.4; TOTAL=9.6; W=18.0; D=12.2; OU=-0.5; OV=-0.5
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.6473037625,35.1999065375)
FOOTPRINTS=[
 {'gersId': '869bba8a-08fa-4c4d-88e2-ef2dbe058939', 'version': 2, 'outline': [[-111.6474077, 35.1998768], [-111.6473637, 35.1998649], [-111.6473484, 35.1999025], [-111.6472918, 35.1998872], [-111.6472975, 35.1998731], [-111.6472118, 35.1998498], [-111.6471614, 35.1999737], [-111.6473478, 35.2000243], [-111.6474077, 35.1998768]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006eabb4206fe95bc0549d1f9095994140860728686ee95bc0258f4c2c959941408cc7fb276ee95bc0bff1b5679699414004fe953a6de95bc0cb715de79599414015527e526de95bc0d1ec15719599414075a50aeb6be95bc05b8ea1ad94994140f30ea6176be95bc0b2c7fabc98994140ce8877256ee95bc0e17371659a9941406eabb4206fe95bc0549d1f9095994140",-111.6473037625,35.1999065375)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings on modelled walls
    s.win(F,0.62,1.25,0.3,2.8,'door')
    s.win(F,0.18,1.15,0.95,2.95,'rect')
    s.win(F,0.4,1.15,0.95,2.95,'rect')
    s.win(F,0.85,1.15,0.95,2.95,'rect')
    s.win(F,0.18,1.05,3.9,5.9,'rect')
    s.win(F,0.4,1.05,3.9,5.9,'rect')
    s.win(F,0.62,1.05,3.9,5.9,'rect')
    s.win(F,0.85,1.05,3.9,5.9,'rect')
    s.win(Lf,0.3,1.05,0.95,2.95,'rect')
    s.win(Lf,0.65,1.05,0.95,2.95,'rect')
    s.win(Lf,0.3,1.05,3.9,5.9,'rect')
    s.win(Lf,0.65,1.05,3.9,5.9,'rect')
    s.win(Rt,0.3,1.05,0.95,2.95,'rect')
    s.win(Rt,0.65,1.05,0.95,2.95,'rect')
    s.win(Rt,0.3,1.05,3.9,5.9,'rect')
    s.win(Rt,0.65,1.05,3.9,5.9,'rect')
    s.win(Bk,0.3,1.05,0.95,2.95,'rect')
    s.win(Bk,0.6,1.15,0.3,2.7,'door')
    s.win(Bk,0.3,1.05,3.9,5.9,'rect')
    s.win(Bk,0.7,1.05,3.9,5.9,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,6.15,6.4,mat='trim',off=0.09)
    # pedimented hip porch attached to front
    s.box(OU-5.5,OU+5.5,V1,V1+2.4,0,0.4,mat='trim')
    s.roof_hip(OU-5.5,OU+5.5,V1,V1+2.5,3.6,4.7,2.0,over=0.25)
    s.roof_gable(OU-2.2,OU+2.2,V1+0.4,V1+2.6,4.15,5.35,axis='v',over=0.2)
    for du in (-5.2,-1.8,1.8,5.2):
        s.column(OU+du,V1+2.25,0.4,3.6,0.1)
    s.rail(((OU-5.5,V1+2.25),(OU+5.5,V1+2.25)),0.4,1.2,n=12)
    s.steps(((OU-5.5,V1+2.4),(OU+5.5,V1+2.4)),0.62,w=2.0,top=0.5,n=3)
    # front cross-gable bay projecting through eave (not a dormer)
    s.box(OU-2.6,OU+0.4,V1-1.9,V1+0.7,3.55,6.4,mat='wall')
    s.roof_gable(OU-2.6,OU+0.4,V1-1.9,V1+0.7,6.4,8.05,axis='v',over=0.22)
    s.win(((OU-2.6,V1+0.7),(OU+0.4,V1+0.7)),0.5,1.05,4.35,6.05,'rect')
    # flat-roof south addition, attached at rear
    panel_walls(s,OU+1.0,U1-0.6,V0-2.5,V0,0,3.2)
    s.box(OU+1.0,U1-0.6,V0-2.5,V0,3.2,3.42,mat='roof')
    s.win(((U1-0.6,V0-2.5),(OU+1.0,V0-2.5)),0.35,1.0,0.95,2.7,'rect')
    s.win(((U1-0.6,V0-2.5),(OU+1.0,V0-2.5)),0.72,1.0,0.95,2.7,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from documented stories/form + photo proportion; Overture height 5.936395645141602 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
