#!/usr/bin/env python3
"""Sargent, Homer E., House (88003005), 1036 Lake Ave., Detroit Lakes.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1885 2.5-story woodframe Queen Anne, weatherboard, wood-shingle gable roofs, east primary gable facade to Lake Ave with veranda+balustrade wrapping east and half of south, SE pediment/scroll brackets/fluted columns, recessed double doors at right, paired 1/1 first floor, bow window 4x1/1 second, pediment 1/1 semicircular sash + jigsaw panel, six-sided NE turret with pyramidal roof (c.1900), south full-height gable projection + oriel, clipped west rear gable, north entrance + paired windows. Barn/ice house behind (west) contributing, not modelled. Photo looking NW viewed.
MATCH: Assumptive nearest <=25m: chosen GERS score 16.8, dist 23.2m, area 200.4m2, margin 4.4 over 118.3m2 west candidate (rejected as house: behind/west position fits contributing barn; house faces east at front of deep lot). identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, bounds u[-7.8,7.8] v[-7.3,7.3] (15.5x14.5m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88003005"; NAME='Sargent, Homer E., House'; GERS="1ee46c7f-ac59-4a0a-afca-5c328cd70189"
ANG=0; EAVE=7.4; TOTAL=10.6; W=15.5; D=14.5
U0,U1,V0,V1=-7.76,7.76,-7.26,7.26
POLY=[]
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-95.84726675,46.81488590)
FOOTPRINTS=[{'gersId': '1ee46c7f-ac59-4a0a-afca-5c328cd70189', 'version': 1, 'outline': [[-95.8471769, 46.8149516], [-95.8473686, 46.8149428], [-95.8473566, 46.8148202], [-95.8471649, 46.814829], [-95.8471769, 46.8149516]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004edb752538f657c054e9825550684740112a82493bf657c02a0eb10b506847402f432d173bf657c0628f3f074c6847406cf420f337f657c08c6a11514c6847404edb752538f657c054e9825550684740",-95.84726675,46.81488590)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: main gable E-W, south gable projection, NE turret
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-2.2,2.2,V0-1.3,V0+0.4,0,7.0); s.roof_gable(-2.2,2.2,V0-1.3,V0+0.4,7.0,9.6,axis='v',over=0.35)
    s.cyl(U1-0.6,V1-0.6,1.9,0,8.6); s.cone(U1-0.6,V1-0.6,2.3,8.6,11.4,seg=6)
    # STAGE2 openings: east facade doors/bow/pediment, south/north/west rhythm
    EF=((U1,V0),(U1,V1)); SF=((U1,V0),(U0,V0)); NF=((U0,V1),(U1,V1)); WF=((U0,V1),(U0,V0))
    s.win(EF,0.16,1.7,0.3,2.9,'door'); s.win(EF,0.48,2.2,1.2,3.4); s.win(EF,0.5,2.6,4.5,6.9)
    s.win(EF,0.5,1.1,8.0,9.6,'arch')
    for t in (0.18,0.82): s.win(SF,t,1.1,1.3,3.2); s.win(SF,t,1.1,4.6,6.7)
    s.win((( -2.2,V0-1.3),(2.2,V0-1.3)),0.5,2.0,1.3,3.2); s.win(((-2.2,V0-1.3),(2.2,V0-1.3)),0.5,2.0,4.6,6.7)
    s.win(NF,0.5,1.2,0.3,2.8,'door')
    for t in (0.18,0.32,0.68,0.82): s.win(NF,t,1.1,4.6,6.7)
    for t in (0.3,0.7): s.win(WF,t,1.1,4.6,6.7)
    s.win(WF,0.5,1.1,1.3,3.2)
    # STAGE3 refinement: wraparound veranda east+south half, chimney, brackets band
    s.box(U1,U1+2.0,V0,V1,0.35,0.6,mat='trim'); s.box(U1,U1+2.2,V0-0.2,V1+0.2,3.55,3.85,mat='roof')
    s.box(0,U1+2.0,V0-2.0,V0,0.35,0.6,mat='trim'); s.box(-0.2,U1+2.2,V0-2.2,V0,3.55,3.85,mat='roof')
    for cv in (V0+0.4,0,V1-0.4): s.column(U1+1.8,cv,0.6,3.55,0.14,mat='trim')
    for cu in (0.6,3.6,U1+1.8): s.column(cu,V0-1.8,0.6,3.55,0.14,mat='trim')
    s.rail(((U1+1.95,V0+0.2),(U1+1.95,V1-0.2)),0.6,1.55,n=12)
    s.chimney(-3.4,0,9.4,11.8,0.85)
    s.band(U0,U1,V0,V1,7.05,7.4,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
