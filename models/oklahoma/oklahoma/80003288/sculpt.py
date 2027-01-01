#!/usr/bin/env python3
"""Oklahoma Gas and Electric Company Building (80003288), 321 N. Harvey Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Twelve-story limestone Gothic, 150x75 ft; arches north/east with cut-stone torches/medallions, granite column bases, vertically aligned three-window bays, engaged columns floors 2-6, plainer 1954 top six with major columns continued.
MATCH: chosen GERS 9c2836a5-e5d1-406d-ad3b-c5fd29d9006e v2 score 25.0 dist 15.0 m area 918.7 m2 name=None. Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 41.1 x 44.9 m within footprint extents, centre offset (-1.8,1.1) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003288"; NAME="Oklahoma Gas and Electric Company Building"; GERS="9c2836a5-e5d1-406d-ad3b-c5fd29d9006e"
ANG=-90; EAVE=42; TOTAL=43; W=41.09; D=44.95; UC=-1.79; VC=1.08
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51983258,35.47063975)
FOOTPRINTS=[
 {'gersId': '9c2836a5-e5d1-406d-ad3b-c5fd29d9006e', 'version': 2, 'outline': [[-97.5199446, 35.4705954], [-97.5199461, 35.4705617], [-97.5199247, 35.4705442], [-97.5198904, 35.4705436], [-97.519844, 35.4705026], [-97.5198072, 35.4704701], [-97.5197178, 35.4705404], [-97.5196833, 35.4705398], [-97.5196652, 35.4705579], [-97.5196644, 35.470582], [-97.5195728, 35.4706511], [-97.51966, 35.4707238], [-97.5196591, 35.4707512], [-97.5196779, 35.4707692], [-97.5197071, 35.4707696], [-97.5197944, 35.4708418], [-97.5198835, 35.4707721], [-97.5199133, 35.4707725], [-97.5199374, 35.470755], [-97.5199386, 35.4707284], [-97.5200686, 35.4706307], [-97.5200345, 35.4706014], [-97.5199749, 35.4705974], [-97.5199601, 35.4705964], [-97.5199446, 35.4705954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000d62eb7c5466158c0f35256783cbc4140b2cb01cc466158c00520a45d3bbc41407db83f72466158c04729d7ca3abc4140476062e2456158c0caabcec53abc414066c1c41f456158c06cd7df6d39bc41406c0e6b85446158c0789f3e5d38bc41408a89720e436158c02fb9f6aa3abc4140c071be7d426158c0b23beea53abc4140a3b7d331426158c0eeafc33d3bbc41404fb9782e426158c00b0bee073cbc414009f945ae406158c0c829954b3ebc41408542041c426158c074396fad40bc414067e43d18426158c0c146489341bc41400e3d1867426158c067fb462a42bc4140f07f91e1426158c0baf9a12d42bc41403629bb4f446158c07e4b4a8b44bc4140b98e71c5456158c043af9a4242bc414059106f42466158c097adf54542bc4140e83d84a7466158c0d8b628b341bc414065bb8cac466158c032a605d440bc41404c2bcfcd486158c02e7f74a03dbc4140ab92c83e486158c0d539abaa3cbc41406a8fcd44476158c0944a1d893cbc4140652eba06476158c0c3ceb9803cbc4140d62eb7c5466158c0f35256783cbc4140",-97.51983258,35.47063975)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 41.1 x 44.9 m, eave 42 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(6):
        t=(i+0.5)/6
        if abs(t-0.5)>0.01 or 12>2: s.win(F,t,1.3,0.35,3.15,'gothic')
        for fl in range(1,12): s.win(F,t,1.07,fl*3.50+0.55,fl*3.50+3.05,'gothic')
    for i in range(8):
        t=(i+0.5)/8
        for fl in range(12): s.win(Lf,t,1.04,fl*3.50+0.55,fl*3.50+3.05,'gothic'); s.win(Rt,t,1.04,fl*3.50+0.55,fl*3.50+3.05,'gothic')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.04,3.50+0.55,3.50+3.05,'gothic')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.05,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,7.0-0.4,7.0,mat='trim',off=0.12)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 42 m/total 43 m from 12 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
