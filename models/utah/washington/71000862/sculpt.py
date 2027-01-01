#!/usr/bin/env python3
"""St. George Tabernacle (Jct. of Tabernacle and Main Sts., St. George).
Evidence: Red sandstone tabernacle 106x56 ft, 40 ft to square incl. 9-ft basement, tower at east end of gabled roof with clock rising 140 ft, main entrance east, tall arched side windows, 29-ft ceilings/gallery inside; photo p.1 viewed from southeast: slender clock tower + tall spire dominating, buttressed corners, arched windows between piers.
MATCH: Candidate 1bb10e8f named 'St. George Tabernacle', score 51.0, 14.0 m, 716 m2 trace incl. tower/steps, margin 33.9; documented 32.3x17.1 m hall + east tower modelled within trace.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000862"; NAME='St. George Tabernacle'; GERS="1bb10e8f-30cf-47c7-bc06-5a960eb687e4"
ANG=0; EAVE=11.0; TOTAL=42.7
WALL=[0.66, 0.38, 0.28, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.58378437500001, 37.10782715)
FOOTPRINTS=[
 {'gersId': '1bb10e8f-30cf-47c7-bc06-5a960eb687e4', 'version': 3, 'outline': [[-113.5835667, 37.1079088], [-113.5839985, 37.1079145], [-113.5840021, 37.1077455], [-113.5835702, 37.1077398], [-113.5835667, 37.1079088]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000038e2242859655cc0ad799ff4cf8d4240709a3e3b60655cc0d1217024d08d4240e712584a60655cc04565c39aca8d4240e4fad23659655cc021bdf26aca8d424038e2242859655cc0ad799ff4cf8d4240",-113.58378437500001,37.10782715)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # hall west, tower east (documented dims within trace)
    s.box(U0+0.3,U1-0.3,V0+0.6,V1-0.6,0,1.2,mat='trim')
    # hall 40 ft to square incl. basement: eave raised to 11.0 m
    s.walls(U0+0.3,CU+13.5,V0+0.9,V1-0.9,1.2,11.0)
    s.roof_gable(U0+0.3,CU+13.5,V0+0.9,V1-0.9,11.0,15.8,axis='u',over=0.45)
    s.walls(CU+12.8,U1-0.5,CV-4.6,CV+4.6,1.2,24.0)
    # tower: staged shaft, clock stage, spire, finial
    s.band(CU+12.8,U1-0.5,CV-4.6,CV+4.6,15.6,16.2,mat='trim',off=0.12)
    # white clock stage + slender white spire (trim), full documented height
    s.walls(CU+13.6,U1-1.3,CV-3.7,CV+3.7,24.0,29.5,mat='trim')
    s.band(CU+13.6,U1-1.3,CV-3.7,CV+3.7,24.0,24.55,mat='wall',off=0.10)
    W((U1-1.3,CV-3.7),(U1-1.3,CV+3.7),[0.5],2.3,25.1,28.7,'disc')
    W((CU+13.6,CV-3.7),(U1-1.3,CV-3.7),[0.5],2.3,25.1,28.7,'disc')
    W((CU+13.6,CV+3.7),(U1-1.3,CV+3.7),[0.5],2.3,25.1,28.7,'disc')
    W((CU+13.6,CV-3.7),(CU+13.6,CV+3.7),[0.5],2.3,25.1,28.7,'disc')
    s.box(CU+13.9,U1-1.6,CV-3.4,CV+3.4,29.5,30.05,mat='trim')
    s.pyramid(CU+16.4,CV,2.35,2.55,30.0,42.7,mat='trim')
    s.cyl(CU+16.4,CV,0.14,42.4,44.0,mat='trim',seg=6)
    W((U1-0.5,CV-4.6),(U1-0.5,CV+4.6),[0.5],2.2,1.2,5.4,'arch')
    W((U1-0.5,CV-4.6),(U1-0.5,CV+4.6),[0.5],1.4,8.0,13.5,'arch')
    W((U1-0.5,CV-4.6),(U1-0.5,CV+4.6),[0.5],1.1,17.5,22.5,'arch')
    W((CU+12.8,CV-4.6),(U1-0.5,CV-4.6),[0.5],1.3,8.0,13.5,'arch')
    W((CU+12.8,CV+4.6),(U1-0.5,CV+4.6),[0.5],1.3,8.0,13.5,'arch')
    s.steps(((U1-0.4,CV-2.2),(U1-0.4,CV+2.2)),0.5,w=3.2,top=1.2,n=5)
    # tall arched side windows between piers, dense regular bays
    W((U0+1.2,V0+0.9),(CU+12.6,V0+0.9),[0.07,0.20,0.33,0.46,0.59,0.72,0.85,0.96],1.5,2.6,10.0,'arch')
    W((U0+1.2,V1-0.9),(CU+12.6,V1-0.9),[0.07,0.20,0.33,0.46,0.59,0.72,0.85,0.96],1.5,2.6,10.0,'arch')
    # stepped corner/side buttresses, full scale
    for i in range(9):
        u=U0+0.9+i*3.85
        for vv0,vv1 in ((V0+0.25,V0+1.05),(V1-1.05,V1-0.25)):
            s.box(u-0.55,u+0.55,vv0,vv1,1.2,6.2,mat='wall')
            s.box(u-0.45,u+0.45,vv0+0.12,vv1-0.12,6.2,10.7,mat='wall')
    for uu,vv in ((CU+12.8,CV-4.6),(CU+12.8,CV+4.6),(U1-0.5,CV-4.6),(U1-0.5,CV+4.6)):
        s.box(uu-0.7,uu+0.7,vv-0.7,vv+0.7,1.2,15.6,mat='wall')
    W((U0+0.3,V0+0.9),(U0+0.3,V1-0.9),[0.5],1.8,2.6,10.0,'arch')
    W((U0+0.3,V0+0.9),(U0+0.3,V1-0.9),[0.18,0.82],1.2,2.6,8.6,'arch')
    s.band(U0+0.3,CU+13.5,V0+0.9,V1-0.9,10.55,11.0,mat='trim',off=0.1)
    s.band(CU+12.8,U1-0.5,CV-4.6,CV+4.6,23.4,24.0,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0/ridge 15.8 m; tower+spire 42.7 m = documented 140 ft, full scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
