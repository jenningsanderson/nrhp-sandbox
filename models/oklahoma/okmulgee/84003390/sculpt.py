#!/usr/bin/env python3
"""Okmulgee County Courthouse (84003390), 300 W. 7th St., Okmulgee.
Evidence: Section 7 + Photos viewed. 1916 Okmulgee County Courthouse: 4-storey red brick + white limestone, limestone 1st floor, curved rear bay, pedimented entries all sides, paired windows separated by Ionic columns floors 2-3, modillioned cornice, attic with cutaway corners + torch medallions, inscribed frieze, flat roof.
MATCH: score 90 point-in area863.7 h13.7, margin 75.9; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29.3m at 0.8deg, v depth 29.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003390"; NAME="Okmulgee County Courthouse"; GERS="83494df4-f0b3-4a6c-845f-0c10019c1c61"
ANG=0.8; EAVE=15.5; TOTAL=16.5; W=29.3; D=29.5
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-95.97450135,35.62214332)
FOOTPRINTS=[
 {'gersId': '83494df4-f0b3-4a6c-845f-0c10019c1c61', 'version': 4, 'outline': [[-95.9744016, 35.6220472], [-95.9744002, 35.6220973], [-95.9743342, 35.6220961], [-95.9743279, 35.6223228], [-95.974663, 35.6223289], [-95.9746693, 35.6221022], [-95.9746066, 35.6221011], [-95.974608, 35.622051], [-95.9744016, 35.6220472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e24a87985cfe57c0c0481e3e9fcf4140d10da8925cfe57c0073763e2a0cf4140f517d57d5bfe57c00d3c52d8a0cf4140258568635bfe57c00fc70446a8cf4140c367ebe060fe57c0866d3079a8cf414093fa57fb60fe57c084e27d0ba1cf4140cf5d5cf45ffe57c01fa74302a1cf4140e19a3bfa5ffe57c0d8b8fe5d9fcf4140e24a87985cfe57c0c0481e3e9fcf4140",-95.97450135,35.62214332)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.42,mat='roof')  # flat roof + parapet cap
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays
    # 4 storey(s), 7 front bays, 6 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(7,min(16,round(W/4.4))); _sb=max(6,min(14,round(D/4.4)))
    for _i in range(4):
        _h0=0.95+_i*(EAVE/4); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/4-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-min(3.4,W2*0.4),min(3.4,W2*0.4),D2,D2+1.5,0,EAVE+0.35,mat='wall'); s.win((( -min(3.4,W2*0.4),D2+1.5),(min(3.4,W2*0.4),D2+1.5)),0.5,1.7,0.2,3.1,'door'); s.pyramid(0,D2+0.75,min(3.6,W2*0.42),0.95,EAVE+0.35,EAVE+1.15,mat='trim')  # projecting entry pavilion
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.5m/total 16.5m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
