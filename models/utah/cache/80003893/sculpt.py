#!/usr/bin/env python3
"""Wellsville Tabernacle (75 S. 100 East St., Wellsville).
Evidence: Tabernacle 65x115 ft cross gable north projecting slightly, tower southeast corner dominates main facades pinnacles corners pierced blind pointed arches, gabled roofs verticality, buttresses corners+windows three facades capped short octagonal pinnacles, main entrance centred under large window east wall, three facades gabled roof framing large Gothic window corbeled pointed arches, raised rusticated sandstone foundation brick painted white, tower lowered central spire reduced after 1959 fire, one-story extension north. Photos p.1 viewed (distant from south, spire).
MATCH: Named candidate 'Wellsville Tabernacle', point-in-footprint, score 115.0, margin 99.5; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003893"; NAME='Wellsville Tabernacle'; GERS="0a0959dc-0aee-46d1-9153-32840f4bbe59"
ANG=0; EAVE=10.5; TOTAL=24.5
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.17, 0.21, 1]; TEXTURE='brick'
ANCHOR=(-111.93267365, 41.63739972142857)
FOOTPRINTS=[
 {'gersId': '0a0959dc-0aee-46d1-9153-32840f4bbe59', 'version': 2, 'outline': [[-111.9325943, 41.6372886], [-111.9325054, 41.6372872], [-111.9325034, 41.6373565], [-111.9325239, 41.6373568], [-111.9325201, 41.6374876], [-111.9325995, 41.6374889], [-111.932599, 41.6375068], [-111.9327869, 41.6375098], [-111.9327874, 41.6374943], [-111.9329241, 41.6374965], [-111.9329282, 41.6373547], [-111.932782, 41.6373523], [-111.9327832, 41.6373096], [-111.9325937, 41.6373065], [-111.9325943, 41.6372886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000e8bb00a0affb5bc08b8e3fac92d14440fa15212baefb5bc0681481a092d144402a9abd22aefb5bc04fb2d5e594d14440424fb978aefb5bc00df159e894d144403617c968aefb5bc082cd943199d144400531d0b5affb5bc011887c3c99d144401152b7b3affb5bc0227da4d299d14440c868d3c7b2fb5bc093f0ceeb99d14440bc47ecc9b2fb5bc076f1c86999d144409dc94807b5fb5bc040683d7c99d1444009217b18b5fb5bc0d839bcd694d144400a1346b3b2fb5bc0e4439ac294d1444087904eb8b2fb5bc0a3b6685c93d14440297d7c9daffb5bc09d83674293d14440e8bb00a0affb5bc08b8e3fac92d14440',-111.93267365,41.63739972142857)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.030*Wd,U0+0.820*Wd,V0+0.060*Dp,V0+0.940*Dp,0.0,10.5,mat='wall')
    s.roof_gable(U0+0.030*Wd,U0+0.820*Wd,V0+0.060*Dp,V0+0.940*Dp,10.5,15.5,axis='u',over=0.35)
    s.walls(U0+0.300*Wd,U0+0.580*Wd,V0+0.820*Dp,V0+0.990*Dp,0.0,10.5,mat='wall')
    s.roof_gable(U0+0.300*Wd,U0+0.580*Wd,V0+0.820*Dp,V0+0.990*Dp,10.5,15.0,axis='v',over=0.35)
    s.walls(U0+0.800*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.340*Dp,0.0,18.5,mat='wall')  # stage5 full SE tower
    s.box(U0+0.800*Wd,U0+0.832*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.box(U0+0.832*Wd,U0+0.863*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.box(U0+0.863*Wd,U0+0.895*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.box(U0+0.895*Wd,U0+0.927*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.box(U0+0.927*Wd,U0+0.958*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.box(U0+0.958*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.340*Dp,18.2,18.5,mat='roof')
    s.band(U0+0.800*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.340*Dp,18.5,19.1,mat='wall',off=0.05)
    s.box(U0+0.125*Wd-0.275,U0+0.125*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.283*Wd-0.275,U0+0.283*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.441*Wd-0.275,U0+0.441*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.599*Wd-0.275,U0+0.599*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.741*Wd-0.275,U0+0.741*Wd+0.275,V0+0.060*Dp-0.5,V0+0.060*Dp+0.05,0.0,10.0,mat='wall')
    s.box(U0+0.125*Wd-0.275,U0+0.125*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.662*Wd-0.275,U0+0.662*Wd+0.275,V0+0.940*Dp-0.05,V0+0.940*Dp+0.5,0.0,10.0,mat='wall')
    s.box(U0+0.030*Wd-0.5,U0+0.030*Wd+0.05,V0+0.236*Dp-0.275,V0+0.236*Dp+0.275,0.0,10.0,mat='wall')
    s.box(U0+0.030*Wd-0.5,U0+0.030*Wd+0.05,V0+0.764*Dp-0.275,V0+0.764*Dp+0.275,0.0,10.0,mat='wall')
    s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.060*Dp)),0.22,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.060*Dp)),0.42,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.060*Dp)),0.62,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.060*Dp)),0.82,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.940*Dp),(U0+0.820*Wd,V0+0.940*Dp)),0.2,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.940*Dp),(U0+0.820*Wd,V0+0.940*Dp)),0.72,1.8,2.6,9.4,'gothic')
    s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.030*Wd,V0+0.940*Dp)),0.5,2.0,2.6,9.6,'gothic')
    s.win(((U0+0.820*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.940*Dp)),0.62,2.0,3.2,9.6,'gothic')
    s.win(((U0+0.820*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.940*Dp)),0.62,1.9,0.6,3.0,'gothic')
    s.win(((U0+0.990*Wd,V0+0.020*Dp),(U0+0.990*Wd,V0+0.340*Dp)),0.5,1.7,6.0,13.5,'gothic')
    s.win(((U0+0.800*Wd,V0+0.020*Dp),(U0+0.990*Wd,V0+0.020*Dp)),0.5,1.7,6.0,13.5,'gothic')
    s.win(((U0+0.800*Wd,V0+0.020*Dp),(U0+0.990*Wd,V0+0.020*Dp)),0.5,1.9,0.6,4.2,'gothic')
    s.band(U0+0.030*Wd,U0+0.820*Wd,V0+0.060*Dp,V0+0.940*Dp,9.95,10.5,mat='trim',off=0.08)
    s.band(U0+0.800*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.340*Dp,17.6,18.5,mat='trim',off=0.1)
    s.steps(((U0+0.820*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.940*Dp)),0.62,w=2.8,top=0.6,n=4)
    s.cyl(U0+0.050*Wd,V0+0.080*Dp,0.55,10.0,12.2,mat='trim',seg=6)
    s.cyl(U0+0.050*Wd,V0+0.920*Dp,0.55,10.0,12.2,mat='trim',seg=6)
    s.cyl(U0+0.800*Wd,V0+0.920*Dp,0.55,10.0,12.2,mat='trim',seg=6)
    # stage5: lowered central spire, corner pinnacles, blind arches, rusticated base
    s.pyramid(U0+0.895*Wd,V0+0.180*Dp,0.085*Wd,0.145*Dp,19.1,24.5)
    for _u,_v in ((0.815,0.045),(0.815,0.315),(0.975,0.045),(0.975,0.315),
                  (0.050,0.080),(0.050,0.920),(0.800,0.920)):
        _h=19.1 if _u>0.8 and _v<0.4 else 12.2
        s.cyl(U0+_u*Wd,V0+_v*Dp,0.62,_h,_h+1.7,mat='trim',seg=8)
        s.cone(U0+_u*Wd,V0+_v*Dp,0.78,_h+1.7,_h+3.4,seg=8)
    for _t in (0.25,0.5,0.75):
        s.win(((U0+0.800*Wd,V0+0.020*Dp),(U0+0.990*Wd,V0+0.020*Dp)),_t,1.5,9.5,16.8,'gothic',mat='trim')
        s.win(((U0+0.990*Wd,V0+0.020*Dp),(U0+0.990*Wd,V0+0.340*Dp)),_t,1.5,9.5,16.8,'gothic',mat='trim')
    for _t in (0.20,0.38,0.56,0.74):
        s.win(((U0+0.030*Wd,V0+0.060*Dp),(U0+0.820*Wd,V0+0.060*Dp)),_t,2.3,2.2,9.6,'gothic')
        s.win(((U0+0.030*Wd,V0+0.940*Dp),(U0+0.820*Wd,V0+0.940*Dp)),_t,2.3,2.2,9.6,'gothic')
    s.win(((U0+0.300*Wd,V0+0.990*Dp),(U0+0.580*Wd,V0+0.990*Dp)),0.5,2.6,2.2,9.8,'gothic')
    s.band(U0+0.030*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.990*Dp,0.0,1.25,mat='accent',off=0.12)
    s.band(U0+0.030*Wd,U0+0.990*Wd,V0+0.020*Dp,V0+0.990*Dp,1.25,1.55,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower/spire 21.0 (lowered after 1959 fire), eave 10.5/ridge 15.5 from text/photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
