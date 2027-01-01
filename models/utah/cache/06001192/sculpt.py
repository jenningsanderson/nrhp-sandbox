#!/usr/bin/env python3
"""Hatchs Camp (8.3 mi. E from mouth of Logan Canyon, Cache National Forest).
Evidence: Camp complex 21 buildings; largest footprint taken as Odium Cabin/Main Lodge c.1929: 1.5-story stone and wood National Park Rustic, roughly 40 ft square projecting wing east board-and-batten brown, stone foundation/piers screened porch wraps three sides oversized notched timber brackets, six-over-six windows, massive stone fireplace. Photos p.1 viewed (stone piers, screened porch, dormers). Identity held: multi-resource camp, which building the trace is is assumptive.
MATCH: Score 36.6, dist 3.4 m, margin 36.6, nearest by far; size convergence with main lodge; identity held (multi-resource).
Frame u east, v north (ANG=-26); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="06001192"; NAME='Hatchs Camp'; GERS="88703c24-cc32-4ff4-b089-001e79a85dfc"
ANG=-26; EAVE=4.6; TOTAL=8.6
WALL=[0.56, 0.53, 0.47, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='stone'
ANCHOR=(-111.6499455, 41.775556225)
FOOTPRINTS=[
 {'gersId': '88703c24-cc32-4ff4-b089-001e79a85dfc', 'version': 2, 'outline': [[-111.6498388, 41.7756035], [-111.6499615, 41.7756481], [-111.6500522, 41.7755089], [-111.6499295, 41.7754644], [-111.6498388, 41.7756035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000006b7af596e95bc0e294b9f946e344402f8a1ef898e95bc02e5adb6f48e3444058ec8a749ae95bc0e3a029e043e3444029cde67198e95bc02b9bde6a42e34440006b7af596e95bc0e294b9f946e34440',-111.6499455,41.775556225)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.060*Wd,U0+0.780*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,4.6,mat='wall')
    s.roof_gable(U0+0.060*Wd,U0+0.780*Wd,V0+0.080*Dp,V0+0.920*Dp,4.6,8.6,axis='u',over=0.35)
    s.walls(U0+0.780*Wd,U0+0.980*Wd,V0+0.200*Dp,V0+0.800*Dp,0.0,4.0,mat='roof')
    s.roof_gable(U0+0.780*Wd,U0+0.980*Wd,V0+0.200*Dp,V0+0.800*Dp,4.0,7.0,axis='u',over=0.35)
    s.box(U0+0.060*Wd,U0+0.780*Wd,V0+0.000*Dp,V0+0.100*Dp,0.0,0.8,mat='trim')
    s.column(U0+0.132*Wd,V0+0.012*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.276*Wd,V0+0.012*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.420*Wd,V0+0.012*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.564*Wd,V0+0.012*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.708*Wd,V0+0.012*Dp,0.8,3.5,r=0.13)
    s.roof_shed_v(U0+0.060*Wd,U0+0.780*Wd,V0+0.000*Dp,V0+0.100*Dp,3.5,4.3,over=0.3)
    s.box(U0+0.000*Wd,U0+0.070*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,0.8,mat='trim')
    s.column(U0+0.012*Wd,V0+0.185*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.012*Wd,V0+0.395*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.012*Wd,V0+0.605*Dp,0.8,3.5,r=0.13)
    s.column(U0+0.012*Wd,V0+0.815*Dp,0.8,3.5,r=0.13)
    s.roof_shed_u(U0+0.000*Wd,U0+0.070*Wd,V0+0.080*Dp,V0+0.920*Dp,3.5,4.3,over=0.3)
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.780*Wd,V0+0.080*Dp)),0.5,1.2,0.8,3.1,'door')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.780*Wd,V0+0.080*Dp)),0.18,1.15,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.780*Wd,V0+0.080*Dp)),0.82,1.15,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.780*Wd,V0+0.920*Dp)),0.25,1.1,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.780*Wd,V0+0.920*Dp)),0.55,1.1,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.920*Dp),(U0+0.780*Wd,V0+0.920*Dp)),0.85,1.1,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.3,1.1,1.5,3.5,'rect')
    s.win(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.060*Wd,V0+0.920*Dp)),0.7,1.1,1.5,3.5,'rect')
    s.win(((U0+0.980*Wd,V0+0.200*Dp),(U0+0.980*Wd,V0+0.800*Dp)),0.35,1.05,1.4,3.3,'rect')
    s.win(((U0+0.980*Wd,V0+0.200*Dp),(U0+0.980*Wd,V0+0.800*Dp)),0.7,1.05,1.4,3.3,'rect')
    s.dormer(U0+0.276*Wd,V0+0.080*Dp,'S',4.9,w=1.0,h=1.35)
    s.dormer(U0+0.456*Wd,V0+0.080*Dp,'S',4.9,w=1.0,h=1.35)
    s.dormer(U0+0.636*Wd,V0+0.080*Dp,'S',4.9,w=1.0,h=1.35)
    s.dormer(U0+0.348*Wd,V0+0.920*Dp,'N',4.9,w=1.0,h=1.35)
    s.dormer(U0+0.564*Wd,V0+0.920*Dp,'N',4.9,w=1.0,h=1.35)
    s.band(U0+0.060*Wd,U0+0.780*Wd,V0+0.080*Dp,V0+0.920*Dp,4.25,4.6,mat='accent',off=0.08)
    s.steps(((U0+0.060*Wd,V0+0.000*Dp),(U0+0.780*Wd,V0+0.000*Dp)),0.5,w=2.2,top=0.8,n=4)
    s.chimney(U0+0.420*Wd,V0+0.500*Dp,7.6,9.6,w=1.1)
    # stage5: stone piers/foundation, third-side screened porch, brackets, fireplace mass
    s.band(U0+0.060*Wd,U0+0.780*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,0.95,mat='accent',off=0.12)
    for _u in (0.132,0.276,0.420,0.564,0.708):
        s.box(U0+_u*Wd-0.3,U0+_u*Wd+0.3,V0+0.012*Dp-0.3,V0+0.012*Dp+0.3,0.0,0.95,mat='wall')
        s.box(U0+_u*Wd-0.14,U0+_u*Wd+0.14,V0+0.012*Dp-0.14,V0+0.012*Dp+0.14,0.95,3.5,mat='accent')
    s.box(U0+0.780*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,0.8,mat='trim')
    for _v in (0.185,0.395,0.605,0.815):
        s.column(U0+0.848*Wd,V0+_v*Dp,0.8,3.5,r=0.16)
    s.roof_shed_u(U0+0.780*Wd,U0+0.860*Wd,V0+0.080*Dp,V0+0.920*Dp,4.3,3.5,over=0.3)
    for _v in (0.29,0.5,0.71):
        s.win(((U0+0.860*Wd,V0+0.080*Dp),(U0+0.860*Wd,V0+0.920*Dp)),_v,1.7,1.0,3.35,'rect',mat='accent')
    s.brackets(((U0+0.060*Wd,V0+0.080*Dp),(U0+0.780*Wd,V0+0.080*Dp)),4.55,n=10)
    s.box(U0+0.780*Wd-0.75,U0+0.780*Wd+0.75,V0+0.500*Dp-0.75,V0+0.500*Dp+0.75,0.0,9.8,mat='wall')
    for _i in range(6):
        _v=0.24+_i*0.105
        s.box(U0+0.980*Wd-0.06,U0+0.980*Wd+0.1,V0+_v*Dp-0.07,V0+_v*Dp+0.07,0.0,4.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story lodge; eave 4.6/ridge 8.6 from photo; Overture h 5.87.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
