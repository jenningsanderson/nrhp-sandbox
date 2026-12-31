#!/usr/bin/env python3
"""Northern Pacific Railway Depot (76000681), 219 Sixth St., Wallace, Idaho.
Evidence read/viewed: 1901 two-story brick-and-concrete Chateau-style depot: cut-stone banding, brick first story, stuccoed concrete second story, pent roof between stories on south and east, three-story tower at southeast corner with conical roof and finial, doors with transoms south and east, sash windows with brick segmental arches, 6/1 second-story lights, tower third story small paired sash, wood coping on modillions, Tudoresque vertical molding. Photo: steep hip roof, round-corner tower with conical cap, pent-roof awning over platform facade, chimney.
MATCH: Chosen top candidate score 49, dist 7.2 m, name 'Northern Pacific Depot Railroad Museum', area 230.1 m2. Rejected Sixth Street Melodrama candidate (road-name only, 66.6 m). Footprint is rotated approx. 46 degrees; model frame follows footprint long axis, tower at the +u/-v corner (southeast in text terms).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 46 deg, W=15.5m D=11.0m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000681"; NAME='Northern Pacific Railway Depot'; GERS="061ab259-27f9-420c-bb42-04dc1b78c832"
ANG=46; EAVE=6.4; TOTAL=10.6; W=15.5; D=11.0
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.28, 0.22, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-115.9236042,47.47324173)
FOOTPRINTS=[
 {'gersId': '061ab259-27f9-420c-bb42-04dc1b78c832', 'version': 2, 'outline': [[-115.9234176, 47.4732568], [-115.9235468, 47.473337], [-115.9236423, 47.4732664], [-115.9236759, 47.4732616], [-115.9236989, 47.4732497], [-115.9237042, 47.4732257], [-115.9236901, 47.4732126], [-115.9236742, 47.4732042], [-115.9235744, 47.4731465], [-115.9234176, 47.4732568]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000004023224619fb5cc0084ec7ad93bc4740d49409641bfb5cc04e7e8b4e96bc4740f1ec97f41cfb5cc0d8254ffe93bc47409ea685811dfb5cc0f0390bd693bc47407ab6fde11dfb5cc0c02b387293bc4740628b38f81dfb5cc03890e4a892bc4740e5c814bd1dfb5cc00e87003b92bc47402c4a647a1dfb5cc038aa89f491bc474010dbccd71bfb5cc0c2db831090bc47404023224619fb5cc0084ec7ad93bc4740",-115.9236042,47.47324173)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: tower r=1.65m seated at SE corner, cone+finial to exactly
    # 10.6m total; brick first story, stucco (trim) upper stories.
    cx,cy=W2-1.15,-D2+1.15
    s.walls(-W2,W2,-D2,D2,0,3.3)                    # brick first story
    s.walls(-W2,W2,-D2,D2,3.3,EAVE,mat='trim')      # stuccoed concrete second story
    s.roof_hip(-W2,W2,-D2,D2,EAVE,9.3,3.2,over=0.45)
    s.cyl(cx,cy,1.65,0,3.3,mat='wall',seg=16)
    s.cyl(cx,cy,1.65,3.3,7.55,mat='trim',seg=16)    # stucco tower upper
    s.cyl(cx,cy,1.84,7.38,7.66,mat='accent',seg=16) # wood coping ring
    s.cone(cx,cy,1.98,7.6,10.25,mat='roof',seg=16)
    s.cyl(cx,cy,0.09,10.2,TOTAL,mat='accent',seg=8) # finial to 10.6m
    for t in (0.16,0.42): s.win(((-W2,-D2),(W2,-D2)),t,1.15,0.2,2.9,'door')
    for t in (0.62,0.78): s.win(((-W2,-D2),(W2,-D2)),t,1.0,1.0,2.9)
    for t in (0.14,0.3,0.46,0.62,0.78): s.win(((-W2,-D2),(W2,-D2)),t,0.95,3.9,5.9)
    for t in (0.3,0.62):
     s.win(((W2,-D2),(W2,D2)),t,1.1,0.2,2.9,'door'); s.win(((W2,-D2),(W2,D2)),t,0.95,3.9,5.9)
    for t in (0.25,0.5,0.75): s.win(((-W2,D2),(W2,D2)),t,0.95,3.9,5.9)
    # tower sash seated on cylinder chords (south + east faces)
    for t in (0.35,0.65):
     s.win(((cx-1.5,cy-1.55),(cx+1.5,cy-1.55)),t,0.55,6.55,7.3)
     s.win(((cx+1.55,cy-1.5),(cx+1.55,cy+1.5)),t,0.55,6.55,7.3)
     s.win(((cx-1.5,cy-1.55),(cx+1.5,cy-1.55)),t,0.6,3.9,5.9)
    for du,dy in ((-0.75,-1.47),(0,-1.65),(0.75,-1.47)): s.box(cx+du-0.06,cx+du+0.06,cy+dy-0.05,cy+dy+0.07,6.35,7.38,mat='accent')  # Tudoresque molding
    s.brackets(((cx-1.5,cy-1.62),(cx+1.5,cy-1.62)),7.38,n=7)  # modillions under coping
    s.band(-W2,W2,-D2,D2,3.25,3.55,mat='accent')
    s.band(-W2,W2,-D2,D2,0.0,0.7,mat='trim')  # cut-stone banding
    s.roof_shed_v(-W2,W2,-D2-1.5,-D2,3.0,3.65,over=0.15)  # pent roofs
    s.B.roof_quad('roof',(s.T(W2,-D2-0.15),3.65),(s.T(W2,D2+0.15),3.65),(s.T(W2+1.65,D2+0.15),3.0),(s.T(W2+1.65,-D2-0.15),3.0))  # east pent roof
    s.chimney(-4.5,1.5,7.6,9.9,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
