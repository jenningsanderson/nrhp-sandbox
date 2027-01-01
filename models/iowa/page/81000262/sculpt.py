#!/usr/bin/env python3
"""Page County Courthouse, Main St. Clarinda (81000262). Evidence: 1885-87, William Foster architect; brick, eclectic Gothic Revival/Italianate; wide lenticular frieze with corbelling below bracketed eaves, medallions on corner pilasters, heavily medieval entrance porches with thick columns/short capitals; varied windows -- rectilinear, triangular, segmental and round-arched with slightly pointed hoods; 1.5-storey NE addition with blocked openings; clock tower removed after 1922. Photo (1977, south and west elevations): pedimented south centre, arched upper windows, entrance stairs, low rooftop monitor, no clock spire. Match: **Reassigned**: index match `e569cf48` (654.4 m2 OSM, 6.0 m from NRHP point) rejected -- south of the square, not the courthouse. Chosen `8db2765c` named Page County Courthouse (826.5 m2, OSM, centroid ~241 m north of NRHP point): cruciform outline on Courthouse Square, Main St. between 15th/17th, main block + north centre projection + south entrance projection. **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '8db2765c-e57f-4108-8b8b-b11c596c33ff', 'version': 1, 'outline': [[-95.0371408, 40.7389076], [-95.03726, 40.7389075], [-95.0372599, 40.738857], [-95.0373597, 40.7388569], [-95.0373596, 40.7386776], [-95.0372653, 40.7386776], [-95.0372652, 40.7386222], [-95.0371827, 40.7386222], [-95.0371317, 40.7386222], [-95.0370767, 40.7386222], [-95.0370767, 40.7386809], [-95.0370406, 40.7386809], [-95.0369744, 40.7386809], [-95.0369745, 40.7388569], [-95.0370732, 40.7388569], [-95.0370733, 40.7389076], [-95.0371408, 40.7389076]]},
]
import math, sys
from pathlib import Path
REF="81000262"; NAME='Page County Courthouse'; GERS="8db2765c-e57f-4108-8b8b-b11c596c33ff"
ANG=0; EAVE=11.5; TOTAL=14.45
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-95.03715714, 40.73875232); CENTER=(-0.8, 1.65)
WKB="010300000001000000110000003a56ce8360c257c007623486945e4440bc5cc47762c257c073a25d85945e4440f1fc587762c257c0d9b5bddd925e44400e6cf01964c257c044f6e6dc925e4440440c851964c257c0d624d3fc8c5e4440a431ff8d62c257c0d624d3fc8c5e4440d9d1938d62c257c0bf8c182c8b5e4440871e8c3361c257c0bf8c182c8b5e44404649a35d60c257c0bf8c182c8b5e4440647cf3765fc257c0bf8c182c8b5e4440647cf3765fc257c005d781188d5e4440f36789df5ec257c005d781188d5e444083b2dfc95dc257c005d781188d5e44404d124bca5dc257c044f6e6dc925e4440b76345685fc257c044f6e6dc925e444082c3b0685fc257c007623486945e44403a56ce8360c257c007623486945e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-17.05,15.4,-8.25,11.55,0,EAVE)  # main block on named outline
    s.walls(-8.65,7.05,11.55,17.1,0,EAVE-0.7)  # north centre projection in outline
    s.roof_hip(-17.05,15.4,-8.25,11.55,EAVE,13.55,inset=8.0,over=0.4)
    s.roof_hip(-8.65,7.05,11.55,17.1,EAVE-0.7,12.9,inset=5.2,over=0.35)
    s.roof_gable(-6.2,4.2,-14.35,-1.5,EAVE,14.05,axis="v",over=0.3)  # south pedimented centre
    s.box(-3.9,1.9,-14.6,-11.2,0,1.15,mat="trim")  # entrance porch podium, south (stage-5)
    s.box(-4.15,2.15,-14.85,-10.95,5.0,5.95,mat="trim")  # medieval porch entablature, deep corbel table
    s.box(-3.9,1.9,-14.6,-11.2,5.95,6.35,mat="wall")  # stepped porch cap
    s.box(-2.6,0.6,-1.6,1.6,EAVE+1.15,14.15,mat="wall")  # low roof monitor (clock tower removed after 1922: no spire)
    s.box(-2.85,0.85,-1.85,1.85,14.15,14.45,mat="roof")
    s.walls(9.2,15.4,5.8,11.55,0,7.6)  # 1.5-storey NE addition, windows blocked
def openings(s):
    S=((15.4,-8.25),(-17.05,-8.25)); W=((-17.05,11.55),(-17.05,-8.25))
    N=((-17.05,11.55),(15.4,11.55)); E=((15.4,-8.25),(15.4,11.55))
    for u in (-14.6,-11.4,-8.2,6.4,9.6,12.8):  # south bays flanking porch
        t=(15.4-u)/32.45
        s.win(S,t,1.25,3.05,6.05,kind="gothic"); s.win(S,t,1.35,7.25,10.65,kind="arch"); s.win(S,t,1.05,0.65,2.05)
    for u in (-4.9,2.9):
        t=(15.4-u)/32.45; s.win(S,t,1.25,3.05,6.05); s.win(S,t,1.35,7.25,10.65,kind="arch")
    s.win(((-6.2,-14.35),(4.2,-14.35)),0.5,1.15,11.85,13.25,kind="arch")  # pediment window
    s.win(((-3.6,-11.2),(1.6,-11.2)),0.5,1.9,1.15,4.55,kind="arch")  # entrance arch
    for u in (-3.45,1.45):  # heavily medieval thick porch columns, short capitals (stage-5)
        s.column(u,-14.3,1.15,4.45,r=0.6)
        s.box(u-0.72,u+0.72,-15.02,-13.58,0,1.15,mat="trim")  # heavy pedestal
        s.box(u-0.68,u+0.68,-14.98,-13.62,4.45,5.0,mat="trim")  # short block capital
    s.win(((-3.9,-11.2),(-3.9,-14.6)),0.5,1.5,1.6,4.6,kind="arch")  # porch side arches
    s.win(((1.9,-14.6),(1.9,-11.2)),0.5,1.5,1.6,4.6,kind="arch")
    s.brackets(((2.0,-14.92),(-4.0,-14.92)),5.05,n=9)  # porch corbelling
    s.steps(((-3.9,-14.6),(1.9,-14.6)),0.5,w=4.6,top=1.15,n=5)
    for v in (-4.8,-0.8,3.2,7.2):  # west elevation (photo)
        t=(11.55-v)/19.8
        s.win(W,t,1.3,3.05,6.05,kind="arch"); s.win(W,t,1.35,7.25,10.65,kind="gothic"); s.win(W,t,1.05,0.65,2.05)  # varied hoods
    for u in (-13.5,-9.5,9.5,13.0):
        t=(u+17.05)/32.45; s.win(N,t,1.25,3.05,6.05); s.win(N,t,1.35,7.25,10.65,kind="arch")
    for u in (-5.5,-1.0,3.5):
        s.win(((-8.65,17.1),(7.05,17.1)),(u+8.65)/15.7,1.3,3.05,6.05)
        s.win(((-8.65,17.1),(7.05,17.1)),(u+8.65)/15.7,1.35,7.25,10.4,kind="arch")
    for v in (-4.8,-0.8,3.2):
        t=(v+8.25)/19.8; s.win(E,t,1.25,3.05,6.05); s.win(E,t,1.35,7.25,10.65,kind="arch")
def refinement(s):
    s.band(-17.05,15.4,-8.25,11.55,0,2.35,mat="trim",off=0.11)  # rusticated basement
    for h in (2.35,6.55): s.band(-17.05,15.4,-8.25,11.55,h,h+0.32,off=0.1)
    s.band(-17.05,15.4,-8.25,11.55,10.4,10.78,mat="wall",off=0.17)  # corbel table (stage-5)
    s.band(-17.05,15.4,-8.25,11.55,10.78,11.22,off=0.14)  # wide lenticular frieze
    s.brackets(((15.4,-8.38),(-17.05,-8.38)),11.48,n=34)  # bracketed eaves, all elevations
    s.brackets(((-17.18,11.55),(-17.18,-8.25)),11.48,n=21)
    s.brackets(((-17.05,11.68),(15.4,11.68)),11.48,n=34)
    s.brackets(((15.53,-8.25),(15.53,11.55)),11.48,n=21)
    for u,v in ((-17.05,-8.25),(-17.05,11.55),(15.4,-8.25),(15.4,11.55)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,EAVE,mat="wall")  # corner pilasters
        s.box(u-0.34,u+0.34,v-0.68,v+0.68,8.95,9.65,mat="trim")  # pilaster medallion band
    for u in (-17.05,15.4):  # corner medallions, south face (stage-5)
        s.win(((u+0.55,-8.82),(u-0.55,-8.82)),0.5,0.8,8.9,9.7,kind="disc")
    for v in (-8.25,11.55):  # corner medallions, west face
        s.win(((-17.62,v+0.55),(-17.62,v-0.55)),0.5,0.8,8.9,9.7,kind="disc")
    s.win(((15.4,11.55),(15.4,5.8)),0.5,1.15,3.0,5.8)  # NE addition blocked openings
    s.win(((9.2,11.55),(15.4,11.55)),0.5,1.15,3.0,5.8)
    s.chimney(11.5,8.5,11.8,13.9,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (medieval porch, frieze/corbelling/medallions, varied hoods) held pending re-judge; NE addition merged into main massing; clock tower removed after 1922 (low monitor only, no spire).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
