#!/usr/bin/env python3
"""Catalina Foothills Estates Job No. 399 House (100003145), 4950 N Calle Colmado, Tucson.
Evidence: 1940 Joesler CFE Job 399 one-story Regional Eclectic L-plan shorter west wing, mortar-washed burnt-adobe walls, low-pitch Mission barrel clay-tile side-gable north facade, ~3ft eave overhang exposed rafters, wood beam lintels/brick sills, steel casements, five-light French entry doors, large fixed picture window, two decorative offset-brick chimneys (one wrought-iron weathervane), south Arizona Room window wall, 1969 parapet east addition subordinate. Section 7 read; Photos stub, text-only.
MATCH: score 90.0 point-in-footprint, area 608.4m2, margin 68 over 139m2 neighbour; L masses shrunk centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34m at -47deg, v depth 18m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100003145"; NAME='Catalina Foothills Estates Job No. 399 House'; GERS="83373358-f3c1-4dc0-b48e-71be975e1176"
ANG=-47; EAVE=3.9; TOTAL=6.1; W=34; D=18
WALL=[0.68, 0.46, 0.32, 1]; ROOF=[0.54, 0.26, 0.16, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-110.93206898,32.29809170)
FOOTPRINTS=[
 {'gersId': '83373358-f3c1-4dc0-b48e-71be975e1176', 'version': 2, 'outline': [[-110.931993, 32.2981058], [-110.9321807, 32.2983349], [-110.9322475, 32.2982958], [-110.9322748, 32.2983291], [-110.9323847, 32.2982648], [-110.9323175, 32.2981828], [-110.9322161, 32.2982422], [-110.9320605, 32.2980523], [-110.9321005, 32.2980289], [-110.9320229, 32.2979341], [-110.9319812, 32.2979585], [-110.9319342, 32.2979012], [-110.9318793, 32.2979333], [-110.9319095, 32.2979702], [-110.9318722, 32.297992], [-110.9319029, 32.2980294], [-110.9319464, 32.298004], [-110.9320178, 32.2980913], [-110.931993, 32.2981058]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000076c6f7c5a5bb5bc0bcdfb25428264040981d3dd9a8bb5bc0b26087d62f264040c7116bf1a9bb5bc05fc4888e2e264040a338ec63aabb5bc0f9f8dfa52f2640409c72e030acbb5bc024c67c8a2d26404043ff0417abbb5bc0671d9fda2a2640408093b76da9bb5bc0bfa4e7cc2c2640402e5915e1a6bb5bc0b17fe893262640407505db88a7bb5bc0a5619dcf25264040e1a76043a6bb5bc07dee5fb422264040289f7994a5bb5bc059880e812326404088c157cfa4bb5bc036b863a021264040715413e9a3bb5bc0d6f1a9ad222640403b55be67a4bb5bc05f1734e3232640404dc34bcba3bb5bc01d3c139a242640400ba30f4ca4bb5bc08d1fcfd325264040ff678302a5bb5bc0e109bdfe242640408d92fc2da6bb5bc06f5c10db2726404076c6f7c5a5bb5bc0bcdfb25428264040",-110.93206898,32.29809170)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: true L-plan (main bar + shorter west wing projecting south, notch SE);
    # north picture-window / French-entry hierarchy; Arizona Room glass on south of main bar.
    pwalls(s,-14,12,0,9,0,3.9); s.roof_gable(-14,12,0,9,3.9,6.0,axis='u',over=0.9)      # main bar, north facade +v
    pwalls(s,-14,-6,-9,0,0,3.6); s.roof_gable(-14,-6,-9,0,3.6,5.3,axis='v',over=0.85)   # shorter west wing, cross-gable
    pwalls(s,12,20,0.5,7.5,0,3.1); flat(s,12,20,0.5,7.5,3.25)                            # 1969 parapet addition, subordinate
    s.band(12,20,0.5,7.5,2.95,3.25,mat='wall',off=0.09)
    # north facade hierarchy: large fixed picture window centre-east, French entry west
    s.win(((-14,9),(12,9)),0.62,4.4,0.75,3.3)                       # picture window
    s.box(-0.3,4.5,9.0,9.2,3.32,3.55,mat='accent')                  # wood beam lintel over picture window
    s.win(((-14,9),(12,9)),0.24,2.0,0.15,3.15,'door')               # five-light French entry doors
    s.box(-9.6,-6.2,9.0,9.2,3.18,3.42,mat='accent')
    s.steps(((-14,9),(12,9)),0.24,w=2.6,top=0.15,n=2)
    for t in (0.06,0.42,0.86,0.96): s.win(((-14,9),(12,9)),t,1.2,1.05,2.9)  # steel casements
    for u in (-12.4,-3.1,8.4,11.0): s.box(u-0.7,u+0.7,9.0,9.16,2.92,3.1,mat='accent')
    # south Arizona Room window wall (notch face of main bar) + west-wing south/west openings
    for t in (0.18,0.42,0.66,0.88): s.win(((-6,0),(12,0)),t,3.2,0.3,3.15)
    for t in (0.3,0.7): s.win(((-14,-9),(-6,-9)),t,1.35,0.9,2.9)
    for t in (0.3,0.7): s.win(((-14,-9),(-14,0)),t,1.25,0.9,2.9)
    s.win(((-6,-9),(-6,0)),0.5,1.5,0.15,2.9,'door')
    for t in (0.3,0.7): s.win(((12,7.5),(20,7.5)),t,1.3,1.0,2.7)
    # exposed rafter tails under deep north eave
    for u in range(-13,12,2): s.box(u-0.07,u+0.07,9.0,9.85,3.62,3.8,mat='accent')
    # two offset-brick chimneys within total height; weathervane stem only above
    s.chimney(-2,4.5,5.0,6.0,0.9); s.chimney(7,4.5,5.0,6.0,0.9)
    s.column(7,4.5,6.0,6.45,0.035,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.1m from nomination stories/dimensions and text proportion; Overture height 3.5823161602020264 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
