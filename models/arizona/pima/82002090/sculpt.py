#!/usr/bin/env python3
"""Smith, Professor George E. P., House (82002090), 1195 E. Speedway, Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. One-and-half-story vernacular Queen Anne/Anglo-Territorial, asymmetrical 1-story hip-roofed red-brick main block, volcanic-stone foundation, wide 1/1 sash flat arches keystone motif, brick string courses sill/lintel, asphalt shingles over cedar, 3 chimneys (mid-wall E/W corbelled + east ridgeline), south 3x1-bay veranda western 2/3 with 4 Tuscan piers on brick pedestals, shed roof, center pediment, sleeping-porch balustrade above, broad gambrel wall dormer painted wood shingles with elliptical arch, 3-sided bay west rear.
MATCH: name-sim 'Smith House' dist1.0m score51.8. Score 51.8, dist 1.0m, area 239.3m2, GERS 75c1b77f-4776-491c-aaf6-24c6fa075432 v4.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v, modelled 16.7x16.9m (shrink 0.96/0.96 of footprint bbox) centred offset (-0.97,1.8).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002090"; NAME="Smith, Professor George E. P., House"; GERS="75c1b77f-4776-491c-aaf6-24c6fa075432"
ANG=180; EAVE=4.4; TOTAL=7.6; W=16.7; D=16.9; CU=-0.97; CV=1.8
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-110.95405756,32.23627539)
FOOTPRINTS=[{'gersId': '75c1b77f-4776-491c-aaf6-24c6fa075432', 'version': 4, 'outline': [[-110.9540595, 32.2363387], [-110.9541393, 32.2363389], [-110.9541394, 32.2362898], [-110.9541193, 32.2362897], [-110.9541196, 32.2361967], [-110.9540639, 32.2361966], [-110.9540639, 32.2361795], [-110.9539554, 32.2361793], [-110.9539551, 32.2362979], [-110.9540069, 32.236298], [-110.9540069, 32.2363181], [-110.9540596, 32.2363182], [-110.9540595, 32.2363387]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000abc934f0fbd5bc0bba3b558401e40400355489e10bd5bc0e522635a401e4040ceb4b39e10bd5bc06fb081be3e1e4040e07e654a10bd5bc0daf0aabd3e1e40403f9ea74b10bd5bc029f686b13b1e4040d43208620fbd5bc09436b0b03b1e4040d43208620fbd5bc0293e3e213b1e4040ed35f39a0dbd5bc000bf901f3b1e40408e16b1990dbd5bc0864e74023f1e404022eaf4720ebd5bc01b0e4b033f1e404022eaf4720ebd5bc0f779e7ab3f1e4040d41bff4f0fbd5bc08c39beac3f1e40400abc934f0fbd5bc0bba3b558401e4040",-110.95405756,32.23627539)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to modelled centre: wrap transform
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def flat(s,u0=-W2,u1=W2,v0=-D2,v1=D2,h=EAVE):
    s.box(u0+0.35,u1-0.35,v0+0.35,v1-0.35,h-0.28,h-0.06,mat='roof')  # pale flat roof behind parapet
def porch(s,u0,u1,v0,v1,roofh):
    s.box(u0,u1,v0,v1,roofh,roofh+0.22,mat='roof')
    n=max(2,int(abs(u1-u0)/2.6)+1)
    for i in range(n):
        uu=u0+(u1-u0)*i/(n-1) if abs(u1-u0)>abs(v1-v0) else (u0+u1)/2
        vv=(v0+v1)/2 if abs(u1-u0)>abs(v1-v0) else v0+(v1-v0)*i/(n-1)
        # columns on outer edge
        if abs(u1-u0)>abs(v1-v0): vv=v1-0.25 if v1>v0 else v1+0.25
        else: uu=u1-0.25 if u1>u0 else u1+0.25
        s.column(uu,vv,0,roofh,0.13,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL-0.6,5,over=0.5)
    # Stage 2: openings/features (panelized on modelled walls, dark glass)
    s.win(F,.42,1.3,0.5,3.0,'door')
    for t in (.14,.7,.88): s.win(F,t,1.4,0.9,3.1)
    for seg in (Lf,Rt,Bk):
     for t in (.25,.5,.75): s.win(seg,t,1.25,0.9,3.0)
    # Stage 3: materials/refinement, defining features
    # veranda western 2/3, attached: pedestals/piers/shed roof/pediment/balustrade
    porch(s,-W2+0.6,W2-4.2,D2,D2+2.5,3.55)
    for uu in (-W2+1.2,-3.2,0.6,W2-4.8): s.box(uu-0.42,uu+0.42,D2+2.05,D2+2.5,0,0.9,mat='wall')
    s.pyramid(-2.2,D2+2.2,2.0,0.55,3.85,4.7,mat='trim')  # center pediment read
    s.rail(((-W2+0.8,D2+2.35),(W2-4.4,D2+2.35)),3.9,4.75,n=11)  # sleeping porch balustrade
    # gambrel wall dormer above veranda
    s.walls(-6.2,1.8,D2-1.8,D2+0.15,EAVE-0.4,6.6,sides='NESW'); s.roof_gable(-6.2,1.8,D2-1.8,D2+0.15,6.6,7.9,axis='v',over=0.25)
    s.win(((-6.2,D2+0.18),(1.8,D2+0.18)),.5,1.5,4.7,6.3,'arch')  # elliptical arch read
    s.chimney(-W2+0.4,0,3.5,6.4,0.85,mat='wall'); s.chimney(W2-0.4,0,3.5,6.4,0.85,mat='wall'); s.chimney(4.5,0,5.5,8.1,0.8,mat='wall')
    s.band(-W2,W2,-D2,D2,0.75,0.95,mat='trim',off=0.07); s.band(-W2,W2,-D2,D2,3.25,3.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
