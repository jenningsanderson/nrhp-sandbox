#!/usr/bin/env python3
"""Mountain States Telephone and Telegraph Exchange Building (04000512), 116 N. Marina St., Prescott.
Evidence: 1933 polychrome Art Deco exchange, 38x51ft one story over walk-out basement, poured concrete, sand terra-cotta tile + white stucco, parapet with terra-cotta coping and chevron frieze, raised corner pavilion with angle finials, east entrance, paired tall windows with decorative grilles/transoms. Photos east+west elevations viewed.
MATCH: Nearest footprint 3898m2 is a merged downtown block, not the 180m2 building; modelled documented 11.6x15.5m block at Marina St (east) portion of merged footprint, identity_held merged. No defensible standalone footprint. GERS 38b88168-4b82-4c6d-9869-08f46ab00183 v2 score 24.1 dist 15.9m area 3898.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.6m at 90deg, v depth 15.5m, front facade at +v, modelled rect centre offset (-8,-18)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000512"; NAME='Mountain States Telephone and Telegraph Exchange Building'; GERS="38b88168-4b82-4c6d-9869-08f46ab00183"
ANG=90; EAVE=4.6; TOTAL=5.4; W=11.6; D=15.5; CU=-8; CV=-18
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.2, 0.28, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-112.46832184,34.54443983)
FOOTPRINTS=[{'gersId': '38b88168-4b82-4c6d-9869-08f46ab00183', 'version': 2, 'outline': [[-112.4685219, 34.5443241], [-112.4685262, 34.5439356], [-112.4680275, 34.5439262], [-112.468003, 34.5446967], [-112.4681876, 34.5446996], [-112.4681859, 34.5447608], [-112.4685087, 34.5447659], [-112.468514, 34.5444841], [-112.4683679, 34.5444819], [-112.4683757, 34.5443234], [-112.4685219, 34.5443241]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006d7d4743fc1d5cc05af67f69ac4541406d945055fc1d5cc0a89086ae9f4541403c889d29f41d5cc00238ac5f9f45414083dbdac2f31d5cc09c5e189fb845414022991fc9f61d5cc078126cb7b8454140b13cfec1f61d5cc04712ceb8ba4541400e19ea0bfc1d5cc0ee3c96e3ba454140f6ed2422fc1d5cc09358ada7b1454140c23f5bbdf91d5cc0c9e13895b14541406e6f12def91d5cc049b9a063ac4541406d7d4743fc1d5cc05af67f69ac454140",-112.46832184,34.54443983)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.box(u0,u1,v0,v1,EAVE,TOTAL-0.35,mat='wall')
    s.walls(u0,u0+3.2,v1-3.4,v1,0,TOTAL)  # raised entrance pavilion corner
    # Stage 2 openings/features on modelled walls
    s.win(F,0.18,1.3,0.4,3.4,'door')
    for t in (0.50,0.62,0.78,0.90): s.win(F,t,0.95,1.35,3.75)  # two paired tall Deco windows
    for t in (0.50,0.62,0.78,0.90):
     for dz in (1.9,2.5,3.1): s.box(u0+W*t-0.42,u0+W*t+0.42,v1,v1+0.14,dz,dz+0.09,mat='accent')  # decorative grille bars
    for t in (0.22,0.34,0.58,0.70,0.88): s.win(Rt,t,0.95,1.4,3.65)  # paired side windows
    s.win(Bk,0.35,2.4,2.8,4.2); s.win(Bk,0.65,1.1,0.4,2.6,'door')
    for t in (0.3,0.7): s.win(Lf,t,1.3,1.6,3.4)
    # Stage 3 materials/refinement
    s.band(u0,u1,v0,v1,4.15,4.6,mat='trim',off=0.12)  # frieze band
    for i in range(9): s.box(u0+0.5+i*1.25,u0+1.05+i*1.25,v1,v1+0.2,4.22+(i%2)*0.18,4.42+(i%2)*0.18,mat='accent')  # stepped chevron frieze, front
    s.band(u0,u1,v0,v1,TOTAL-0.35,TOTAL-0.12,mat='accent',off=0.2)  # terra-cotta coping
    s.band(u0,u1,v0,v1,0,0.7,mat='accent',off=0.07)
    for u,v in ((u0+0.35,v1-0.35),(u0+2.85,v1-0.35)):
     s.box(u-0.42,u+0.42,v-0.42,v+0.42,TOTAL-0.1,TOTAL+0.45,mat='wall'); s.box(u-0.22,u+0.22,v-0.22,v+0.22,TOTAL+0.45,TOTAL+1.05,mat='accent')  # stepped angle finials, full visual weight
    s.box(u0+0.15,u0+3.05,v1,v1+0.22,3.55,3.85,mat='accent')  # entrance pavilion surround lintel
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
