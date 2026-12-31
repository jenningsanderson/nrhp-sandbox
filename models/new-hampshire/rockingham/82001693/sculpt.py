#!/usr/bin/env python3
"""Rockingham Hotel (82001693), 401 State St., Portsmouth.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. Five-story brick hotel, 10-bay 105ft State St facade, symmetrical two 5-bay units each with central entrance, copper bay windows 3rd-4th floors, terra-cotta plaques, heavy cornice, attic story with two triangular pediments, striped rusticated basement, paired entrance columns/porticoes, ROCKINGHAM sign band. Two attached brick annexes to north/rear. Photo 1 viewed.
MATCH: REJECTED top 31dfc305 point-in-footprint 607.9m2: that is a north annex block, not the 105ft facade. Chosen named 'Rockingham Hotel' 668b6687, 5 floors, south edge 32.7m = 105ft facade exactly, 877.2m2, dist 35.6m (NRHP point sits in annex). Confident by name+floors+facade length.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 25.3deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="82001693"; NAME="Rockingham Hotel"; GERS="668b6687-2f50-4390-99ea-5fb900e28119"
ANG=25.3; EAVE=17.5; TOTAL=19.6
WALL=[0.4, 0.16, 0.11, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.32, 0.52, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-70.759693373,43.075365855)
FOOTPRINTS=[{'gersId': '668b6687-2f50-4390-99ea-5fb900e28119', 'version': 1, 'outline': [[-70.759778, 43.0751724], [-70.7594143, 43.0752987], [-70.7594934, 43.0754202], [-70.7597077, 43.0753457], [-70.7597615, 43.0754283], [-70.7595298, 43.0755087], [-70.7595852, 43.0755937], [-70.7599157, 43.075479], [-70.7598065, 43.0753114], [-70.759857, 43.0752939], [-70.759778, 43.0751724]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000198ee733a0b051c0eac7cb3f9f89454058a76f3e9ab051c035f74663a3894540c8a1348a9bb051c0993a7e5ea78945403e810b0d9fb051c076b28aeda4894540a2d0b2ee9fb051c0b0d870a2a789454098d5e0229cb051c02088e244aa894540a4213e0b9db051c04ea4ea0dad894540e2cd7575a2b051c07444be4ba9894540723271aba0b051c00b02d0cda3894540bf28417fa1b051c04d0b033ba3894540198ee733a0b051c0eac7cb3f9f894540",-70.759693373,43.075365855)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-15.4,17.3,-16.4,-1.5,0,EAVE,sides='NEW')  # main 5-story block, front v=-16.4
    for i in range(10):  # front wall subdivided per bay x floor so the 10-bay facade reads legibly (no single giant wall triangle)
        for h0,h1 in [(0,3.9),(3.9,7.3),(7.3,10.7),(10.7,14.1),(14.1,EAVE)]:
            s.seg((-15.4+i*3.27,-16.4),(-15.4+(i+1)*3.27,-16.4),h0,h1)
    s.walls(-2.0,18.8,-1.5,8.6,0,13.5)  # east/rear annex
    s.walls(-11.0,18.7,8.6,19.0,0,11.0)  # far north annex (Porter wing area)
    s.box(-15.6,17.5,-16.6,-1.3,EAVE,EAVE+0.5,mat='trim')
    s.box(-2.2,19.0,-1.7,8.8,13.5,13.9,mat='roof')
    s.box(-11.2,18.9,8.4,19.2,11.0,11.4,mat='roof')
#STAGE2
    F=((-15.4,-16.4),(17.3,-16.4))
    for i in range(10):
        u=-13.8+i*3.27; t=(u+15.4)/32.7
        for h0,h1 in [(4.2,6.6),(7.6,10.0),(11.0,13.4),(14.6,16.8)]:
            s.win(F,t,1.05,h0,h1,'rect','roof')  # dark glass, distinct from copper accent
        s.win(F,t,1.1,0.7,3.2,'rect','roof')
    for u in (-7.2,9.0):  # entrances + copper bays + pediments
        t=(u+15.4)/32.7
        s.win(F,t,1.9,0.4,3.6,'door')
        s.walls(u-1.3,u+1.3,-17.3,-16.4,7.2,14.2,mat='accent')
        for h0 in (7.8,11.2): s.win(((u-1.3,-17.3),(u+1.3,-17.3)),0.5,1.7,h0,h0+2.2,'rect','roof')
        s.box(u-1.6,u+1.6,-17.5,-16.2,14.2,14.6,mat='trim')  # copper bay cornice
        s.walls(u-3.2,u+3.2,-16.4,-15.2,EAVE,18.55)  # attic story block over each unit
        s.roof_gable(u-3.2,u+3.2,-16.4,-15.2,18.55,TOTAL,axis='v',over=0.18,gable='trim')  # triangular pediment
        s.win(((u-3.2,-16.4),(u+3.2,-16.4)),0.5,0.9,17.75,18.4,'disc')  # pediment medallion
        for du in (-1.5,-0.9,0.9,1.5): s.column(u+du,-17.2,0.4,3.9,0.16)
        s.box(u-2.2,u+2.2,-17.6,-16.2,3.9,4.4,mat='trim')
        s.steps(F,t,w=3.0,top=0.5,n=3)
    for vseg in [((-15.4,-16.4),(-15.4,-1.5)),((17.3,-16.4),(17.3,-1.5))]:
        for t in (0.2,0.45,0.7,0.9):
            for h0 in (4.2,7.6,11.0,14.6): s.win(vseg,t,1.0,h0,h0+2.2,'rect','roof')
#STAGE3
    for i,h in enumerate((0.0,1.05,2.1,3.15)):  # striped rusticated basement, windows left visible
        s.band(-15.4,17.3,-16.4,-1.5,h,h+0.55,mat='trim' if i%2==0 else 'roof',off=0.05)
    for h in (6.9,10.3,13.7): s.band(-15.4,17.3,-16.4,-1.5,h,h+0.28,mat='trim',off=0.07)  # stringcourses
    s.band(-15.4,17.3,-16.4,-1.5,16.9,17.5,mat='trim',off=0.14)  # heavy cornice
    s.box(-7.5,9.5,-16.58,-16.34,6.82,7.62,mat='trim')  # wide ROCKINGHAM sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.5m/total 19.6m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # red-brick baseColorFactor + pale brick-course texture
if __name__=="__main__":
    main()
