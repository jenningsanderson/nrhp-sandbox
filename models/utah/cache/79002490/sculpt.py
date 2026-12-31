#!/usr/bin/env python3
"""Howell-Theurer House (30 S. 100 East, Wellsville).
Evidence: Two-story double-depth I-form house uncoursed Cache Valley grey sandstone, cream rusticated quoins corners, dentilled frieze spindled brackets front cornice, five-opening west facade two parlors central hall, second-floor door above entrance, plain shallow-pitched gable roof, plain front porch shallow gable added, 8x18 ft screened porch rear 1920s, faces west town square. Photos p.1 viewed (west front + south). Trace merged east/north; stone house modelled in west portion, remainder not filled.
MATCH: Score 35.6, dist 4.4 m, margin 2.2 over candidate 1; address geocode at north edge of candidate 0, size/orientation convergence; accepted with merged-trace flag.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="79002490"; NAME='Howell-Theurer House'; GERS="5285833d-8337-46ea-8b65-938146621b01"
ANG=0; EAVE=7.4; TOTAL=10.2
WALL=[0.56, 0.53, 0.47, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='ashlar'
ANCHOR=(-111.93122529, 41.63796719)
FOOTPRINTS=[
 {'gersId': '5285833d-8337-46ea-8b65-938146621b01', 'version': 1, 'outline': [[-111.9310988, 41.6380716], [-111.9313128, 41.6380737], [-111.9313142, 41.6379993], [-111.9312432, 41.6379986], [-111.9312434, 41.6379882], [-111.9312873, 41.6379886], [-111.9312893, 41.6378775], [-111.9311812, 41.6378764], [-111.9311808, 41.6378994], [-111.9311019, 41.6378986], [-111.9310988, 41.6380716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000012d66b1f97fb5bc0d2408754acd14440289600a19afb5bc007f82466acd144403ad3dfa69afb5bc0792f08f6a9d14440d527147d99fb5bc068f228f0a9d144406ae7ea7d99fb5bc0f11deb98a9d14440872b0c369afb5bc0441c469ca9d1444058a76f3e9afb5bc058ad4cf8a5d144409a29087998fb5bc0f37112efa5d1444071aa5a7798fb5bc0ab9102b0a6d14440956f6c2c97fb5bc004954ca9a6d1444012d66b1f97fb5bc0d2408754acd14440',-111.93122529,41.63796719)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.030*Wd,U0+0.620*Wd,V0+0.040*Dp,V0+0.960*Dp,0.0,7.4,mat='wall')
    s.roof_gable(U0+0.030*Wd,U0+0.620*Wd,V0+0.040*Dp,V0+0.960*Dp,7.4,10.2,axis='v',over=0.35)
    s.walls(U0+0.620*Wd,U0+0.780*Wd,V0+0.300*Dp,V0+0.700*Dp,0.0,3.4,mat='wall')
    s.roof_shed_u(U0+0.620*Wd,U0+0.780*Wd,V0+0.300*Dp,V0+0.700*Dp,3.4,4.0,over=0.35)
    s.box(U0+0.000*Wd,U0+0.050*Wd,V0+0.340*Dp,V0+0.660*Dp,0.0,0.7,mat='trim')
    s.column(U0+0.012*Wd,V0+0.420*Dp,0.7,3.9,r=0.13)
    s.column(U0+0.012*Wd,V0+0.580*Dp,0.7,3.9,r=0.13)
    s.roof_gable(U0+0.000*Wd,U0+0.050*Wd,V0+0.340*Dp,V0+0.660*Dp,3.9,4.8,axis='u',over=0.3)
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.5,1.25,0.7,3.3,'door')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.14,1.05,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.32,1.05,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.68,1.05,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.86,1.05,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.5,1.1,4.5,6.9,'door')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.14,1.05,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.32,1.05,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.68,1.05,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.86,1.05,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.620*Wd,V0+0.040*Dp)),0.35,1.0,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.620*Wd,V0+0.040*Dp)),0.7,1.0,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.620*Wd,V0+0.040*Dp)),0.35,1.0,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.620*Wd,V0+0.040*Dp)),0.7,1.0,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.960*Dp),(U0+0.620*Wd,V0+0.960*Dp)),0.35,1.0,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.960*Dp),(U0+0.620*Wd,V0+0.960*Dp)),0.7,1.0,1.5,3.9,'rect')
    s.win(((U0+0.030*Wd,V0+0.960*Dp),(U0+0.620*Wd,V0+0.960*Dp)),0.35,1.0,4.7,7.0,'rect')
    s.win(((U0+0.030*Wd,V0+0.960*Dp),(U0+0.620*Wd,V0+0.960*Dp)),0.7,1.0,4.7,7.0,'rect')
    s.win(((U0+0.780*Wd,V0+0.300*Dp),(U0+0.780*Wd,V0+0.700*Dp)),0.3,1.2,1.1,3.0,'rect')
    s.win(((U0+0.780*Wd,V0+0.300*Dp),(U0+0.780*Wd,V0+0.700*Dp)),0.7,1.2,1.1,3.0,'rect')
    s.band(U0+0.030*Wd,U0+0.620*Wd,V0+0.040*Dp,V0+0.960*Dp,7.0,7.4,mat='trim',off=0.08)
    s.brackets(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),6.95,n=10)
    s.steps(((U0+0.030*Wd,V0+0.040*Dp),(U0+0.030*Wd,V0+0.960*Dp)),0.5,w=2.1,top=0.7,n=4)
    s.chimney(U0+0.320*Wd,V0+0.080*Dp,9.2,11.0,w=0.75)
    s.chimney(U0+0.320*Wd,V0+0.920*Dp,9.2,11.0,w=0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story I-form; eave 7.4/ridge 10.2 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=1))
if __name__=="__main__":
    main()
