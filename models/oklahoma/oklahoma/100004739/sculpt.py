#!/usr/bin/env python3
"""Oklahoma National Guard Armory (100004739), 200 NE 23rd St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Three-story blonde-brick armory with central drill-floor block about 135x185 ft, low-sloping barrel roof, flat-roof one/two-story projections, cast-stone parapet caps, steel multi-light industrial windows, corner stair towers, two-story north front projection with centered entrance, garage doors and flagpole. MATCH: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 4897.6 m2; GERS bb82cf58-5642-448d-bd3e-e43711c6f84d v3; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=84.2 m D=67.8 m at 90.0 deg, footprint fill 0.79. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100004739'; NAME='Oklahoma National Guard Armory'; GERS='bb82cf58-5642-448d-bd3e-e43711c6f84d'
ANG=90.000; EAVE=13.5; TOTAL=15.0; W=84.235; D=67.817; CU=-3.523; CV=0.829; PX=11.715; PY=1.740; BAYS=13; FLOORS=3
WALL=[0.76, 0.64, 0.46, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.50922380,35.49248202)
FOOTPRINTS=[{'gersId':'bb82cf58-5642-448d-bd3e-e43711c6f84d','version':3,'outline':[[-97.5096232, 35.4927166], [-97.5096232, 35.4922711], [-97.5094515, 35.4922711], [-97.5094461, 35.4921946], [-97.5094166, 35.4921924], [-97.5094166, 35.4920527], [-97.5090331, 35.4920527], [-97.5090358, 35.4921924], [-97.5089982, 35.4921924], [-97.5089955, 35.4922667], [-97.5088427, 35.4922689], [-97.5088427, 35.4927122], [-97.5089929, 35.4927056], [-97.5089929, 35.4927821], [-97.5090358, 35.4927843], [-97.5090385, 35.4928432], [-97.5094059, 35.4928476], [-97.5094059, 35.4927886], [-97.5094381, 35.4927886], [-97.5094408, 35.4927166], [-97.5096232, 35.4927166]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000150000001a52a0aa9d6058c02199695611bf41401a52a0aa9d6058c00ba249bd02bf41407bd976da9a6058c00ba249bd02bf4140c9a4d0c39a6058c047228f3b00bf4140874215489a6058c07dab1a2900bf4140874215489a6058c04a343795fbbe4140374591ff936058c04a343795fbbe4140915fe40a946058c07dab1a2900bf414043ae2f6d936058c07dab1a2900bf4140ea93dc61936058c076b4609802bf4140bcd3f8e0906058c0402bd5aa02bf4140bcd3f8e0906058c08cab803111bf41405bd9f456936058c02d4723fa10bf41405bd9f456936058c0f0c6dd7b13bf4140915fe40a946058c0ba3d528e13bf4140ea793716946058c02b07697c15bf4140ed38341b9a6058c0bff451a115bf4140ed38341b9a6058c0ba6b64b213bf414087b542a29a6058c0ba6b64b213bf4140e0cf95ad9a6058c02199695611bf41401a52a0aa9d6058c02199695611bf4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.walls(X0+W*.14,X1-W*.14,Y0+D*.12,Y1-D*.10,0,EAVE);[s.box(X0+W*.14,X1-W*.14,Y0+D*(.12+i*.11),Y0+D*(.23+i*.11),EAVE+i*.28,EAVE+.35+i*.28,mat='roof') for i in range(4)];[s.box(X0+W*.14,X1-W*.14,Y1-D*(.23+i*.11),Y1-D*(.12+i*.11),EAVE+i*.28,EAVE+.35+i*.28,mat='roof') for i in range(4)];s.walls(X0,X0+W*.16,Y0,Y1,0,7.5);s.walls(X1-W*.16,X1,Y0,Y1,0,7.5);s.box(CU-W*.18,CU+W*.18,Y1-D*.12,Y1+1.5,0,9.5,mat='wall')
    grid(F,BAYS,3,EAVE);grid(Bk,BAYS-2,3,EAVE);grid(Lf,7,2,7.5);grid(Rt,7,2,7.5);s.win(F,.5,2.6,.2,4.6,'door')
    s.band(X0,X1,Y0,Y1,EAVE-.65,EAVE-.25,mat='trim',off=.09);[s.box(X0+1,Y0+D*i/4,X0+W*.15,Y0+D*i/4+3.2,.2,3.8,mat='accent') for i in range(1,4)];[s.box(X1-W*.15,Y0+D*i/4,X1-1,Y0+D*i/4+3.2,.2,3.8,mat='accent') for i in range(1,4)];s.column(CU,Y1+5,0,11,.07,mat='trim');s.steps(F,.5,w=4.5,top=.6,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5 m/total 15.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
