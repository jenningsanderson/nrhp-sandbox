#!/usr/bin/env python3
"""Church of St. Bridget--Catholic (85001768), 3rd St. and Ireland Ave., DeGraff.
Evidence: 1901 Gothic Revival church 115x50x119 ft, red Twin City brick, St Cloud granite foundation, Kasota limestone trim, square 3.5-story bell tower at NE corner with crenelated parapet + polygonal spire + cross, double pointed-arch entrance south of tower under large pointed-arch stained window in main gable, five-bay sidewalls pointed-arch windows, polygonal apse + gabled sacristy at rear, buttresses, asphalt gabled roof. Photos viewed.
MATCH: GERS e59be87a-f5f9-4f63-973f-f05275dcf0c8 v2 score 90.0 dist 0.0m area 607.7m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['point-in-footprint', 'dist 0.0m']. awaiting judge
Anchor = footprint ring vertex-mean (-95.46917425,45.25919752), never NRHP point [-95.46904305499999, 45.25922772800004].
Frame: u at -18.7deg, modelled bounds u -17..17 v -7.5..7.5 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001768"; NAME="Church of St. Bridget--Catholic"; GERS="e59be87a-f5f9-4f63-973f-f05275dcf0c8"
ANG=-18.7; EAVE=8.5; TOTAL=36.3
U0,U1,V0,V1=-17,17,-7.5,7.5
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.8, 0.75, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-95.46917425,45.25919752)
FOOTPRINTS=[{'gersId': 'e59be87a-f5f9-4f63-973f-f05275dcf0c8', 'version': 2, 'outline': [[-95.4691617, 45.2592635], [-95.4692066, 45.2592743], [-95.4692347, 45.2592649], [-95.469259, 45.2592149], [-95.4692978, 45.2592243], [-95.4693211, 45.2591762], [-95.4692823, 45.2591668], [-95.4692935, 45.2591436], [-95.4692146, 45.2591247], [-95.4692033, 45.2591481], [-95.4688565, 45.2590647], [-95.4687872, 45.2592077], [-95.4691469, 45.2592941], [-95.4691617, 45.2592635]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000004a82cbbe06de57c0f4c5de8b2fa1464050841e7b07de57c0be9877e62fa146407fa9faf007de57c017409d972fa14640a296e65608de57c066112ff42da146406dc5a3f908de57c00c6a09432ea14640a8f45d5b09de57c066738baf2ca14640dec5a0b808de57c0c01ab1602ca146406dae9ae708de57c0de7b139e2ba146409173ac9c07de57c0fc0a88ff2aa14640382b476d07de57c00729d3c32ba146401781b1be01de57c02706370829a146402332079c00de57c0892fc9b72da146404421b88006de57c0dbc58f8c30a146404a82cbbe06de57c0f4c5de8b2fa14640",-95.46917425,45.25919752)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,13.8,axis='u',over=0.4)
    s.walls(13,17.6,2.8,7.6,0,20.5); s.cone(15.3,5.2,3.4,20.5,34.5,seg=8)
    s.prism([(-17,-4),(-19.6,-2.2),(-20.2,0),(-19.6,2.2),(-17,4)],0,7.5,cap='roof')
    s.walls(-16,-11,V0-3.2,V0,0,4.2); s.roof_gable(-16,-11,V0-3.2,V0+0.4,4.2,6.4,axis='v',over=0.3)
    # Stage 2: openings/features
    E=((U1,V1),(U1,V0)); S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1))
    for t in (0.62,0.82):
        s.win(E,t,1.45,0.3,3.9,'gothic')
    s.win(E,0.72,2.6,5.2,10.8,'gothic')
    s.win(E,0.72,0.95,11.6,12.55,'disc')
    for t in (0.14,0.3,0.46,0.62,0.78):
        s.win(S,t,1.55,2.0,7.4,'gothic'); s.win(N,t,1.55,2.0,7.4,'gothic')
    for seg,h0,h1 in ((((13,7.6),(17.6,7.6)),13.5,18.8),(((17.6,7.6),(17.6,2.8)),13.5,18.8)):
        s.win(seg,0.32,0.95,h0,h1,'gothic'); s.win(seg,0.68,0.95,h0,h1,'gothic')
    s.win(((17.6,7.6),(17.6,2.8)),0.5,1.1,4.5,8.5,'gothic')
    # Stage 3: materials/refinement
    s.band(13,17.6,2.8,7.6,19.7,20.5,mat='trim',off=0.12)
    for u in (-13.5,-8,-2.5,3,8.5):
        s.box(u-0.35,u+0.35,V0-0.55,V0,0,6.8,mat='wall')
        s.box(u-0.35,u+0.35,V1,V1+0.55,0,6.8,mat='wall')
    s.band(U0,U1,V0,V1,0,0.9,mat='accent',off=0.07)
    s.column(15.3,5.2,34.3,36.3,0.06,mat='trim')
    s.box(14.65,15.95,5.14,5.26,35.55,35.7,mat='trim')
    s.steps(E,0.72,w=4.5,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m, ridge 13.8m, spire+cross 36.3m = documented 119ft total height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
