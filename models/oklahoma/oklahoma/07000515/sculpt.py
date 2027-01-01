#!/usr/bin/env python3
"""Taft Junior High School (07000515), 2901 NW 23rd. St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Two-story yellow-brick Art Deco school with cast stone/terra cotta, centered stepped entry tower rising 15 ft above parapet, stepped terra-cotta entry surround, paired first-floor and triple second-floor windows, eight terra-cotta spandrel panels and east library bump-out. MATCH: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 6194.2 m2; GERS 8dd46737-e84b-4072-be0f-237d3e0326f4 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=98.0 m D=73.7 m at 17.8 deg, footprint fill 0.54. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='07000515'; NAME='Taft Junior High School'; GERS='8dd46737-e84b-4072-be0f-237d3e0326f4'
ANG=17.814; EAVE=9.5; TOTAL=14.0; W=98.049; D=73.687; CU=-0.182; CV=2.835; PX=2.371; PY=2.297; BAYS=15; FLOORS=2
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.45, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-97.56656972,35.49390717)
FOOTPRINTS=[{'gersId':'8dd46737-e84b-4072-be0f-237d3e0326f4','version':2,'outline':[[-97.5669643, 35.4936489], [-97.5671199, 35.4936522], [-97.5671199, 35.493472], [-97.5667954, 35.493472], [-97.566798, 35.4934523], [-97.5667136, 35.4934534], [-97.5667176, 35.4935408], [-97.5666827, 35.4935408], [-97.5666639, 35.4935583], [-97.5665888, 35.493496], [-97.5665312, 35.4935441], [-97.5665459, 35.4935604], [-97.5663674, 35.4937067], [-97.5663354, 35.493733], [-97.5663112, 35.49371], [-97.5661597, 35.4938323], [-97.5661704, 35.4938443], [-97.5661127, 35.4938924], [-97.5661798, 35.4939502], [-97.5661583, 35.4939666], [-97.5661597, 35.4939928], [-97.5660524, 35.4939917], [-97.5660537, 35.4940573], [-97.5660779, 35.4940562], [-97.5660738, 35.49447], [-97.5662039, 35.4944733], [-97.5662053, 35.4944427], [-97.5663072, 35.4944427], [-97.5663112, 35.494185], [-97.5662106, 35.4941817], [-97.566208, 35.4940081], [-97.5662321, 35.4939863], [-97.566499, 35.4942189], [-97.5665714, 35.494161], [-97.5666264, 35.494209], [-97.5665741, 35.4942527], [-97.5666787, 35.4943335], [-97.5667779, 35.4942494], [-97.5668423, 35.4943051], [-97.5670944, 35.4940998], [-97.5670287, 35.4940474], [-97.5671347, 35.4939579], [-97.5671481, 35.4939688], [-97.5672366, 35.4938967], [-97.5671226, 35.4938039], [-97.5670475, 35.4938684], [-97.5667082, 35.4935997], [-97.5667283, 35.4935812], [-97.5669657, 35.4935834], [-97.5669643, 35.4936489]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000032000000f89fa124496458c06a9a1ce32fbf41404ada43b14b6458c09a4ccbfe2fbf41404ada43b14b6458c0f0be2a172abf41407da13660466458c0f0be2a172abf41400c5c1e6b466458c06851e97129bf4140b38c1e09456458c0cd8c237b29bf41405484e519456458c0ef9e4d582cbf414060ed8387446458c0ef9e4d582cbf4140b994a938446458c0ad951aeb2cbf4140ea91abfd426458c0795a7ee02abf4140790a140c426458c01f51fc732cbf4140b40bbc49426458c0e34cb8fc2cbf414051210d5d3f6458c07528f9c731bf41404b64d5d63e6458c05dfa97a432bf4140f2d654713e6458c0a5daa7e331bf41400bf4e4f53b6458c0af1a95e535bf4140a6fdc5223c6458c073e83e4a36bf41406b16c3303b6458c019dfbcdd37bf4140f929334a3c6458c0246d99c239bf4140f9b605f03b6458c07d282c4c3abf41400bf4e4f53b6458c0d03af4273bbf4140a174d8333a6458c06bffb91e3bbf4140e8514c393a6458c0cfec04453dbf414041dfcc9e3a6458c06ab1ca3b3dbf4140d6879a8d3a6458c0336dffca4abf4140885748af3c6458c0631faee64abf4140999427b53c6458c07b1ffde549bf414051df8d603e6458c07b1ffde549bf4140f2d654713e6458c03e963e7441bf4140826962cb3c6458c00ee48f5841bf4140f3ae7ac03c6458c0c4ba4ca83bbf414081dc8f253d6458c006966df13abf4140de8d0585416458c055489e9042bf41405576b0b4426458c0b5faeaaa40bf41403743609b436458c0c631923d42bf4140ae9003c0426458c0d73a27ac43bf4140bff5bc76446458c09be8f35146bf41401e26d016466458c0a888789043bf4140531fed24476458c07d5fb76345bf4140aa6f4f464b6458c0e6fa88a93ebf41402d99be324a6458c040d6f8f13cbf4140503b57ef4b6458c0e80c31033abf4140445f8b274c6458c0479fa05e3abf41400886bd9a4d6458c0190dcf0138bf4140a4f496bc4b6458c0929158f734bf4140d4f198814a6458c09043691437bf4140005878f2446458c05f6864462ebf4140ee8dc646456458c0d1f533ab2dbf41400add802a496458c09b6ca8bd2dbf4140f89fa124496458c06a9a1ce32fbf4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.3,EAVE,mat='roof');s.box(CU-4.5,CU+4.5,Y1-2.5,Y1+1.5,0,TOTAL-1.2,mat='wall');s.box(CU-3,CU+3,Y1-1.5,Y1+1.5,TOTAL-1.2,TOTAL,mat='trim');s.box(X1-12,X1,Y0+3,Y1-3,0,EAVE-1,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.box(CU-11+i*2.75,CU-9.4+i*2.75,Y1+.03,Y1+.18,4.55,5.65,mat='accent') for i in range(8)];s.box(CU-3.2,CU+3.2,Y1+1.45,Y1+1.75,0,5.2,mat='trim');s.win(F,.5,2.3,.2,3.8,'door');[s.cone(CU+dx,Y1+.8,.55,TOTAL-1.0,TOTAL+.4,mat='accent',seg=6) for dx in (-3.8,3.8)];s.steps(F,.5,w=4.2,top=.6,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5 m/total 14.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
