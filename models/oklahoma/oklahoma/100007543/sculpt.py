#!/usr/bin/env python3
"""First Unitarian Church of Oklahoma City (100007543), 600 NW 13th St, Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: built 1929 with 1958/1974 additions, Colonial Revival sanctuary/Daniel Hall, multi-light arched windows, prominent copper-clad spire and U-shaped footprint around an elevated courtyard. MATCH: score 90.2, margin 86.8 over next coordinator candidate, dist 4.8 m, area 1410.9 m2; GERS f7c1a121-b275-4b14-995f-1b3ff06e24dd v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=43.0 m D=38.3 m at -45.0 deg, footprint fill 0.76. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100007543'; NAME='First Unitarian Church of Oklahoma City'; GERS='f7c1a121-b275-4b14-995f-1b3ff06e24dd'
ANG=-45.042; EAVE=10.5; TOTAL=17.0; W=43.009; D=38.264; CU=1.797; CV=-6.703; PX=-1.186; PY=-3.286; BAYS=9; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.35, 0.62, 0.58, 1]; TEXTURE='brick'
ANCHOR=(-97.52321471,35.48186574)
FOOTPRINTS=[{'gersId':'f7c1a121-b275-4b14-995f-1b3ff06e24dd','version':2,'outline':[[-97.5235895, 35.4818277], [-97.5232311, 35.4815375], [-97.5230103, 35.4817183], [-97.5230327, 35.4817365], [-97.5229579, 35.4817977], [-97.5230919, 35.4819061], [-97.5231517, 35.4818571], [-97.5230968, 35.4818126], [-97.5231603, 35.4817607], [-97.5231847, 35.4817804], [-97.5232121, 35.4817579], [-97.523327, 35.4818509], [-97.5231762, 35.4819744], [-97.5231926, 35.4819876], [-97.5231718, 35.4820047], [-97.5232397, 35.4820597], [-97.5232605, 35.4820427], [-97.5232816, 35.4820597], [-97.5234567, 35.4819163], [-97.523469, 35.4819263], [-97.5235895, 35.4818277]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000dbc1887d826158c048e7b287acbd414002b04b9e7c6158c018265305a3bd4140277e3100796158c03e31fcf1a8bd4140454f255e796158c00e65a88aa9bd4140d46b6924786158c0de640a8cabbd41405cd372567a6158c0189f5d19afbd4140329644517b6158c036ec527eadbd41401b29006b7a6158c07ee60709acbd414032c456757b6158c0c17fa955aabd41402011aedb7b6158c049edeafaaabd4140c6979a4e7c6158c0798b2c3eaabd4140488787307e6158c02a86504aadbd4140ea4207b87b6158c02ec14e56b1bd414097a0d0fc7b6158c0ec8909c5b1bd414020cc92a57b6158c057827b54b2bd414002de5dc27c6158c01b1cdb21b4bd414079b29b197d6158c045e33f93b3bd41404fa61b727d6158c01b1cdb21b4bd4140d0d78750806158c065f4ed6eafbd414012de1e84806158c088cad0c2afbd4140dbc1887d826158c048e7b287acbd4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y1-D*.30,Y1,0,EAVE);s.roof_gable(X0,X1,Y1-D*.30,Y1,EAVE,EAVE+3.2,axis='u',over=.3);s.walls(X0,X0+W*.26,Y0,Y1,0,7.5);s.walls(X1-W*.26,X1,Y0,Y1,0,7.5);s.box(X0,X0+W*.26,Y0,Y1,7.2,7.5,mat='roof');s.box(X1-W*.26,X1,Y0,Y1,7.2,7.5,mat='roof');s.box(CU-1.7,CU+1.7,Y1-3,Y1+.8,EAVE,EAVE+4.2,mat='wall');s.cone(CU,Y1-1.1,2.35,EAVE+4.2,TOTAL,mat='accent',seg=8)
    row(F,9,2.2,8.8,1.25,'arch');row(Lf,6,1.4,6.4,1.15,'arch');row(Rt,6,1.4,6.4,1.15,'arch');door(F)
    s.band(X0,X1,Y0,Y1,EAVE-.7,EAVE-.3,mat='trim',off=.09);s.column(CU,Y1-1.1,TOTAL,TOTAL+1.6,.07,mat='accent');s.steps(F,.5,w=3.6,top=.65,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5 m/total 17.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
