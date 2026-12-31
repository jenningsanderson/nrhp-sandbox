#!/usr/bin/env python3
"""Bell--Johnson House (12 North 200 East, Richmond).
Evidence: c.1875 1.5-story frame drop-siding central-passage house, simple gable ridge parallel to 200 East (N-S), west facade originally symmetrical five bays, central door under steep simple-gable porch on square posts, rear c.1905 cross-wing gable with shed extensions, attached c.1940 garage salt-box roof, fish-scale shingles south gable. Photos p.1 viewed (south/west).
MATCH: Score 34.8, dist 5.2 m, margin 6.2; east side of 200 East with west facade convergence; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="04001118"; NAME='Bell--Johnson House'; GERS="772f51f2-48b2-4014-842b-bfc9db88472a"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='clapboard'
ANCHOR=(-111.80214365, 41.924913866666664)
FOOTPRINTS=[
 {'gersId': '772f51f2-48b2-4014-842b-bfc9db88472a', 'version': 1, 'outline': [[-111.8020234, 41.9249963], [-111.8022754, 41.9249989], [-111.802277, 41.9249123], [-111.8021291, 41.9249108], [-111.8021305, 41.924833], [-111.8020265, 41.9248319], [-111.8020234, 41.9249963]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000001c68f45954f35bc0e3b55c4766f64440a958eb7a58f35bc0012b2c5d66f644405055a18158f35bc08615b88663f64440e0ea4a1556f35bc0cddb227a63f64440f2272a1b56f35bc07ba180ed60f644409f01f56654f35bc0166646e460f644401c68f45954f35bc0e3b55c4766f64440',-111.80214365,41.924913866666664)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.040*Wd,U0+0.520*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,4.6,mat='wall')
    s.roof_gable(U0+0.040*Wd,U0+0.520*Wd,V0+0.080*Dp,V0+0.920*Dp,4.6,7.6,axis='v',over=0.35)
    s.walls(U0+0.520*Wd,U0+0.840*Wd,V0+0.180*Dp,V0+0.820*Dp,0.0,3.9,mat='wall')
    s.roof_gable(U0+0.520*Wd,U0+0.840*Wd,V0+0.180*Dp,V0+0.820*Dp,3.9,5.7,axis='u',over=0.35)
    s.walls(U0+0.840*Wd,U0+0.980*Wd,V0+0.300*Dp,V0+0.700*Dp,0.0,2.9,mat='wall')
    s.roof_shed_u(U0+0.840*Wd,U0+0.980*Wd,V0+0.300*Dp,V0+0.700*Dp,2.9,4.1,over=0.35)  # salt-box garage
    s.box(U0+0.000*Wd,U0+0.050*Wd,V0+0.380*Dp,V0+0.620*Dp,0.0,0.5,mat='trim')
    s.column(U0+0.012*Wd,V0+0.440*Dp,0.5,3.1,r=0.13)
    s.column(U0+0.012*Wd,V0+0.560*Dp,0.5,3.1,r=0.13)
    s.roof_gable(U0-0.5,U0+0.050*Wd,V0+0.350*Dp,V0+0.650*Dp,3.2,5.0,axis='u',over=0.3)
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.5,1.15,0.5,2.9,'door')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.14,1.0,1.2,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.3,1.0,1.2,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.7,1.0,1.2,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.86,1.0,1.2,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.520*Wd,V0+0.080*Dp)),0.5,1.0,1.2,3.3,'rect')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.520*Wd,V0+0.080*Dp)),0.5,0.85,5.0,6.7,'rect')
    s.win(((U0+0.040*Wd,V0+0.920*Dp),(U0+0.520*Wd,V0+0.920*Dp)),0.5,1.0,1.2,3.3,'rect')
    s.win(((U0+0.520*Wd,V0+0.180*Dp),(U0+0.840*Wd,V0+0.180*Dp)),0.3,1.0,1.1,3.1,'rect')
    s.win(((U0+0.520*Wd,V0+0.180*Dp),(U0+0.840*Wd,V0+0.180*Dp)),0.7,1.0,1.1,3.1,'rect')
    s.win(((U0+0.520*Wd,V0+0.820*Dp),(U0+0.840*Wd,V0+0.820*Dp)),0.3,1.0,1.1,3.1,'rect')
    s.win(((U0+0.520*Wd,V0+0.820*Dp),(U0+0.840*Wd,V0+0.820*Dp)),0.7,1.0,1.1,3.1,'rect')
    s.win(((U0+0.840*Wd,V0+0.180*Dp),(U0+0.840*Wd,V0+0.820*Dp)),0.5,1.1,0.4,2.7,'door')
    s.win(((U0+0.980*Wd,V0+0.300*Dp),(U0+0.980*Wd,V0+0.700*Dp)),0.5,2.6,0.1,2.6,'door')
    s.band(U0+0.040*Wd,U0+0.520*Wd,V0+0.080*Dp,V0+0.920*Dp,4.3,4.6,mat='trim',off=0.08)
    s.steps(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.5,w=2.0,top=0.5,n=4)
    s.chimney(U0+0.280*Wd,V0+0.500*Dp,6.6,8.2,w=0.65)
    # stage5: five-bay west rhythm emphasised, square porch posts, fish-scale south gable
    for _t in (0.14,0.3,0.7,0.86):
        s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),_t,1.25,1.15,3.45,'rect')
        s.box(U0+0.040*Wd-0.16,U0+0.040*Wd+0.02,V0+(0.08+_t*0.84)*Dp-0.75,V0+(0.08+_t*0.84)*Dp+0.75,3.45,3.62,mat='trim')
    s.win(((U0+0.040*Wd,V0+0.080*Dp),(U0+0.040*Wd,V0+0.920*Dp)),0.5,1.35,0.5,3.1,'door')
    for _v in (0.40,0.60):
        s.box(U0-0.42,U0-0.12,V0+_v*Dp-0.15,V0+_v*Dp+0.15,0.5,3.2,mat='trim')
    s.box(U0+0.040*Wd,U0+0.520*Wd,V0+0.080*Dp-0.14,V0+0.080*Dp+0.02,4.6,6.9,mat='accent')
    s.win(((U0+0.040*Wd,V0+0.080*Dp-0.14),(U0+0.520*Wd,V0+0.080*Dp-0.14)),0.5,0.9,5.0,6.7,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story; eave 4.6/ridge 7.6 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
