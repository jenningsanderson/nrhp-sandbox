#!/usr/bin/env python3
"""Tip-Top House (82001673), Mt. Washington State Park, Sargent's Purchase, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). Tip-Top House 1853/1861: 1.5-story 84x28ft rectangular rough native stone+wood-frame, 6ft battered fieldstone rubble walls deeply recessed joints, sharply pitched wood-shingle gable ridge E-W, south slope 8 diamond skylights, north slope 2 skylights + long wood-shingle shed dormer 8 6-light sash + small brick chimney 1/3 from west, south wall 5 squarish small-pane windows, north 4+2 infilled, west wood-shingle gable end door near south corner + upper centered door-like opening flanked east by window. West/north photo viewed.
MATCH: Top c0cf4fb4 score41.2 dist23.8m area233.6 name-sim 1.00 'Tip Top House', 26.4x8.8m = 84x28ft nomination. REJECT 4930090a Sherman Adams Summit Building 1579.6m2 dist4.2m (wrong identity, modern summit building). Confident. Anchor = footprint ring vertex-mean, never NRHP point [-71.30344425499999, 44.27072441100006].
Frame: u width 26.5m at -49deg, v depth 9.0m. Heights eave 2.4m/total 6.8m from nomination form/photo proportion (Overture height None not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001673"; NAME="Tip-Top House"; GERS="c0cf4fb4-0367-4d3f-9f5a-a048b47bf3c6"
ANG=-49; EAVE=2.4; TOTAL=6.8; W=26.5; D=9.0
WALL=[0.45, 0.42, 0.4, 1]; ROOF=[0.5, 0.46, 0.4, 1]; ACCENT=[0.55, 0.3, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-71.303569000,44.270446440)
FOOTPRINTS=[
 {'gersId': 'c0cf4fb4-0367-4d3f-9f5a-a048b47bf3c6', 'version': 1, 'outline': [[-71.303446, 44.2703964], [-71.303661, 44.2705777], [-71.3037452, 44.2705265], [-71.3035302, 44.2703453], [-71.3034626, 44.2703863], [-71.303446, 44.2703964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000008786c5a86bd351c0637a67599c22464086048c2e6fd351c07143424aa22246404914b58f70d351c0c619c39ca02246404b96ee096dd351c04c10bfac9a224640c9a365ee6bd351c0aae4ad049c2246408786c5a86bd351c0637a67599c224640",-71.303569000,44.270446440)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: re-centred on the footprint (u -15.9..10.6,
    # v -5..4; model was shifted ~2.6m along u), north dormer slimmed,
    # skylights flush diamond panes in the roof slopes (not boxes).
    # Nomination 84x28ft = 25.6x8.5m centred at (-2.65,-0.5).
    def P3(p,h):
        x,y=s.T(*p); return [x,h,-y]
    s.walls(-15.45,10.15,-4.75,3.75,0,2.4)  # battered stone walls (approx vertical)
    s.roof_gable(-15.45,10.15,-4.75,3.75,2.4,6.8,axis='u',over=0.25,gable='trim')
    # long north shed dormer, slimmed: lower body, thinner roof
    s.walls(-10.5,5.5,1.4,3.85,3.9,5.0,mat='trim')
    s.roof_shed_v(-10.5,5.5,1.1,3.95,5.45,5.05,over=0.15)
    s.chimney(-7.15,1.3,5.0,7.3,w=0.65,mat='accent')  # brick stove chimney, 1/3 from west
    for i in range(5):  # south wall windows
        u=-12.65+i*5.0; s.win(((10.15,-4.75),(-15.45,-4.75)),(10.15-u)/25.6,0.95,0.9,1.9,'rect')
    for i in range(4):  # north wall windows
        u=-11.65+i*6.0; s.win(((-15.45,3.75),(10.15,3.75)),(u+15.45)/25.6,0.95,0.9,1.9,'rect')
    for i in range(8):  # north dormer 6-light sash, smaller and regular
        u=-9.15+i*1.95; s.win(((u-0.45,3.85),(u+0.45,3.85)),0.5,0.72,4.05,4.9,'rect')
    s.win(((-15.45,-1.7),(-15.45,-4.1)),0.5,1.0,0.1,2.1,'door')  # west door near south corner
    s.win(((-15.45,0.7),(-15.45,-1.7)),0.5,1.0,2.7,4.6,'door')  # upper west opening
    s.win(((-15.45,2.9),(-15.45,1.1)),0.5,0.85,3.0,4.3,'rect')
    def skylight(u,vc,side):
        # flush diamond pane in the slope: ridge v=-0.5 z=6.8,
        # eaves v=-4.75/3.75 z=2.4; offset 0.06 along slope normal
        slope=4.4/4.25
        def pt(du,dv):
            v=vc+dv; z=6.8-slope*abs(v+0.5)+0.07
            return P3((u+du,v),z)
        pts=[pt(0,-0.62*side),pt(0.46,0),pt(0,0.62*side),pt(-0.46,0)]
        s.B.g.triangle('accent',pts[0],pts[1],pts[2])
        s.B.g.triangle('accent',pts[0],pts[2],pts[3])
        # trim cross mullion along the slope
        s.B.g.quad('trim',pt(-0.045,-0.62*side),pt(0.045,-0.62*side),
                   pt(0.045,0.62*side),pt(-0.045,0.62*side))
    for i in range(8):  # south slope: 8 diamond skylights
        skylight(-13.65+i*3.1,-2.85,-1)
    for u in (-13.4,8.2):  # north slope: 2 skylights flanking dormer
        skylight(u,1.85,1)
    s.band(-15.45,10.15,-4.75,3.75,0,0.55,mat='accent',off=0.1)  # battered base
    s.band(-15.45,10.15,-4.75,3.75,0.55,0.95,mat='accent',off=0.05)
    s.steps(((-15.45,-1.7),(-15.45,-4.1)),0.5,w=1.4,top=0.35,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4m/total 6.8m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
