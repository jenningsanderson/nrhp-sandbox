#!/usr/bin/env python3
"""Prochnow House (86000898), 304 S. Elden, Flagstaff.
Evidence: Text not digitized; Photos PDF = Arizona inventory form + photo viewed: Prochnow House ca.1898, Neo-Colonial, 1 story, 50x50 ft, wood/clapboard, stone foundation, hip roof with Queen Anne octagonal turret (asphalt shingles), box cornice, 1/1 double-hung wood windows, recessed central wood entry, recessed hip-roof porch with wood posts and low wall, corbelled ornament. Photo: octagonal turret at right/front corner with conical cap, wide eaves.
MATCH: GERS 6be73c95-cd30-451b-afc0-f675b4106e70 v2 score 35.0 dist 5.0m area 289.7m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 90deg, modelled block 15.2x15.2m (documented 50x50ft) centred at (OU,OV)=(0.0,-0.5) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000898"; NAME="Prochnow House"; GERS="6be73c95-cd30-451b-afc0-f675b4106e70"
ANG=-90; EAVE=4.2; TOTAL=8.6; W=15.2; D=15.2; OU=0.0; OV=-0.5
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.64554534999999,35.1923124)
FOOTPRINTS=[
 {'gersId': '6be73c95-cd30-451b-afc0-f675b4106e70', 'version': 2, 'outline': [[-111.6456476, 35.1922411], [-111.6454377, 35.1922466], [-111.6454431, 35.1923837], [-111.645653, 35.1923782], [-111.6456476, 35.1922411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006baf4f4a52e95bc039b93a5b9b984140c046edd94ee95bc033e25d899b984140727b93f04ee95bc049e47107a09841401de4f56052e95bc04fbb4ed99f9841406baf4f4a52e95bc039b93a5b9b984140",-111.64554534999999,35.1923124)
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
    s.cyl(U1-0.9,V1-0.9,2.3,0,5.0,mat='wall',seg=8)  # octagonal turret proud of corner/eave
    s.cone(U1-0.9,V1-0.9,2.78,5.0,8.6,seg=8)
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.25,0.25,2.7,'door')
    s.win(F,0.2,1.1,0.95,2.8,'rect')
    s.win(Lf,0.25,1.0,0.95,2.8,'rect')
    s.win(Lf,0.55,1.0,0.95,2.8,'rect')
    s.win(Lf,0.85,1.0,0.95,2.8,'rect')
    s.win(Rt,0.3,1.0,0.95,2.8,'rect')
    s.win(Rt,0.65,1.0,0.95,2.8,'rect')
    s.win(Bk,0.3,1.0,0.95,2.8,'rect')
    s.win(Bk,0.6,1.1,0.25,2.6,'door')
    s.win(Bk,0.85,1.0,0.95,2.8,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,3.95,4.2,mat='trim',off=0.1)
    # recessed hip-roof porch attached across front centre
    s.box(OU-4.5,OU+4.5,V1,V1+2.0,0,0.4,mat='trim')
    s.roof_hip(OU-4.5,OU+4.5,V1,V1+2.1,3.5,4.15,1.4,over=0.25)
    for du in (-4.2,-1.4,1.4,4.2):
        s.column(OU+du,V1+1.85,0.4,3.5,0.1)
    s.box(OU-4.5,OU+4.5,V1+1.75,V1+1.95,0.4,1.0,mat='wall')
    s.steps(((OU-4.5,V1+2.0),(OU+4.5,V1+2.0)),0.5,w=2.0,top=0.5,n=3)
    s.win(((U1-2.7,V1+1.28),(U1+0.9,V1+1.28)),0.5,1.0,0.95,2.8,'rect')  # turret front pane
    s.win(((U1+1.28,V1+0.9),(U1+1.28,V1-2.7)),0.5,1.0,0.95,2.8,'rect')  # turret side pane
    s.win(((U1+0.35,V1+1.55),(U1+1.55,V1+0.35)),0.5,0.85,0.95,2.8,'rect')  # turret diagonal pane
    s.band(U0,U1,V0,V1,0,0.5,mat='roof',off=0.07)  # stone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m (turret cone) from documented stories/form + photo proportion; Overture height 5.791915416717529 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
