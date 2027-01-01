#!/usr/bin/env python3
"""Sigma Chi Fraternity House (705 North 800 East, Logan).
Evidence: 1940 one-to-two-story Ranch/Minimal Traditional red-brick fraternity house, roughly L-shaped, series interconnecting simple gables asphalt shingles, main entrance with circular stained-glass window north of it, large divided picture windows flanking entrance + projecting wing, plain frieze, gable trim siding. Photos p.1 viewed (long facade, gable wing right). Trace is rectangular E-W; L modelled as main bar + projecting gable wing at east end (orientation inference labelled).
MATCH: Score 39.0, dist 1.0 m, margin 12.0; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="05001038"; NAME='Sigma Chi Fraternity House'; GERS="17c45b06-51d8-4693-8949-93e97cc2cd69"
ANG=0; EAVE=3.2; TOTAL=5.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.81455375, 41.74855865)
FOOTPRINTS=[
 {'gersId': '17c45b06-51d8-4693-8949-93e97cc2cd69', 'version': 2, 'outline': [[-111.8144446, 41.7486025], [-111.8146623, 41.7486034], [-111.8146629, 41.7485148], [-111.8144452, 41.7485139], [-111.8144446, 41.7486025]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d8593edc1ff45bc0179aeb34d2df44402ff2576d23f45bc05356783cd2df4440ee30dc6f23f45bc037493d55cfdf44409698c2de1ff45bc0fb8cb04dcfdf4440d8593edc1ff45bc0179aeb34d2df4440',-111.81455375,41.74855865)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.030*Wd,U0+0.720*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,3.2,mat='wall')
    s.roof_gable(U0+0.030*Wd,U0+0.720*Wd,V0+0.080*Dp,V0+0.920*Dp,3.2,4.7,axis='u',over=0.5)
    s.walls(U0+0.660*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,0.0,3.4,mat='wall')
    s.roof_gable(U0+0.660*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,3.4,5.0,axis='v',over=0.5)
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.52,1.2,0.35,2.85,'door')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.16,2.7,0.75,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.36,2.7,0.75,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.82,2.7,0.75,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.63,1.3,1.75,3.0,'disc')
    s.win(((U0+0.030*Wd,V0+0.920*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.18,1.5,0.95,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.920*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.42,1.5,0.95,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.920*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.66,1.5,0.95,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.920*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.88,1.5,0.95,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.030*Wd,V0+0.920*Dp)),0.3,1.4,0.95,2.85,'rect')
    s.win(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.030*Wd,V0+0.920*Dp)),0.7,1.4,0.95,2.85,'rect')
    s.win(((U0+0.970*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.5,1.8,0.95,2.95,'rect')
    s.win(((U0+0.970*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.920*Dp)),0.5,0.85,3.65,4.55,'rect')
    s.band(U0+0.030*Wd,U0+0.720*Wd,V0+0.080*Dp,V0+0.920*Dp,2.95,3.2,mat='trim',off=0.08)
    s.steps(((U0+0.030*Wd,V0+0.080*Dp),(U0+0.970*Wd,V0+0.080*Dp)),0.52,w=2.2,top=0.35,n=4)
    s.chimney(U0+0.300*Wd,V0+0.500*Dp,4.1,5.6,w=0.8)
    # stage5: plain frieze + divided picture-window mullions, entrance surround
    s.band(U0+0.030*Wd,U0+0.970*Wd,V0+0.020*Dp,V0+0.980*Dp,2.85,3.15,mat='trim',off=0.07)
    for _t in (0.16,0.36,0.82):
        s.box(U0+(0.03+_t*0.94)*Wd-0.07,U0+(0.03+_t*0.94)*Wd+0.07,V0+0.080*Dp-0.2,V0+0.080*Dp-0.05,0.75,2.85,mat='trim')
    s.box(U0+0.520*Wd-0.85,U0+0.520*Wd+0.85,V0+0.080*Dp-0.35,V0+0.080*Dp+0.02,0.35,3.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story east / 2-story west slope; eave 3.9/ridge 6.2 from photo; Overture h 5.80.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
