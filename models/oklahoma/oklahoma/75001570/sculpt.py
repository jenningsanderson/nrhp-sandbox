#!/usr/bin/env python3
"""Fairchild Winery (75001570), 1600 81st St., NE, Oklahoma City.
Evidence: 1893 Fairchild Winery vault: 14x41ft half-subterranean reddish sandstone structure, side walls ~5ft, extremely shallow arched stone roof covered with dirt, three ceiling vents, massive oak door, spring house beside arched doorway, rock patio. Photo viewed: interior vault (exterior low mound).
MATCH: chosen GERS cb862837-9003-4481-96d6-c5964d6f3f0b v2, score 90.0, dist 0.0m, area 198m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 72.2 over next candidate. awaiting judge; footprint larger than 14x41ft vault (includes patio/spring house area), modelled low vault within it
Frame: u axis -7.6deg from east, model 16.2x15.7m centred (-0.2,-0.2) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75001570"; NAME='Fairchild Winery'; GERS="cb862837-9003-4481-96d6-c5964d6f3f0b"
ANG=-7.57; EAVE=2.6; TOTAL=3.6; W=16.19; D=15.69; CU=-0.24; CV=-0.16
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.5, 0.48, 0.38, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-97.48636940,35.55446695)
FOOTPRINTS=[{'gersId': 'cb862837-9003-4481-96d6-c5964d6f3f0b', 'version': 2, 'outline': [[-97.4862951, 35.5543858], [-97.4862831, 35.5544597], [-97.4863648, 35.5544706], [-97.4863534, 35.5545349], [-97.4864495, 35.5545458], [-97.4864705, 35.5544049], [-97.4862951, 35.5543858]]}]
OUTLINE_UV=[[7.85, -8.01], [7.85, 0.24], [0.36, 0.45], [0.45, 7.64], [-8.34, 7.68], [-8.17, -8.01]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000020ad7b751f5f58c0f32e281df6c641403dc626431f5f58c099391389f8c641403d7bd399205f58c0f8cb82e4f8c6414019d3026a205f58c0cdfee5fffac64140f56915fd215f58c02c91555bfbc6414000fe2955225f58c0ff1e61bdf6c6414020ad7b751f5f58c0f32e281df6c64140",-97.48636940,35.55446695)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(CU-6.3,CU+6.3,CV-2.2,CV+2.2,0,EAVE); s.roof_gable(CU-6.3,CU+6.3,CV-2.2,CV+2.2,EAVE,TOTAL,axis='u',over=0.5,mat='roof')
    # STAGE2
    s.win(((CU+6.3,CV-2.2),(CU+6.3,CV+2.2)),0.5,1.5,0.05,2.3,'arch')
    bays(s,F,3,0.5,1.6,2.3); bays(s,Bk,3,0.5,1.6,2.3)
    # STAGE3
    for u in (CU-4,CU,CU+4): s.chimney(u,CV,3.3,4.0,0.45)  # ceiling vents
    s.box(CU+6.3,CU+9.0,CV-1.6,CV+1.6,0,0.35,mat='trim')  # rock patio
    s.walls(CU+7.2,CU+9.2,CV+2.4,CV+4.4,0,2.2); s.pyramid(CU+8.2,CV+3.4,1.3,1.3,2.2,3.0)  # spring house
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
