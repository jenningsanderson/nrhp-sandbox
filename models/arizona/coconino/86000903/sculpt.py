#!/usr/bin/env python3
"""Flagstaff Armory (86000903), 503 S. Milton, Flagstaff.
Evidence: Text+Photos not digitized (NPS placeholder). NPS asset: 1920, Grim & Solberg, Late 19th/20th Century Revivals. Mapillary 1387984049077409 by nthp_gis (CC BY-SA) viewed at distance: large armory hall, Mission/Spanish Revival arched front parapet gable with big arched window/doorway, tan stucco/stone walls, red tile accents, long drill-hall massing; now grocery. Footprint 1561m2 point-in-footprint.
MATCH: GERS 530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50 v4 score 90.0 dist 0.0m area 1561.0m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 105deg, modelled block 28.0x46.0m centred at (OU,OV)=(-4.0,2.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000903"; NAME="Flagstaff Armory"; GERS="530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50"
ANG=-105; EAVE=6.2; TOTAL=9.6; W=28.0; D=46.0; OU=-4.0; OV=2.0
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.55, 0.28, 0.20, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-111.65653865555556,35.19539576666667)
FOOTPRINTS=[
 {'gersId': '530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50', 'version': 4, 'outline': [[-111.6561963, 35.19532], [-111.6561314, 35.195459], [-111.6567599, 35.195655], [-111.656857, 35.1954471], [-111.6566913, 35.1953954], [-111.656715, 35.1953446], [-111.6566446, 35.1953226], [-111.6566224, 35.1953703], [-111.65623, 35.1952479], [-111.6561963, 35.19532]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000006610c41effe95bc09b20ea3e009941403d388e0efee95bc0bc5aeecc04994140c0f4ac5a08ea5bc0422619390b9941408449f1f109ea5bc08d4c1b69049941405644f23a07ea5bc0f9646ab702994140bbf2599e07ea5bc0a039460d019941401586127706ea5bc0b895b954009941408c74f51906ea5bc00b8edce401994140dc291dacffe95bc06c8e18e2fd9841406610c41effe95bc09b20ea3e00994140",-111.65653865555556,35.19539576666667)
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
    # Stage 2: openings on modelled walls
    s.win(F,0.5,4.2,0.2,5.2,'arch')
    s.win(F,0.18,1.6,1.4,4.2,'arch')
    s.win(F,0.82,1.6,1.4,4.2,'arch')
    s.win(Lf,0.15,1.5,2.2,5.0,'arch')
    s.win(Lf,0.35,1.5,2.2,5.0,'arch')
    s.win(Lf,0.55,1.5,2.2,5.0,'arch')
    s.win(Lf,0.75,1.5,2.2,5.0,'arch')
    s.win(Lf,0.92,1.5,2.2,5.0,'arch')
    s.win(Rt,0.15,1.5,2.2,5.0,'arch')
    s.win(Rt,0.35,1.5,2.2,5.0,'arch')
    s.win(Rt,0.55,1.5,2.2,5.0,'arch')
    s.win(Rt,0.75,1.5,2.2,5.0,'arch')
    s.win(Rt,0.92,1.5,2.2,5.0,'arch')
    s.win(Bk,0.5,2.4,0.2,3.4,'door')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    # L-plan side wing (merged/L footprint legible, not plain rectangle)
    panel_walls(s,U0-4.5,U0+2.0,V0,V0+18.0,0,5.2)
    s.roof_gable(U0-4.5,U0+2.0,V0,V0+18.0,5.2,7.0,axis='v',over=0.3)
    for _t in (0.25,0.5,0.75):
        s.win(((U0-4.5,V0),(U0-4.5,V0+18.0)),_t,1.3,1.6,4.2,'arch')
    # stepped Mission parapet across full front, legible silhouette, tile caps
    s.box(U0,U1,V1,V1+0.55,6.2,7.3,mat='wall')
    s.box(OU-7.5,OU+7.5,V1,V1+0.6,7.3,8.7,mat='wall')
    s.box(OU-2.6,OU+2.6,V1,V1+0.65,8.7,9.6,mat='wall')
    s.box(U0,U1,V1,V1+0.68,7.3,7.48,mat='roof')
    s.box(OU-7.5,OU+7.5,V1,V1+0.72,8.7,8.88,mat='roof')
    s.win(((OU-7.5,V1+0.6),(OU+7.5,V1+0.6)),0.5,3.2,7.55,8.55,'arch')
    for _du in (-9.5,9.5):  # front pilasters
        s.box(OU+_du-0.45,OU+_du+0.45,V1,V1+0.45,0,6.2,mat='trim')
    s.band(U0,U1,V0,V1,5.85,6.2,mat='trim',off=0.1)
    s.box(OU-3.2,OU+3.2,V1,V1+0.5,5.35,5.85,mat='roof')  # red-tile accent band
    s.steps(F,0.5,w=4.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from documented stories/form + photo proportion; Overture height 6.083499431610107 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
