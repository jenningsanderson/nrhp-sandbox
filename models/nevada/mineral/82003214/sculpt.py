#!/usr/bin/env python3
"""Mineral County Courthouse (1883, ex-Esmeralda Co.), 551 C St, Hawthorne.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Two-story rectangular
unreinforced brick building, one-story portico, complex roofline, park-like
setting; symmetrical painted brick walls, belt course, slightly arched brick
window/door openings, 2/2 double-hung wood windows, low-pitched intersecting
gables forming pediments on each facade, several interior brick chimneys,
original bell tower removed, wood-shingle roof, brick gable ends, boxed
cornice with double brackets; surviving east portico concrete (1930s),
central one-bay five-sided portico, six columns, large five-sided stair run;
south two-story vault addition (1930s) replaced side portico; central E-W hall.
MATCH FLAG (reassigned by name): NRHP point falls in a16e3384 'El Capitan'
(2,463.6 m2, score 90) — wrong building; chosen cbef819f 'Mineral County
Courthouse' (395.5 m2, 24.1x16.3 m, 255.4 m W, name-sim 1.00).
Frame u=east (front/portico +u end), v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003214"; NAME="Mineral County Courthouse"; GERS="cbef819f-42b3-45c3-92ab-d21dc2a5cc31"
ANG=0; EAVE=8.1; TOTAL=11.6
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.46, 0.41, 0.37, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="brick"  # stage 5: lighter shingle
ANCHOR=(-118.626972725, 38.525240575)
FOOTPRINTS=[
 {'gersId': 'cbef819f-42b3-45c3-92ab-d21dc2a5cc31', 'version': 2, 'outline': [[-118.6268349, 38.5253149], [-118.6271111, 38.5253142], [-118.6271106, 38.5251663], [-118.6268343, 38.5251669], [-118.6268349, 38.5253149]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000074df20101ea85dc0feccc5843d434340595d989622a85dc0ec8fe67e3d434340657e7f9422a85dc00dbb39a638434340b5a09c0d1ea85dc08a3842ab3843434074df20101ea85dc0feccc5843d434340",-118.626972725,38.525240575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-12.2,12.2,-8.4,8.4,0,0.9,mat='trim')  # raised base
    # Stage 5: rectangle trace read as main block (north) + 1930s two-story
    # south vault addition (blank mass in Photo 3), both inside footprint.
    s.walls(-12,12,-4.0,8.15,0.9,8.1)
    s.walls(-9,7,-8.15,-4.0,0.9,7.4)  # south vault addition
    s.roof_hip(-9,7,-8.15,-4.0,7.4,8.3,2.0,over=0.3)
    s.roof_gable(-12,12,-4.0,8.15,8.1,10.4,axis='u',over=0.3,gable='wall')  # main gable, painted-brick E pediment
    s.roof_gable(-5,5,-4.0,8.15,8.1,9.9,axis='v',over=0.3,gable='wall')  # cross gable N pediment
    _port=[(12,-2.6),(13.8,-2.6),(14.6,-1.3),(14.6,1.3),(13.8,2.6),(12,2.6)]
    s.prism(_port,5.6,5.95,mat='trim',cap='trim')  # five-sided portico entablature/balcony
    s.prism([(12,-2.6),(13.8,-2.6),(14.6,-1.3),(14.6,1.3),(13.8,2.6),(12,2.6)],1.55,1.75,mat='trim',cap='trim')  # portico floor
    W((12,-4.0),(12,8.15),[0.335],1.7,1.7,4.9,'door')  # east entry (centred on main block/portico)
    W((12,-4.0),(12,8.15),[0.08,0.9],1.35,2.2,4.6,'arch'); W((12,-4.0),(12,8.15),[0.08,0.3,0.62,0.9],1.35,5.6,7.5,'arch')
    W((-12,8.15),(12,8.15),[0.14,0.32,0.5,0.68,0.86],1.35,5.6,7.5,'arch'); W((-12,8.15),(12,8.15),[0.14,0.32,0.68,0.86],1.35,2.2,4.6,'arch')  # north side, 2/2 proportion
    W((7,-8.15),(-9,-8.15),[0.18,0.5,0.82],1.0,5.4,7.0,'arch'); W((7,-8.15),(-9,-8.15),[0.3,0.7],0.9,2.4,4.2,'arch')  # south vault addition, sparse openings
    W((12,-4.0),(7,-4.0),[0.5],1.35,2.2,4.6,'arch'); W((-9,-4.0),(-12,-4.0),[0.5],1.35,5.6,7.5,'arch')  # main south wall exposed beside addition
    W((-12,-4.0),(-12,8.15),[0.25,0.5,0.75],1.35,5.6,7.5,'arch'); W((-12,-4.0),(-12,8.15),[0.3,0.7],1.35,2.2,4.6,'arch')  # west end
    for u,v in ((13.7,-2.45),(14.45,-1.25),(14.45,0.0),(14.45,1.25),(13.7,2.45),(12.6,2.45)): s.column(u,v,1.75,5.6,0.17)  # six columns on five-sided portico
    s.rail(((14.6,-1.3),(14.6,1.3)),5.95,6.75,n=6); s.rail(((13.8,-2.6),(14.6,-1.3)),5.95,6.75,n=4); s.rail(((14.6,1.3),(13.8,2.6)),5.95,6.75,n=4)  # balcony rail, five-sided
    for _i,(_du,_dv,_h) in enumerate(((2.6,1.6,0.55),(1.9,1.05,1.1),(1.2,0.55,1.6))):
        s.prism([(12,-2.6-_dv),(13.8+_du*0.4,-2.6-_dv),(14.6+_du,-1.3-_dv*0.5),(14.6+_du,1.3+_dv*0.5),(13.8+_du*0.4,2.6+_dv),(12,2.6+_dv)],0,_h,mat='trim',cap='trim')  # five-sided stair, stacked treads
    s.band(-12,12,-4.0,8.15,5.05,5.35,mat='trim',off=0.07)  # belt course, main block
    s.band(-12,12,-4.0,8.15,7.8,8.1,mat='trim',off=0.16)  # boxed cornice
    s.brackets(((-12,8.45),(12,8.45)),7.8,n=20); s.brackets(((-11.4,8.45),(12.6,8.45)),7.8,n=20); s.brackets(((12.35,-4.0),(12.35,8.15)),7.8,n=10)  # double brackets (paired rows)
    s.chimney(-7,2.1,9.8,11.6,0.85,mat='roof'); s.chimney(0,2.1,9.8,11.6,0.85,mat='roof'); s.chimney(7,2.1,9.8,11.6,0.85,mat='roof')  # several interior brick chimneys, clear of roof (stage 5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.1/pediment ridge 10.4 m two-story courthouse from Photos 1-3; Overture height 6.09 m on chosen footprint rejected vs photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
