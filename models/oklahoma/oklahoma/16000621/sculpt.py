#!/usr/bin/env python3
"""Mutual Savings and Loan Association Building (16000621), 601-605 NW. 23rd St., Oklahoma City.
Evidence: Mutual Savings & Loan: one/two-story blond brick Modern Movement, flat roof parapet, concrete belt course, red stacked-brick wainscot, banded plate glass front (south, NW 23rd), hopper/multi-light side windows, two-story middle bay with projecting window, metal post sign at roof, raised brick squares. Nomination photos in text.
MATCH: chosen GERS 5fe0831c-b443-42a4-8565-c4386e0341fb v2, score 90.0, dist 0.0m, area 3369m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 77.0 over next candidate. identity_held: point-in-footprint but footprint merged strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point. Awaiting judge.
Frame: u axis -0.1deg from east, model 48.0x24.0m centred (40.7,-13.7) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000621"; NAME='Mutual Savings and Loan Association Building'; GERS="5fe0831c-b443-42a4-8565-c4386e0341fb"
ANG=-0.08; EAVE=7.6; TOTAL=8.3; W=48.00; D=24.00; CU=40.68; CV=-13.73
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-97.52321661,35.49362270)
FOOTPRINTS=[{'gersId': '5fe0831c-b443-42a4-8565-c4386e0341fb', 'version': 2, 'outline': [[-97.5235749, 35.4936836], [-97.5237237, 35.4936837], [-97.5237242, 35.4933945], [-97.522889, 35.4933936], [-97.522889, 35.4934051], [-97.5226336, 35.4934048], [-97.5226331, 35.4937231], [-97.5228911, 35.4937234], [-97.5228911, 35.4936829], [-97.5233224, 35.4936833], [-97.5233223, 35.4937399], [-97.5234764, 35.49374], [-97.523487, 35.4937299], [-97.5235748, 35.49373], [-97.5235749, 35.4936836]]}]
OUTLINE_UV=[[-32.48, 6.69], [-45.97, 6.68], [-45.97, -25.29], [29.73, -25.29], [29.72, -24.01], [52.87, -24.02], [52.87, 11.17], [29.49, 11.17], [29.49, 6.69], [-9.6, 6.69], [-9.6, 12.94], [-23.56, 12.94], [-24.52, 11.82], [-32.48, 11.82]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000006a204c40826158c02849320631bf4140f8e868b0846158c0bd08090731bf4140ecc781b2846158c05dc30c8d27bf41400b9c6c03776158c02107808527bf41400b9c6c03776158c0fd16f8e527bf41409cf232d4726158c03fd873e327bf4140a7131ad2726158c0cee38b5132bf4140a5773b0c776158c08d22105432bf4140a5773b0c776158c0170c530031bf4140e9503c1d7e6158c06a0aae0331bf41401ff1d01c7e6158c07b9d79de32bf4140958e28a3806158c0105d50df32bf414065389ecf806158c057c7968a32bf4140a0c0e03f826158c0ec866d8b32bf41406a204c40826158c02849320631bf4140",-97.52321661,35.49362270)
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
    s.walls(U0,U1,V0,V1,0,4.0); s.walls(CU-9,CU+9,V0,V1,4.0,EAVE); flat(CU-9,CU+9); s.box(U0,CU-9,V0,V1,3.7,4.0,mat='roof'); s.box(CU+9,U1,V0,V1,3.7,4.0,mat='roof')
    # STAGE2
    bays(s,Bk,10,3.0,0.6,3.4); bays(s,((CU-9,V0),(CU+9,V0)),4,2.6,4.6,7.0)
    bays(s,F,8,1.8,1.0,3.2); bays(s,Lf,4,1.8,1.0,3.2); bays(s,Rt,4,1.8,1.0,3.2)
    s.win(Bk,0.5,2.2,0.1,3.4,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,0,1.0,mat='accent',off=0.07); s.band(U0,U1,V0,V1,3.55,3.95,mat='trim',off=0.08)
    s.box(CU-3.4,CU+3.4,V0-0.7,V0,4.4,7.2,mat='accent')  # projecting window bay
    s.column(CU+13,V0+1,4.0,9.6,0.14,mat='accent'); s.box(CU+13,CU+13.35,V0-2.6,V0+1,7.6,9.6,mat='accent')  # post sign
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
