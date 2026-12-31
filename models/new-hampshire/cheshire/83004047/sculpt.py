#!/usr/bin/env python3
"""Martin, Micajah, Farm (83004047), Old Peterborough Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form, Section 7 equivalent) + Photos PDF, cache-cheshire-6. c.1802 1.5-story central-chimney Cape, 5-bay facade tall narrow 9/6 windows, central doorway with sidelights, very narrow clapboarding, later pair of double-casement dormers on house and 1.5-story rear ell; two barns + shed east courtyard (not modelled). Photo 1 viewed: white house left, dark roof, two gabled dormers, large central chimney, dark shutters, rear ell right.
MATCH: Chosen c896b8c8 v4 score17.4 dist22.6m area183.9m2; L-plan 13.4x9.1m main block (u-7.9..5.5,v-8.1..1.0) + rear ell (u-7.9..2.4,v1.0..7.2) exactly matches house+rear-ell description; next candidate 68m. Assumptive identity_held: <=25m nearest, form convergence, no road/name evidence. Anchor = footprint ring vertex-mean, never NRHP point [-72.01181438599997, 42.89579081000005].
Frame: u at 2.0deg from east, dimensions explicit per footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004047"; NAME="Martin, Micajah, Farm"; GERS="c896b8c8-aefe-4f95-adbe-529807e98f19"
ANG=2.0; EAVE=3.1; TOTAL=6.6
WALL=[0.94,0.93,0.89,1]; ROOF=[0.24,0.24,0.26,1]; ACCENT=[0.18,0.2,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-72.0116911, 42.895524566666666)
FOOTPRINTS=[{'gersId': 'c896b8c8-aefe-4f95-adbe-529807e98f19', 'version': 4, 'outline': [[-72.0117849, 42.8954487], [-72.0116201, 42.8954525], [-72.0116236, 42.8955349], [-72.0116624, 42.895534], [-72.0116648, 42.8955901], [-72.0117908, 42.8955872], [-72.0117849, 42.8954487]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008b057415c10052c074df20109e7245407b5e3b62be0052c08b4f01309e7245402777e970be0052c09cf639e3a0724540f2a5a613bf0052c0603aaddba0724540eca0b71dbf0052c0890f47b2a27245403219332ec10052c0ad5bf399a27245408b057415c10052c074df20109e724540",-72.0116911,42.895524566666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.9,5.5,-8.1,1.0,0,EAVE)  # main Cape block, front at -v (south)
    s.roof_gable(-7.9,5.5,-8.1,1.0,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-7.9,2.4,1.0,7.2,0,2.9)  # 1.5-story rear ell
    s.roof_gable(-7.9,2.4,1.0,7.2,2.9,5.6,axis='v',over=0.3)
    F=((5.5,-8.1),(-7.9,-8.1))
    for u in (-6.3,-3.9,0.9,3.3): s.win(F,(5.5-u)/13.4,0.9,0.95,2.75)
    s.win(F,(5.5+1.5)/13.4,1.25,0.15,2.6,'door')  # central door + sidelights, u=-1.5
    for u in (-4.6,1.6): s.dormer(u,-6.9,'S',3.25,w=1.7,h=1.35,depth=1.7)
    E=((5.5,-8.1),(5.5,1.0)); s.win(E,0.3,0.85,0.95,2.6); s.win(E,0.7,0.85,0.95,2.6); s.win(E,0.5,0.7,3.6,4.9)
    W=((-7.9,1.0),(-7.9,-8.1)); s.win(W,0.35,0.85,0.95,2.6); s.win(W,0.75,0.85,0.95,2.6)
    Bk=((-7.9,7.2),(2.4,7.2)); s.win(Bk,0.3,0.85,0.9,2.4); s.win(Bk,0.7,0.85,0.9,2.4); s.win(Bk,0.5,0.7,3.4,4.6)
    s.dormer(-2.8,2.2,'S',3.0,w=1.4,h=1.2,depth=1.5)  # ell dormer (text: dormers on ell too)
    s.chimney(-1.5,-3.55,4.8,7.5,w=1.15,mat='accent')  # large central chimney
    for u in (-6.3,-3.9,0.9,3.3):  # dark shutters in photo
        s.box(u-0.78,u-0.5,-8.22,-8.08,0.95,2.75,mat='accent'); s.box(u+0.5,u+0.78,-8.22,-8.08,0.95,2.75,mat='accent')
    s.band(-7.9,5.5,-8.1,1.0,0,0.45,mat='trim',off=0.05)
    s.band(-7.9,5.5,-8.1,1.0,2.82,3.1,mat='trim',off=0.07)
    s.steps(F,(5.5+1.5)/13.4,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 6.6m (ell 2.9/5.6m) from 1.5-story Cape form + photo; chimney to 7.5m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
