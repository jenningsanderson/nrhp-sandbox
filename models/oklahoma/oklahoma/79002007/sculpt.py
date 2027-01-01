#!/usr/bin/env python3
"""Magnolia Petroleum Building (79002007), 722 N. Broadway St., Oklahoma City.
Evidence: 1919 Magnolia Petroleum Building, five-story Sullivanesque reinforced concrete, blonde brick north/west, limestone projecting eave/cornice/arches, simulated torches, vertical windows, columns/pilasters, limestone/glass-block/metal-spandrel bands, embossed MAGNOLIA lettering (not modelled). Overture name 'Magnolia Building'.
MATCH: chosen GERS 571b11b8-36ce-4ddf-89bc-09df8134b5cd v1, score 109.3, dist 0.0m, area 709m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.77 'Magnolia Building'"], margin 81.2 over next candidate. awaiting judge
Frame: u axis -1.7deg from east, model 43.6x16.4m centred (-1.0,1.5) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002007"; NAME='Magnolia Petroleum Building'; GERS="571b11b8-36ce-4ddf-89bc-09df8134b5cd"
ANG=-1.75; EAVE=17.5; TOTAL=18.6; W=43.59; D=16.43; CU=-1.03; CV=1.55
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.74, 0.62, 0.46, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-97.51382938,35.47480964)
FOOTPRINTS=[{'gersId': '571b11b8-36ce-4ddf-89bc-09df8134b5cd', 'version': 1, 'outline': [[-97.5135977, 35.4748922], [-97.5140778, 35.4749042], [-97.5140825, 35.4747556], [-97.5137863, 35.4747499], [-97.5136026, 35.4747463], [-97.5135977, 35.4748922]]}]
OUTLINE_UV=[[20.72, 9.76], [-22.83, 9.76], [-22.75, -6.67], [4.1, -6.48], [20.76, -6.37]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000004133e3c8de6058c010108244c9bc414060a692a6e66058c0d4dd2ba9c9bc41408a3c49bae66058c0e3cb9fcac4bc414081e8eedfe16058c0bf23cf9ac4bc4140ff8870ddde6058c0d1329c7cc4bc41404133e3c8de6058c010108244c9bc4140",-97.51382938,35.47480964)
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
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    for f in range(4):
     lv=4.8+f*3.15; bays(s,F,12,1.5,lv,lv+2.1); bays(s,Bk,12,1.5,lv,lv+2.1); bays(s,Lf,4,1.5,lv,lv+2.1); bays(s,Rt,4,1.5,lv,lv+2.1)
    bays(s,F,10,2.2,0.7,4.0,'arch'); bays(s,Lf,3,2.2,0.7,4.0,'arch')
    # STAGE3
    for f in range(5): s.band(U0,U1,V0,V1,4.35+f*3.15,4.75+f*3.15,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,16.7,17.6,mat='trim',off=0.15)
    for i in range(13): s.box(U0+1+i*(W-2)/12-0.3,U0+1+i*(W-2)/12+0.3,V1,V1+0.2,4.7,16.7,mat='trim')
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled)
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
