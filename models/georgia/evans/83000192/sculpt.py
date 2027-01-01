#!/usr/bin/env python3
"""Daniel, Dr. James W., House (83000192), 102 N. Newton St., Claxton.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. Dr. James W. Daniel House (1910): 1.5-story Georgian Revival cottage with Craftsman influence, central hall, wrap-around porch front/south/north with square wooden columns and Craftsman balustrade, carport on north side, brick pier foundation (5ft at rear, lattice between piers), heart-pine weatherboarding, asbestos shingle roof, double doors with oval beveled glass, double-hung sash with decorative glass, four fireplaces. Photo 1 (front view, photographer facing southwest) viewed.
MATCH: Nearest candidate 12.7m, score 27.3, area 117.6m2, 16.2x7.3m main block (porch/carport outside footprint, modelled beyond it and flagged); 240.2m2 candidate at 27.8m and 197.7m2 at 29.2m rejected by distance. Assumptive, identity_held; footprint likely main-block-only.
Frame: u width 16.2m at 358.5deg, v depth 7.3m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83000192"; NAME="Daniel, Dr. James W., House"; GERS="c019d288-694a-4811-86b5-1b9652ab39fd"
ANG=358.5; EAVE=3.4; TOTAL=6.2; W=16.2; D=7.3
WALL=[0.84, 0.80, 0.72, 1]; ROOF=[0.42, 0.42, 0.43, 1]; ACCENT=[0.3, 0.34, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-81.9053392,32.16348925)
FOOTPRINTS=[{'gersId': 'c019d288-694a-4811-86b5-1b9652ab39fd', 'version': 4, 'outline': [[-81.9052545, 32.1634544], [-81.9052524, 32.1635202], [-81.9054239, 32.1635241], [-81.905426, 32.1634583], [-81.9052545, 32.1634544]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a30392b0ef7954c09331e312ec1440400828c3a7ef7954c0219edb3aee14404013e11577f27954c0cdcd925bee144040aebce47ff27954c040619a33ec144040a30392b0ef7954c09331e312ec144040",-81.9053392,32.16348925)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-6.5,3.4),(6.5,3.4)); Bk=((6.5,-3.4),(-6.5,-3.4)); Lf=((-6.5,-3.4),(-6.5,3.4)); Rt=((6.5,3.4),(6.5,-3.4))
def build():
    # stage-5: shorten elongated block, enlarge wrap porch+carport, fix square-column box order
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.5,6.5,-3.4,3.4,0.6,EAVE)
    s.roof_hip(-6.5,6.5,-3.4,3.4,EAVE,5.6,2.8,over=0.5)
    s.box(-7.6,7.6,3.4,6.3,0.6,0.95,mat='trim'); s.roof_shed_v(-7.6,7.6,3.4,6.5,3.45,2.95)
    s.box(-7.6,-6.5,-1,3.4,0.6,0.95,mat='trim'); s.box(6.5,7.6,-1,3.4,0.6,0.95,mat='trim')
    s.roof_shed_u(-7.8,-6.3,-1,3.4,2.95,3.45); s.roof_shed_u(6.3,7.8,-1,3.4,3.45,2.95)
    s.box(7.6,11.8,0.8,6.3,0.6,0.9,mat='trim'); s.roof_shed_v(7.6,12.0,0.6,6.5,3.25,2.85)  # north carport, enlarged
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.1,1.35,3.05)
    s.win(F,0.5,1.7,0.95,3.05,'door'); s.win(F,0.5,0.8,2.0,2.85,'disc')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.35,3.05)
    for t in (0.25,0.75): s.win(Bk,t,1.0,1.35,3.05)
    for u in (-7.3,-4.4,-1.6,1.6,4.4,7.3):
        s.box(u-0.17,u+0.17,5.83,6.17,0.95,3.0,mat='trim')
    for v in (-0.6,1.6):
        s.box(-7.47,-7.13,v-0.17,v+0.17,0.95,3.0,mat='trim'); s.box(7.13,7.47,v-0.17,v+0.17,0.95,3.0,mat='trim')
    s.rail(((-7.6,6.1),(7.6,6.1)),1.0,1.9,n=19)
    for u,v in ((11.5,1.1),(11.5,5.9)): s.column(u,v,0.9,2.9,0.15)
    s.dormer(-3.2,2.0,'S',3.9,w=1.3,h=1.15,depth=1.2); s.dormer(3.2,2.0,'S',3.9,w=1.3,h=1.15,depth=1.2)
    s.chimney(-4.8,-0.8,4.6,6.2,0.7); s.chimney(4.8,-0.8,4.6,6.2,0.7)
    s.band(-6.5,6.5,-3.4,3.4,0,0.6,mat='accent',off=0.06)
    s.steps(((-7.6,6.3),(7.6,6.3)),0.5,w=3.0,top=0.95,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
