#!/usr/bin/env python3
"""Harmony School (100004742), 1537 NE 24th St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Irregular flat-roof red-brick Classical Revival school about 210x80 ft, patterned brick/cast-stone accents, notched parapets/coping, five-bay south facade, entry bay with dark-brick bands, stepped parapet and HARMONY nameplate, banks of five windows with transoms and west auditorium wing linked by connector. MATCH: score 90.0, margin 81.9 over next coordinator candidate, dist 0.0 m, area 1284.4 m2; GERS 127da1f5-aefc-4b6d-a6f3-bb360b401ab7 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=57.9 m D=25.9 m at 180.0 deg, footprint fill 0.68. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100004742'; NAME='Harmony School'; GERS='127da1f5-aefc-4b6d-a6f3-bb360b401ab7'
ANG=180.000; EAVE=10.5; TOTAL=11.5; W=57.915; D=25.868; CU=-8.572; CV=-0.768; PX=-8.232; PY=2.697; BAYS=9; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.48411883,35.49530540)
FOOTPRINTS=[{'gersId':'127da1f5-aefc-4b6d-a6f3-bb360b401ab7','version':2,'outline':[[-97.4841778, 35.4951809], [-97.4836653, 35.4951809], [-97.4836653, 35.4953521], [-97.4839461, 35.4953521], [-97.4839461, 35.495377], [-97.4841767, 35.495377], [-97.4841767, 35.4953061], [-97.4842393, 35.4953061], [-97.4842393, 35.4954438], [-97.4843832, 35.4954438], [-97.4843832, 35.4952233], [-97.4842434, 35.4952233], [-97.4842434, 35.4952546], [-97.4841778, 35.4952546], [-97.4841778, 35.4951809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000c01ce2c4fc5e58c04b8d751662bf4140716d4d5ff45e58c04b8d751662bf4140716d4d5ff45e58c0a1c096b267bf4140b62110f9f85e58c0a1c096b267bf4140b62110f9f85e58c06518778368bf41400eff44c0fc5e58c06518778368bf41400eff44c0fc5e58c03181b63066bf4140073cd5c6fd5e58c03181b63066bf4140073cd5c6fd5e58c0c300d3b36abf4140d6ae6422005f58c0c300d3b36abf4140d6ae6422005f58c0cddb227a63bf4140729307d8fd5e58c0cddb227a63bf4140729307d8fd5e58c0c718b38064bf4140c01ce2c4fc5e58c0c718b38064bf4140c01ce2c4fc5e58c04b8d751662bf4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0+W*.28,X1,Y0,Y1,0,EAVE);s.box(X0+W*.28,X1,Y0,Y1,EAVE-.3,EAVE,mat='roof');s.walls(X0,X0+W*.24,Y0-1,Y1+1,0,EAVE+1);s.box(X0,X0+W*.24,Y0-1,Y1+1,EAVE+.7,EAVE+1,mat='roof');s.walls(X0+W*.24,X0+W*.30,Y0+3,Y1-3,0,EAVE-1.5)
    grid(F,BAYS,2,EAVE);grid(Bk,BAYS-1,2,EAVE);grid(Lf,5,2,EAVE+1);grid(Rt,4,2,EAVE);door(F)
    s.box(CU+W*.18-2.2,CU+W*.18+2.2,Y1,Y1+.55,0,EAVE+1.2,mat='accent');s.box(CU+W*.18-1.8,CU+W*.18+1.8,Y1+.55,Y1+.75,5.4,6.1,mat='trim');s.band(X0,X1,Y0,Y1,EAVE-.65,EAVE-.25,mat='trim',off=.09);s.steps(F,.68,w=3.4,top=.6,n=4)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5 m/total 11.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
