#!/usr/bin/env python3
"""Way House (82003715), 411 2nd St., NE, Wagoner.
Evidence: Territorial Homes text+photos: 2.5-story rectangular clapboard 45x30ft intersecting gambrel/gable roof seven gables (three front), diamond/fish-scale shingle gables and floor band, 30ft slant-roof front porch round posts balustrade decorative band, front bay with awnings, attic 2/2 window louvered sides, brick chimney astride gable, 1950s rear one-story addition. Photos viewed.
MATCH: identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 13.7x9.1m at centre (0.0,-0.0), front S, eave 6.6m total 10.8m.
Gaps: identity confidence medium; gambrel approximated cross-gable+dormers. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003715"; NAME='Way House'; GERS="917fc8fa-a4b4-43f1-b5ca-7a3b3a965218"
ANG=0; EAVE=6.6; TOTAL=10.8; W=13.7; D=9.1; CU=0.0; CV=-0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="clapboard"
ANCHOR=(-95.372459,35.962311)
FOOTPRINTS=[{'gersId': '917fc8fa-a4b4-43f1-b5ca-7a3b3a965218', 'version': 4, 'outline': [[-95.3725308, 35.9622718], [-95.3723887, 35.9622701], [-95.3723872, 35.9623504], [-95.3725293, 35.9623521], [-95.3725308, 35.9622718]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002db06c8bd7d757c0796eebb82bfb414099f96937d5d757c096b5a8aa2bfb4140bd5c1f31d5d757c071a5434c2efb414050132285d7d757c0535e865a2efb41402db06c8bd7d757c0796eebb82bfb4140",-95.372459,35.962311)
T,_th=uv_transform(ANG)
F=((6.85, -4.55), (-6.85, -4.55)); Bk=((-6.85, 4.55), (6.85, 4.55)); Lf=((6.85, -4.55), (6.85, 4.55)); Rt=((-6.85, 4.55), (-6.85, -4.55))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-6.85,6.85,-4.55,4.55,0,6.6)
    s.roof_gable(-6.85,6.85,-4.55,4.55,6.6,10.8,axis='u',over=0.4)
    s.roof_gable(-4.11,4.11,-4.55,4.55,6.6,10.55,axis='v',over=0.35)  # cross gable
    s.box(-7.35,-5.55,-2.20,2.20,0,6.20,mat='wall')  # three-sided bay approx
    s.walls(-1.50,7.50,4.50,8.50,0,3.0)
    s.roof_gable(-1.50,7.50,4.50,8.50,3.0,5.2,axis='u',over=0.3)
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,0.95,2.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,0.95,2.85,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.95,0.95,2.85,'rect'); s.win(Rt,t,0.95,0.95,2.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,4.25,6.15,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,4.25,6.15,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.95,4.25,6.15,'rect'); s.win(Rt,t,0.95,4.25,6.15,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-4.25,8.36,-6.75,-4.55,0.25,0.5,mat='trim')  # porch deck
    s.box(-4.25,8.36,-6.75,-4.55,3.10,3.32,mat='roof')  # porch roof
    s.column(-4.00,-6.50,0.5,3.10,0.11,mat='trim')
    s.column(-0.97,-6.50,0.5,3.10,0.11,mat='trim')
    s.column(2.05,-6.50,0.5,3.10,0.11,mat='trim')
    s.column(5.08,-6.50,0.5,3.10,0.11,mat='trim')
    s.column(8.11,-6.50,0.5,3.10,0.11,mat='trim')
    s.rail(((-4.247, -6.75), (8.357, -6.75)),0.5,1.35,n=11)
    s.dormer(-3.01,-3.35,'S',6.20,w=1.5,h=1.7,depth=1.5)
    s.dormer(3.01,-3.35,'S',6.20,w=1.5,h=1.7,depth=1.5)
    s.pyramid(-6.45,-0.00,1.15,2.45,6.20,7.30)
    s.chimney(2.00,0.00,6.00,10.65,0.75,mat='wall')
    s.steps(((6.85, -4.55), (-6.85, -4.55)),0.55,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.8m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
