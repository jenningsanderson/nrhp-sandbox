#!/usr/bin/env python3
"""Santa Clara Relief Society House (Approximately 3036 W. Santa Clara Dr., Santa Clara).
Evidence: 1908 hall 20x25 ft narrow entry south, unique masonry false front round top concealing gable, corbelled parapet dentils, recessed sign panel, reddish-brown brick stuccoed, south door segmental arch transom window each side, west two windows, east one, north none, steep gable wood shingles, chimney north ridge end. Photo p.1 viewed (round false front).
MATCH: Point-in, name exact, score 115, 42 m2 (documented 20x25 ft=46 m2). Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65367849699999, 37.133088763000046]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="93001577"; NAME='Santa Clara Relief Society House'; GERS="d296a0e5-0753-4579-9545-78773004d9b9"
ANG=89.62; EAVE=3.8; TOTAL=7.0
WALL=[0.72, 0.58, 0.46, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="stucco"
ANCHOR=(-113.65370985, 37.13309615)
FOOTPRINTS=[
 {'gersId': 'd296a0e5-0753-4579-9545-78773004d9b9', 'version': 4, 'outline': [[-113.653674, 37.133066], [-113.6536735, 37.1331259], [-113.6537457, 37.1331263], [-113.6537462, 37.1330664], [-113.653674, 37.133066]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, P, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b60f79cbd5695cc0d21a834e08914240c23060c9d5695cc01360fd440a914240a45934f8d6695cc0665e58480a91424098384dfad6695cc02519de5108914240b60f79cbd5695cc0d21a834e08914240",-113.65370985,37.13309615)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.97,0.97)
A0=CU-Wd*0.97/2; A1=CU+Wd*0.97/2; B0=CV-Dp*0.97/2; B1=CV+Dp*0.97/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Round-top false front as a smooth round profile (fine strips, no steps).
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.4,mat='trim')
    s.walls(A0,A1,B0,B1,0.4,3.8)
    s.roof_gable(A0,A1,B0,B1,3.8,6.35,axis='u',over=0.4)       # steep gable behind false front
    # Documented openings: S door flanked by windows, W two, E one, N none.
    W(((A0,B1),(A0,B0)),[0.2,0.8],0.9,1.0,2.8,'arch')
    W(((A0,B1),(A0,B0)),[0.5],1.05,0.4,2.45,'door')
    W(((A0,B1),(A0,B0)),[0.5],0.95,2.55,3.05,'arch')          # transom
    W(((A0,B1),(A1,B1)),[0.3,0.7],0.9,1.0,2.8,'arch')
    W(((A1,B0),(A0,B0)),[0.5],0.9,1.0,2.8,'arch')
    # Signature false front: solid triangulated round profile, no steps/slats.
    _prof=[]
    for _i in range(33):
        _t=_i/32; _v=B0+(B1-B0)*_t
        _arch=max(0.0,math.cos(math.pi*(_t-0.5)/0.62))
        _prof.append((_v,5.05+1.8*(_arch**1.6)))
    for _u in (A0-0.3,A0+0.02):
        _c=P(s.T(_u,CV),3.55)
        _pts=[P(s.T(_u,B0),3.55)]+[P(s.T(_u,_v),_h) for _v,_h in _prof]+[P(s.T(_u,B1),3.55)]
        for _i in range(len(_pts)-1):
            s.B.g.triangle('wall',_c,_pts[_i],_pts[_i+1])
    for _i in range(len(_prof)-1):  # top edge thickness
        (_v0,_h0),(_v1,_h1)=_prof[_i],_prof[_i+1]
        s.B.g.quad('wall',P(s.T(A0-0.3,_v0),_h0),P(s.T(A0-0.3,_v1),_h1),P(s.T(A0+0.02,_v1),_h1),P(s.T(A0+0.02,_v0),_h0),u=3,v=2)
    # Corbelled dentil row + recessed sign panel on the false-front face.
    for _i in range(15):
        _v=B0+(B1-B0)*(_i+0.5)/15
        s.box(A0-0.36,A0-0.28,_v-0.09,_v+0.09,4.78,4.98,mat='trim')
    s.box(A0-0.34,A0-0.29,CV-1.35,CV+1.35,3.95,4.68,mat='trim')  # sign panel
    s.chimney(A1-0.45,CV,4.6,6.8,w=0.45)                       # north ridge-end chimney, to scale
    s.band(A0,A1,B0,B1,3.52,3.8,mat='trim',off=0.08)
    s.band(A0,A1,B0,B1,0.4,0.66,mat='trim',off=0.07)
    s.steps(((A0,B1),(A0,B0)),0.5,w=1.7,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8 m ridge 6.4 m from documented stories/photo proportions; Overture height 4.074999809265137.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
