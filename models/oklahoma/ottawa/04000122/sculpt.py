#!/usr/bin/env python3
"""Ottawa County Courthouse (04000122), 102 East Central, Miami, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: four-story Moderne courthouse 1952-54 wrapping 1916 building; concrete first floor, three white-brick floors above, flat roofs, setback smaller fourth floor, pilasters separating vertically aligned metal 4/5-pane hopper windows, projected concrete entrances with flat roofs, bas-relief panels above first-floor windows N/W/S, south half-circle projection flanked by square towers, one-story square corner sections, concrete copings/dripstone, roof antenna and mechanical box, east fire escape (simplified).
MATCH: identity_held: chosen OSM footprint score 14.3 dist 25.7m area 1609.3m2 just south of Central Ave at 102 E Central (45.7x45.5m L-plan); rejected southern ML footprint 27.0m/1764.3m2 as jail/annex south of courthouse per Section 7. Margin 1.3 only - size/address convergence, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.2deg, modelled rect u[-22.4,23.3] v[-22.4,23.1] (footprint u[-22.4,23.3] v[-22.4,23.1]), eave 12.6m total 14.6m.
Held: identity_held low score/margin, rejected southern footprint as jail/annex; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="04000122"; NAME='Ottawa County Courthouse'; GERS="e7a80f27-3f39-4cf7-81d9-aff7e736b2e0"
ANG=-0.2; EAVE=12.6; TOTAL=14.6
WALL=[0.84, 0.82, 0.78, 1]; ROOF=[0.42, 0.42, 0.42, 1]; ACCENT=[0.35, 0.36, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-94.875661,36.874418)
FOOTPRINTS=[{'gersId': 'e7a80f27-3f39-4cf7-81d9-aff7e736b2e0', 'version': 1, 'outline': [[-94.8753984, 36.8746256], [-94.8759109, 36.8746274], [-94.8759121, 36.8744125], [-94.8756713, 36.8744117], [-94.8756724, 36.8742152], [-94.8754008, 36.8742143], [-94.8753984, 36.8746256]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000020be028706b857c0481f4ebbf36f42406f6d97ec0eb857c0bf9767caf36f4240ecea9ff10eb857c0575bb1bfec6f4240eee2a2ff0ab857c0b15efbb8ec6f4240a10040040bb857c043d59e48e66f42401ab9139106b857c007191241e66f424020be028706b857c0481f4ebbf36f4240",-94.875661,36.874418)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-22.4,23.3,-22.4,23.1
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,9.6)  # floors 1-3 main block (L-plan approximated full rect, flagged)
    s.walls(U0+5,U1-5,V0+5,V1-5,9.6,EAVE)  # setback fourth floor
    s.box(U0+5,U1-5,V0+5,V1-5,EAVE,EAVE+0.35,mat='roof'); s.box(U0,U1,V0,V1,9.6,9.95,mat='roof')
    # Stage 2: openings/features
    for i in range(11):
        t=0.06+i*0.088
        for h0,h1 in ((1.0,2.9),(4.1,6.0),(7.2,9.1)): s.win(F,t,1.5,h0,h1); s.win(B,t,1.5,h0,h1)
    for i in range(9):
        t=0.08+i*0.105
        for h0,h1 in ((1.0,2.9),(4.1,6.0),(7.2,9.1)): s.win(L,t,1.5,h0,h1); s.win(R,t,1.5,h0,h1)
    for i in range(7):
        t=0.12+i*0.125; s.win(F,t,1.3,10.3,12.1); s.win(B,t,1.3,10.3,12.1)
    s.win(F,0.5,3.2,0.15,3.3,'door'); s.win(B,0.5,3.2,0.15,3.3,'door'); s.win(L,0.5,3.0,0.15,3.3,'door')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.15,3.5,mat='trim',off=0.12); s.band(U0,U1,V0,V1,9.25,9.6,mat='trim',off=0.12)
    for i in range(12): s.box(U0+2+i*4.0,U0+2.7+i*4.0,V1,V1+0.28,3.5,9.6,mat='trim')  # north pilasters
    s.cyl(0,V0+0.5,6.5,3.5,9.6,mat='wall',seg=18)  # south half-circle projection (embedded)
    s.box(-11,-6,V0-0.4,V0+3,3.5,10.4,mat='wall'); s.box(6,11,V0-0.4,V0+3,3.5,10.4,mat='wall')  # flanking square towers
    s.box(-2.4,2.4,V1,V1+1.6,3.3,3.7,mat='trim'); s.box(-2.4,2.4,V0-1.6,V0,3.3,3.7,mat='trim')  # entrance canopies
    s.column(0,0,EAVE,19.5,0.09,mat='accent'); s.box(-3,3,6,10,EAVE,13.8,mat='wall')  # antenna + mech box
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
    import math as _math
    _F = F; _Bk = B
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.6m/total 14.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
