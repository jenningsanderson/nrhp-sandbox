#!/usr/bin/env python3
"""Washita County Courthouse (84003452), Courthouse Sq., Cordell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910 three-story brick courthouse, domed clock tower centered on top, east and west monumental Ionic porticoes (white columns/pilasters, copper tympanums), entrances raised to second floor via broad concrete staircases, pedimented door frontispieces, first floor red brick, white water table, upper floors yellow brick, copper cornice/entablature, copper dome on twelve yellow-brick arches and twelve white Corinthian columns, four clock faces with lion heads/scrolled pediments, modern metal windows. Photos 1-2 viewed.
MATCH: score 35.3, dist 4.7m, margin 15.7 over Washita County Museum candidate (rejected: that GERS is the Cordell library/museum 180m north); 52.7x28.1m L footprint, long E-W axis fits E/W portico plan but may include annex/stairs - merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003452"; NAME='Washita County Courthouse'; GERS="4533f487-9366-4163-9cec-6714165e463c"
ANG=0; EAVE=13.0; TOTAL=26.1
WALL=[0.76, 0.62, 0.38, 1]; ROOF=[0.36, 0.52, 0.46, 1]; ACCENT=[0.5, 0.24, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-98.98970210,35.29067944)
FOOTPRINTS=[
 {'gersId': '4533f487-9366-4163-9cec-6714165e463c', 'version': 4, 'outline': [[-98.9895829, 35.2906087], [-98.989497, 35.2906086], [-98.9894966, 35.2908625], [-98.9900759, 35.2908632], [-98.9900764, 35.2906093], [-98.9896526, 35.2906088], [-98.9896526, 35.2906372], [-98.9895828, 35.2906372], [-98.9895829, 35.2906087]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000930b845355bf58c06f3777aa32a541405e9f39eb53bf58c0da77a0a932a5414034208ce953bf58c000917efb3aa54140b2c34e675dbf58c011ce5d013ba54140a7a267695dbf58c0ecb47faf32a54140b0d9db7756bf58c004f74dab32a54140b0d9db7756bf58c021808a9933a54140c8ab185355bf58c021808a9933a54140930b845355bf58c06f3777aa32a54140",-98.98970210,35.29067944)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-34,18.7,-7.8,20.3,0,13.0)
    s.box(-33.2,17.9,-7.0,19.5,12.9,13.1,mat='roof')  # stage5: roof inset behind parapet, no dominant copper plane
    s.band(-34,18.7,-7.8,20.3,13.0,13.75,mat='wall',off=0.1)
    s.box(-12.7,-2.5,1.2,11.4,12.8,17.7,mat='wall')  # clock-tower stage, taller
    s.cyl(-7.6,6.3,4.95,17.7,21.3,mat='trim',seg=12); s.cone(-7.6,6.3,5.55,21.3,25.7,mat='roof',seg=12)  # monumental copper dome
    # openings/features
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
        for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.4,12.2)):
            s.win(((18.7,-7.8),(-34,-7.8)),t,1.4,h0,h1); s.win(((-34,20.3),(18.7,20.3)),t,1.4,h0,h1)
    for t in (0.18,0.82):
        for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.4,12.2)):
            s.win(((18.7,-7.8),(18.7,20.3)),t,1.4,h0,h1); s.win(((-34,20.3),(-34,-7.8)),t,1.4,h0,h1)
    s.win(((18.7,-7.8),(18.7,20.3)),0.5,2.2,4.3,7.6,'door'); s.win(((-34,20.3),(-34,-7.8)),0.5,2.2,4.3,7.6,'door')
    # materials/refinement
    s.band(-34,18.7,-7.8,20.3,0,4.15,mat='accent',off=0.05)
    s.band(-34,18.7,-7.8,20.3,4.15,4.55,mat='trim',off=0.13)
    s.band(-34,18.7,-7.8,20.3,12.35,13.05,mat='roof',off=0.16)
    for x,sgn in ((18.7,1),(-34,-1)):  # stage5: monumental E/W Ionic porticoes
        for dv in (-6.0,-2.0,2.0,6.0): s.column(x+sgn*3.5,6.3+dv,4.3,11.7,0.56)
        s.box(min(x,x+sgn*4.1),max(x,x+sgn*4.1),-0.6,13.2,11.7,12.25,mat='trim')  # entablature
        s.roof_gable(min(x,x+sgn*4.1),max(x,x+sgn*4.1),-0.6,13.2,12.25,14.7,axis='u',over=0.2,mat='roof',gable='trim')  # pediment, copper tympanum
        s.box(min(x,x+sgn*4.0),max(x,x+sgn*4.0),-0.2,12.8,3.85,4.3,mat='trim')
        s.win(((x,-0.5),(x,13.1)) if sgn>0 else ((x,13.1),(x,-0.5)),0.5,2.6,4.3,8.0,'arch')  # pedimented door frontispiece
    s.steps(((18.7,-7.8),(18.7,20.3)),0.5,w=9.5,top=4.15,n=10); s.steps(((-34,20.3),(-34,-7.8)),0.5,w=9.5,top=4.15,n=10)  # broad raised stairs
    for seg in (((-2.5,1.2),(-12.7,1.2)),((-12.7,11.4),(-2.5,11.4)),((-2.5,1.2),(-2.5,11.4)),((-12.7,11.4),(-12.7,1.2))):
        s.win(seg,0.5,2.9,14.6,17.5,'disc')  # four legible clock faces
    for a in range(12):  # twelve Corinthian columns + arches of dome drum
        import math as _m; u=-7.6+5.12*_m.cos(a*_m.pi/6); v=6.3+5.12*_m.sin(a*_m.pi/6); s.column(u,v,17.7,21.3,0.2)
    s.column(-7.6,6.3,25.7,26.1,0.14,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 24.5m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
