#!/usr/bin/env python3
"""Mount Zion Baptist Church (08000847), 419 N. Elgin E. Ave., Tulsa.
Evidence: 1948 late Gothic Revival three-story buff-brick church, 60x100ft cross-gable plan, asphalt roof, high parapet gables/towers with stone coping, west facade three bays with unequal flat-roof towers, three central lancets, green art glass, stone quoins/string course, one-story south annex 12x90ft. Text read.
MATCH: REJECTED point-area candidates; chose exact-name Mount Zion Baptist Church 1844m2 183m S (NRHP point displaced N; 60x100ft church+annex inside larger polygon). identity_held. Score 25.0, dist 182.8m, area 1844m2, candidate name 'Mount Zion Baptist Church'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 113.2deg, u -17.7..11.2m, v -53.0..19.6m, front facade at +v. Fill ratio 0.88.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000847"; NAME='Mount Zion Baptist Church'; GERS="fd250a94-3e5d-4311-8ab0-cd80f20ed8bd"
ANG=113.16; EAVE=11.0; TOTAL=15.0
U0=-17.66; U1=11.19; V0=-53.04; V1=19.56
WALL=[0.84, 0.74, 0.55, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.35, 0.5, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-95.99002081,36.16268438)
FOOTPRINTS=[{'gersId': 'fd250a94-3e5d-4311-8ab0-cd80f20ed8bd', 'version': 2, 'outline': [[-95.9902286, 36.1627173], [-95.9902676, 36.1627036], [-95.9902456, 36.1626627], [-95.990239, 36.162665], [-95.9902006, 36.1625933], [-95.990208, 36.1625907], [-95.9901853, 36.1625484], [-95.9901549, 36.162559], [-95.990135, 36.1625216], [-95.9898515, 36.1626203], [-95.9898857, 36.1626843], [-95.9898664, 36.162691], [-95.9898391, 36.1626399], [-95.9898133, 36.1626489], [-95.9897836, 36.1625931], [-95.9894009, 36.1627262], [-95.9895287, 36.1629657], [-95.9900048, 36.1628001], [-95.9899976, 36.1627866], [-95.9900406, 36.1627716], [-95.9900442, 36.1627784], [-95.9901805, 36.1627306], [-95.9901757, 36.1627216], [-95.9902222, 36.1627053], [-95.9902286, 36.1627173]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000001624c7e75fff57c028ffa4ebd314424075125b8b60ff57c08278b878d314424081c0142f60ff57c0b863a021d2144240520e661360ff57c0179aeb34d2144240b15e56725fff57c03c0675dbcf144240340f60915fff57c01f91a5c5cf144240b71e2a325fff57c03102cf62ce144240585ea8b25eff57c0d255babbce144240ffe7305f5eff57c06172fe81cd14424061191bba59ff57c03615f3bdd0144240cc118d495aff57c04d09d2d6d214424031da99f859ff57c0412d060fd314424055b3188659ff57c02ac35d62d11442405529e21959ff57c07d1dddadd11442407f07509d58ff57c01387c7d9cf1442408308275852ff57c0e7994d36d4144240043d2f7054ff57c054ef5f0fdc14424083b8173d5cff57c08ca438a2d614424095c7e41e5cff57c00f9df930d614424095ad3fd35cff57c0da5b25b3d51442400c2659e25cff57c0633f30ecd5144240c328081e5fff57c07c87365bd4144240cf32e6095fff57c0282db70fd41442407c31efcc5fff57c06431fb86d31442401624c7e75fff57c028ffa4ebd3144240",-95.99002081,36.16268438)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.32)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.2,0.9,3.4,'gothic')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.2,0.9,3.4,'gothic')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.2,0.9,3.4,'gothic')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.2,0.9,3.4,'gothic')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.3,4.4,8.6,'gothic')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.3,4.4,8.6,'gothic')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.3,4.4,8.6,'gothic')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.3,4.4,8.6,'gothic')
    # Stage 3: materials/refinement/features
    s.roof_gable(U0,U1,V0,V1,11.0,15.0,axis='v',over=0.3)
    for u,hh in ((U0+2.2,14.5),(U1-2.2,16.5)):
     s.box(u-2.0,u+2.0,V1-1.0,V1+1.4,0,hh,mat='wall')
     s.box(u-2.25,u+2.25,V1-1.25,V1+1.65,hh,hh+0.45,mat='trim')
     s.win(F,(u-U0)/(U1-U0),1.0,5.0,9.2,'gothic')
    s.win(F,0.5,2.0,0.2,3.4,'door')
    s.box(U0,U1,V0-3.4,V0,0,3.8,mat='wall')
    s.band(U0,U1,V0,V1,3.7,4.05,mat='trim',off=0.09)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 15.0m from nomination stories/form + photo proportion; Overture height 7.179241180419922.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
