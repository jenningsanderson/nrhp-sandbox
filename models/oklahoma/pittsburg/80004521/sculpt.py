#!/usr/bin/env python3
"""McAlester Scottish Rite Temple (80004521), 2nd St. and Adams Ave., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. McAlester Scottish Rite Temple: imposing buff brick/stone, half city block, Art Deco angular mass, neo-classic front with steps to arched recessed entries, recessed two-story colonnade of six Ionic columns, Egyptian-revival pyramidal partial facades on sides, tall auditorium/stage block rising behind front (photo), simplified neo-classic rear.
MATCH: nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergence. identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 68.3deg from east; model rect u[-26.06,24.62] v[-18.09,16.95] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004521"; NAME='McAlester Scottish Rite Temple'; GERS="c0d482f3-3aba-40f2-878b-7bf3ee8204e0"
ANG=68.32; EAVE=14.0; TOTAL=19.0
U0,U1,V0,V1=-26.06,24.62,-18.09,16.95
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="stone"
ANCHOR=(-95.76539868,34.93515661)
FOOTPRINTS=[
 {'gersId': 'c0d482f3-3aba-40f2-878b-7bf3ee8204e0', 'version': 4, 'outline': [[-95.7652417, 34.9352232], [-95.7651547, 34.9352202], [-95.7651499, 34.9353146], [-95.7652032, 34.9353318], [-95.7652259, 34.9353326], [-95.7654262, 34.9353974], [-95.7654436, 34.9353613], [-95.7654924, 34.9353771], [-95.7655123, 34.9353357], [-95.7655131, 34.93532], [-95.7654679, 34.9353054], [-95.7655552, 34.9351241], [-95.7655582, 34.9350648], [-95.7655893, 34.9350004], [-95.7655303, 34.9349813], [-95.7655321, 34.9349467], [-95.7654582, 34.9349227], [-95.7654142, 34.9349212], [-95.7654049, 34.9349407], [-95.765326, 34.934938], [-95.7653248, 34.9349622], [-95.7652468, 34.9351241], [-95.7652417, 34.9352232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001700000045c252b8f9f057c0f13ad164b57741405d386b4bf8f057c080c7a64bb577414069424937f8f057c0543c8963b8774140dab2d716f9f057c054f4d1f3b877414057a30d76f9f057c0fbf087fab877414019202cbefcf057c0b8e11c1abb774140ae3b2707fdf057c0d6b848ebb97741408ad5d5d3fdf057c0b2f6d26fba774140e34b4d27fef057c001248914b9774140374aa82afef057c0b9a5d590b8774140d228136dfdf057c0d7625c16b877414018d23cdbfef057c0c9998125b2774140d10bd2e7fef057c005d20f34b0774140b96a436afff057c09bdfd517ae77414036a6cc72fef057c08fef9c77ad7741407262597afef057c066005e55ac7741401fdd6344fdf057c0de640a8cab7741403739d78bfcf057c0252b757fab774140ae6cd564fcf057c084190923ac774140d331e719fbf057c0d2e4620cac77414056b4de14fbf057c084ff63d7ac77414098d7b6cdf9f057c0c9998125b277414045c252b8f9f057c0f13ad164b5774140",-95.76539868,34.93515661)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,11.0); s.walls(U0+10,U1-10,V0+6,V1-8,11.0,TOTAL); s.box(U0,U1,V0,V1,11.0,11.4,mat='roof'); s.box(U0+10,U1-10,V0+6,V1-8,TOTAL,TOTAL+0.4,mat='roof')
    [s.win(F,t,1.8,0.8,4.2,'arch') for t in (0.35,0.5,0.65)]; [s.win(F,t,1.3,6.0,9.5) for t in (0.15,0.85)]; [s.win(Rt,t,1.3,h,h+2.6) for t in (0.25,0.5,0.75) for h in (1.5,6.5)]; [s.win(Lf,t,1.3,h,h+2.6) for t in (0.25,0.5,0.75) for h in (1.5,6.5)]
    [s.column(U0+(U1-U0)*t,V1+0.6,4.8,10.6,0.34,mat='trim') for t in (0.3,0.38,0.46,0.54,0.62,0.7)]; s.box(U0+12,U1-12,V1,V1+1.2,10.6,11.4,mat='trim'); s.pyramid(U0+3,(V0+V1)/2,3.0,8.0,0,11.0,mat='wall'); s.pyramid(U1-3,(V0+V1)/2,3.0,8.0,0,11.0,mat='wall'); s.steps(F,0.5,w=10,top=1.0,n=5)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.0m/total 19.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
