#!/usr/bin/env python3
""" Tift County Courthouse (80001245), Courthouse Sq., Tifton.
Evidence: Beaux Arts Classicism courthouse, H-shaped plan, Ionic tetrastyle entrance with two-story white stone columns against cream brick, 'Tift County Courthouse' cut in stone at third story over columns, cartouche flanked by lion heads at roofline, steps to recessed porch with round-arch windows and small balcony over main doorway, decorative brick quoins, triple windows in corner pavilions with bracketed/radiating lintels. Photos PDF not digitized; text-only.
MATCH: score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 727.2 m2, margin 117.3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -19.7deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001245"; NAME='Tift County Courthouse'; GERS="1aa6ae83-111e-46fd-a24e-467feaf33649"
ANG=-19.7; EAVE=11.0; TOTAL=12.2
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-83.50797590,31.45441992)
FOOTPRINTS=[
 {'gersId': '1aa6ae83-111e-46fd-a24e-467feaf33649', 'version': 3, 'outline': [[-83.5078248, 31.4542436], [-83.507757, 31.4544059], [-83.5079925, 31.4544784], [-83.5079838, 31.4544989], [-83.5081099, 31.4545377], [-83.5081874, 31.454355], [-83.5078248, 31.4542436]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004106973380e054c0d56afe4e49743f402a5437177fe054c0059ceff153743f404087f9f282e054c008bd48b258743f4076f97bce82e054c06791370a5a743f4086d162df84e054c08f4c2c955c743f4050cf712486e054c02ac6f99b50743f404106973380e054c0d56afe4e49743f40",-83.50797590,31.45441992)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: readable H plan - end wings full depth, centre bar recessed front+rear
    for (u0,u1) in ((-16.5,-9.5),(13.1,20.1)):
        s.walls(u0,u1,-14.6,6.6,0,EAVE)  # corner-pavilion wings (front+rear projections)
    s.walls(-9.5,13.1,-11.3,3.3,0,EAVE)  # recessed central bar / porch back wall
    s.roof_hip(-15.5,19.1,-13.6,5.6,EAVE,12.0,4.5)  # low hip roofline behind parapet
    s.band(-16.5,20.1,-14.6,6.6,EAVE,TOTAL,mat='wall',off=0.02)
    # Stage 2: openings/features
    F=((-16.5,-14.6),(20.1,-14.6)); Bk=((20.1,6.6),(-16.5,6.6))
    for cu in (-13.0,16.6):  # documented triple windows in each corner pavilion, every floor
        for du in (-1.9,0,1.9):
            for (h0,h1) in ((1.2,3.6),(5.0,7.6),(8.6,10.4)): s.win(F,(cu+du+16.5)/36.6,1.15,h0,h1,'arch' if h0>4 else 'rect')
            for (h0,h1) in ((1.2,3.6),(5.0,7.6),(8.6,10.4)): s.win(Bk,1-(cu+du+16.5)/36.6,1.15,h0,h1)
    for t in (0.30,0.40,0.60,0.70):  # recessed porch round-arch windows
        s.win(((-9.5,-11.3),(13.1,-11.3)),t,1.3,1.2,3.8,'arch'); s.win(((-9.5,-11.3),(13.1,-11.3)),t,1.2,5.2,7.8,'arch')
    s.win(((-9.5,-11.3),(13.1,-11.3)),0.5,2.2,0.2,3.8,'door')
    for t in (0.25,0.5,0.75):
        for (h0,h1) in ((1.2,3.6),(5.0,7.6),(8.6,10.4)): s.win(((13.1,3.3),(-9.5,3.3)),t,1.2,h0,h1)
    for seg in (((-16.5,6.6),(-16.5,-14.6)),((20.1,-14.6),(20.1,6.6))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.15,1.2,3.6); s.win(seg,t,1.15,5.0,7.6); s.win(seg,t,1.15,8.6,10.4)
    # Stage 3: materials/refinement
    for u in (-1.8,0.6,3.0,5.4): s.column(u,-15.9,0.8,8.6,0.36)  # stage-5: evenly spaced Ionic tetrastyle, centred 1.8
    s.box(-3.1,6.7,-16.5,-11.3,8.6,9.3,mat='trim')  # entablature
    s.box(-3.1,6.7,-11.55,-11.3,9.5,10.7,mat='trim')  # inscribed stone band, lettering not modelled
    s.box(0.7,2.9,-14.8,-11.3,4.1,4.35,mat='trim'); s.rail(((0.7,-14.7),(2.9,-14.7)),4.35,5.2,n=7)  # balcony over doorway
    for qu in (-16.5,-9.5,13.1,20.1): s.box(qu-0.24,qu+0.24,-14.85,-14.55,0,EAVE,mat='trim')  # decorative quoin strips, pavilion corners
    s.box(1.1,2.5,-14.75,-14.45,11.0,12.5,mat='trim')  # cartouche; lion heads simplified as blocks
    s.box(-0.1,0.7,-14.75,-14.45,11.0,11.9,mat='trim'); s.box(2.9,3.7,-14.75,-14.45,11.0,11.9,mat='trim')
    s.steps(((-16.5,-16.9),(20.1,-16.9)),0.5,w=6.0,top=0.8,n=5)
    s.band(-16.5,20.1,-14.6,6.6,10.65,11.0,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11m/parapet 12.2m from three-story form; Overture height 6.0m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
