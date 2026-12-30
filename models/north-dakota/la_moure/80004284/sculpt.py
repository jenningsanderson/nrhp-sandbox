#!/usr/bin/env python3
"""La Moure County Courthouse (1907-09), La Moure.
Evidence read/viewed: thematic nomination description + Photos PDF pp.1-6
(1980): brown brick over concrete-finished basement, sandstone columns/window
arches; arched first-floor windows hooded with corbeled arch surround +
exaggerated keystone, second-floor windows lentiled between single pilasters;
front facade paired Corinthian columns, paired stone pilasters, two-story
entrance surround with ornate hood; tall octagonal dome tower, paired columns
at each angle, dentiled entablature, recessed pediment, keystone-arched
double-hung windows each tower wall, metal-covered dome with bull's-eye window
each vault plane, exaggerated ribbing, ball finial. Photos: front from
southeast (portico south), rear/side from northeast, pedimented end pavilions,
low hipped roof. Match: point-in-footprint 755.1m2, detailed outline.
Anchor = ring vertex-mean. Frame u east, v north; front south (-v).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="80004284"; NAME='La Moure County Courthouse'; GERS="8d5e94d5-d202-420c-9195-44ca7344a316"
ANG=0; EAVE=9.6; TOTAL=18.4
WALL=[0.55, 0.38, 0.28, 1]; ROOF=[0.25, 0.27, 0.3, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.291533255,46.36238236)
FOOTPRINTS=[
 {"gersId": "8d5e94d5-d202-420c-9195-44ca7344a316", "version": 2, "outline": [[-98.2913389, 46.3622836], [-98.2913374, 46.3623386], [-98.2913025, 46.3623381], [-98.2913, 46.3624224], [-98.2913349, 46.3624229], [-98.2913334, 46.3624762], [-98.2914603, 46.362478], [-98.2914598, 46.3624982], [-98.2915992, 46.3625001], [-98.2915998, 46.3624799], [-98.2917293, 46.3624816], [-98.2917308, 46.3624283], [-98.2917621, 46.3624288], [-98.2917646, 46.3623445], [-98.2917333, 46.362344], [-98.2917349, 46.362289], [-98.2916053, 46.3622872], [-98.2916061, 46.3622612], [-98.2914666, 46.3622593], [-98.2914659, 46.3622853], [-98.2913389, 46.3622836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000005ee3e94ba59258c046f01a4f5f2e474082469f45a59258c00a8a7a1c612e47408eaf3db3a49258c022cc4818612e4740ca54c1a8a49258c03eab71db632e4740bdeb223ba59258c02669a3df632e4740e14ed834a59258c0084ac09e652e474045251a49a79258c07fc2d9ad652e474051460147a79258c0efed4c57662e47408be2b08fa99258c0fb253d67662e47404a213592a99258c08afac9bd652e47403db25eb1ab9258c06db30ccc652e4740194fa9b7ab9258c08bd2ef0c642e4740966df13aac9258c074902111642e47405ac86d45ac9258c057b1f84d612e4740dea925c2ab9258c06ff3c649612e474084a6dbc8ab9258c0ab59677c5f2e4740c7b546a9a99258c034e14d6d5f2e47401ab4a1aca99258c00b4e33935e2e474016b88663a79258c0ff1543835e2e47408d199760a79258c029a95d5d5f2e47405ee3e94ba59258c046f01a4f5f2e4740",-98.291533255,46.36238236)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-15.6,15.6,-10.9,10.9,0,2.2,mat="trim")      # concrete basement
    s.walls(-15.4,15.4,-10.7,10.7,2.2,9.6)             # brown-brick main block
    s.walls(-17.8,-15.4,-4.5,4.5,2.2,9.6)              # end pavilions (footprint bumps)
    s.walls(15.4,17.8,-4.5,4.5,2.2,9.6)
    s.roof_hip(-14.6,14.6,-10.2,10.2,9.6,11.5,inset=7.0,over=0.35)  # hip shrunk/lowered so pavilions+portico read
    s.roof_gable(-17.8,-15.4,-4.5,4.5,9.6,12.0,axis="u",over=0.3)  # end pediments
    s.roof_gable(15.4,17.8,-4.5,4.5,9.6,12.0,axis="u",over=0.3)
    # open south portico: no solid fill; entablature + pediment proud of hip
    s.box(-5.7,5.4,-14.05,-13.25,9.2,9.95,mat="trim")  # portico entablature
    s.box(-5.7,-5.15,-13.9,-10.6,9.2,9.95,mat="trim"); s.box(4.85,5.4,-13.9,-10.6,9.2,9.95,mat="trim")
    s.roof_gable(-5.5,5.2,-13.9,-10.5,9.95,12.1,axis="v",over=0.28)  # portico pediment
    s.walls(-5.1,5.6,10.7,13.0,2.2,8.2)                # north centre projection
    s.roof_gable(-5.1,5.6,10.7,13.0,8.2,10.2,axis="v",over=0.3)
def identity(s):
    for u in (-13.5,-10,-6.8,6.8,10,13.5):             # arched 1st + lentiled 2nd, S/N
        s.win(((-15.4,-10.7),(15.4,-10.7)),(u+15.4)/30.8,1.35,3.0,5.9,"arch")
        s.win(((-15.4,-10.7),(15.4,-10.7)),(u+15.4)/30.8,1.25,6.7,8.9)
        s.win(((15.4,10.7),(-15.4,10.7)),(15.4-u)/30.8,1.35,3.0,5.9,"arch")
        s.win(((15.4,10.7),(-15.4,10.7)),(15.4-u)/30.8,1.25,6.7,8.9)
    for v in (-2.8,0,2.8):                             # end pavilion windows
        s.win(((17.8,4.5),(17.8,-4.5)),(4.5-v)/9,1.3,3.0,5.9,"arch")
        s.win(((17.8,4.5),(17.8,-4.5)),(4.5-v)/9,1.2,6.7,8.9)
        s.win(((-17.8,-4.5),(-17.8,4.5)),(v+4.5)/9,1.3,3.0,5.9,"arch")
        s.win(((-17.8,-4.5),(-17.8,4.5)),(v+4.5)/9,1.2,6.7,8.9)
    for u in (-4.6,-3.4,3.4,4.6):                      # paired portico columns
        s.column(u,-13.65,2.2,9.2,0.32,mat="trim")
    for u in (-11.75,-8.4,0,8.4,11.75):                # pilasters between 2nd-floor windows
        s.box(u-0.15,u+0.15,-10.84,-10.66,6.5,9.15,mat="trim")
        s.box(u-0.15,u+0.15,10.66,10.84,6.5,9.15,mat="trim")
    s.win(((-15.4,-10.7),(15.4,-10.7)),0.5,2.0,2.2,6.3,"arch")   # two-story entrance on back wall, behind columns
    for u in (-2.3,2.3): s.column(u,-10.88,2.2,8.9,0.2,mat="trim")  # paired entrance pilasters
    s.box(-1.7,1.7,-11.05,-10.62,6.55,6.95,mat="trim")  # ornate entrance hood
    s.roof_gable(-1.7,1.7,-11.1,-10.55,6.95,7.65,axis="v",over=0.1)
    s.win(((5.6,13.0),(-5.1,13.0)),0.5,1.8,2.2,5.6,"door")
    for u in (-12,-8,-4,0,4,8,12):                     # basement windows
        s.win(((-15.6,-10.9),(15.6,-10.9)),(u+15.6)/31.2,1.1,0.7,1.9)
    # octagonal dome tower
    import math
    octpts=[(3.15*math.cos(math.radians(22.5+45*i)),3.15*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    s.prism(octpts,11.0,14.9,mat="wall")                # narrow tall drum, clear of hip ridge 11.5
    for i in range(8):
        a=octpts[i]; b=octpts[(i+1)%8]
        s.win((b,a),0.5,0.8,12.5,14.55,"arch")          # keystone-arched tower windows
        for d in (-0.3,0.3):                           # paired angle columns
            ang=math.radians(22.5+45*i)+d/3.15
            s.column(3.22*math.cos(ang),3.22*math.sin(ang),11.6,14.9,0.11,mat="trim")
def finish(s):
    s.band(-15.4,15.4,-10.7,10.7,9.15,9.65,mat="trim",off=0.12)  # main cornice
    s.band(-15.6,15.6,-10.9,10.9,2.05,2.35,mat="trim",off=0.08)  # basement water table
    s.cyl(0,0,3.5,14.9,15.35,mat="trim",seg=8)          # dentiled entablature ring
    for i in range(24):                                 # dentils under ring
        a=math.radians(15*i); s.box(3.32*math.cos(a)-0.11,3.32*math.cos(a)+0.11,3.32*math.sin(a)-0.11,3.32*math.sin(a)+0.11,14.62,14.92,mat="trim")
    s.cyl(0,0,3.38,15.35,15.85,mat="roof",seg=8)        # bulbous dome: flared skirt
    s.cone(0,0,3.55,15.7,17.55,mat="roof",seg=8)
    s.cone(0,0,2.05,17.15,18.05,mat="roof",seg=8)
    s.cyl(0,0,3.58,15.82,15.98,mat="accent",seg=8)      # dome ribbing bands following vault planes
    s.cyl(0,0,2.72,16.62,16.76,mat="accent",seg=8)
    for seg in [((-0.6,-2.95),(0.6,-2.95)),((0.6,2.95),(-0.6,2.95)),((2.95,-0.6),(2.95,0.6)),((-2.95,0.6),(-2.95,-0.6))]:
        s.win(seg,0.5,0.55,15.95,16.5,"disc")           # inset bull's-eye on each cardinal vault plane
    s.cyl(0,0,0.13,17.95,18.2,mat="trim",seg=8)         # ball finial
    s.cyl(0,0,0.34,18.12,18.42,mat="trim",seg=10)
    s.cone(0,0,0.3,18.3,18.5,mat="trim",seg=10)
    s.steps(((-5.5,-13.5),(5.2,-13.5)),0.5,w=3.4,top=2.2,n=6)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement + two tall floors to eave 9.6m, hip ridge 11.5m, octagonal dome tower to finial 18.4m from 1980 photos; Overture height 7.62m is a mean. Footprint 35.7x26.6m with end pavilions + centre projections.',photo_credit='NRHP nomination Photos PDF (Kurt Schweigert, 1980)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
