#!/usr/bin/env python3
"""Jackson--Wilson House (12 Red Oak Rd., Wilmington).
Evidence: NPS Text Sec.7 + photos viewed. 1914, 'two-and-one half-story
red brick Tudor Revival style dwelling designed in the English Cotswold
idiom'; 'irregular massing emphasized by projecting bays, steeply sloping
gable roofs pierced by hipped roof dormers'; pair of front projecting
gables (stair hall/dining room) intersecting hipped rear section,
obtuse-angle west living-room wing with octagonal bay, east garage wing
with jerkinhead roof; three tall chimney stacks with decorative pots;
leaded casements, Flemish bond, synthetic slate roof, shed-roof porch.
MATCH: top candidate, exact name, point-in-footprint, score 115,
dist 0 m, area 470.0 m2. Frame ANG=32: u NE, v NW (facade side).
Curved/obtuse plan approximated by the footprint's rectangular blocks;
wing angles are simplified to the frame (uncertainty noted).
Anchor = footprint ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="100000844"; NAME="Jackson--Wilson House"; GERS="d338746d-7785-4253-a1cd-18df74a91603"
ANG=32; EAVE=6.8; TOTAL=11.4
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.5719704375, 39.76584090625)
FOOTPRINTS=[
 {'gersId': 'd338746d-7785-4253-a1cd-18df74a91603', 'version': 2, 'outline': [[-75.5720075, 39.7657769], [-75.5719726, 39.7657428], [-75.571744, 39.7658518], [-75.5717057, 39.765914], [-75.5717929, 39.765947], [-75.5718231, 39.7658972], [-75.5718734, 39.7658748], [-75.5719291, 39.7659466], [-75.5720531, 39.7658769], [-75.5720477, 39.7658676], [-75.5721094, 39.7658336], [-75.5721241, 39.7658562], [-75.5721785, 39.7657879], [-75.5721027, 39.7657511], [-75.5720557, 39.7657532], [-75.5720075, 39.7657769]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000010000000456458c59be452c021c43afa04e2434051cdf6329be452c0e0922ddc03e24340ca6b257497e452c0974a896e07e24340f41b81d396e452c037c64e7809e2434071653f4198e452c012bc218d0ae243403b66eabf98e452c08a0c61eb08e24340f39ce39299e452c04f6a792f08e243405e08837c9ae452c0bfbdc6890ae24340d4049b849ce452c08521174108e2434021d0f46d9ce452c0738813f307e24340fdaebe709de452c0c716ddd506e2434038b066ae9de452c02c38729307e243405c3e92929ee452c01516815605e24340039da4549de452c022b0cd2104e2434063bf828f9ce452c057676b3304e24340456458c59be452c021c43afa04e24340",-75.5719704375,39.76584090625)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.walls(-6,9,-9,3,0,6.2)                                 # hipped rear section
    s.roof_hip(-6,9,-9,3,6.2,10.0,inset=3.2,over=0.35)
    s.walls(-5,-0.5,3,8,0,6.8); s.roof_gable(-5,-0.5,3,8,6.8,10.2,axis="v",over=0.35)   # front projecting gable 1
    s.walls(3.5,8.5,3,8,0,6.8); s.roof_gable(3.5,8.5,3,8,6.8,10.2,axis="v",over=0.35)   # front projecting gable 2
    s.walls(-17.5,-5,-3,6.5,0,5.8)                           # west living-room wing (obtuse, frame-simplified)
    s.roof_gable(-17.5,-5,-3,6.5,5.8,9.2,axis="u",over=0.35)
    s.cyl(-13,6.5,1.9,0,5.8); s.cone(-13,6.5,2.15,5.8,7.6,seg=8)  # two-story octagonal bay
    s.walls(8,11,-4,1.5,0,5.0); s.roof_gable(8,11,-4,1.5,5.0,7.2,axis="u",over=0.3)     # connector bay
    s.walls(10.5,23,-9,0,0,4.6)                              # garage wing, jerkinhead approx. gable+hip end
    s.roof_gable(10.5,22.2,-9,0,4.6,7.6,axis="u",over=0.35)
    s.pyramid(22.4,-4.5,1.1,4.6,4.6,7.3)
def openings(s):
    for u0,u1 in ((-5,-0.5),(3.5,8.5)):                      # facade gable ends, 3 levels, stone surrounds
        W(s,(u0,8),(u1,8),[0.3,0.7],1.25,0.9,3.4); W(s,(u0,8),(u1,8),[0.3,0.7],1.15,4.1,6.2)
        W(s,(u0,8),(u1,8),[0.5],0.85,7.3,8.9,"disc")         # elliptical attic light (approx. disc)
    W(s,(-0.5,6.5),(3.5,6.5),[0.5],1.5,0.15,3.1,"arch")      # arched porch entrance
    W(s,(-17.5,6.5),(-5,6.5),[0.18,0.45,0.78],1.3,1.0,3.6); W(s,(-17.5,6.5),(-5,6.5),[0.3,0.62],1.15,4.0,5.5)
    W(s,(-17.5,-3),(-17.5,6.5),[0.35,0.7],1.3,1.0,3.6)      # west gable end
    W(s,(9,-9),(-6,-9),[0.15,0.38,0.62,0.85],1.25,1.0,3.5); W(s,(9,-9),(-6,-9),[0.25,0.5,0.75],1.15,4.1,6.0)  # rear SE
    W(s,(10.5,0),(23,0),[0.18,0.82],1.15,1.2,3.4)            # garage wing NE side
    W(s,(23,-9),(23,0),[0.5],3.6,0.1,3.3,"door")             # two-bay garage door, NE gable
    W(s,(23,-9),(23,0),[0.28,0.5,0.72],0.85,3.7,4.5)         # clerestory frame windows
    W(s,(23,-9),(10.5,-9),[0.25,0.55,0.85],1.15,1.2,3.4)     # garage SW side
def refine(s):
    for u,v,h in ((1.5,4.5,11.4),(-7.5,1.5,10.8),(10.5,-3,9.6)):  # three tall stacks with pots
        s.chimney(u,v,h-3.2,h-0.55,w=1.05)
        for du in (-0.28,0.28): s.cyl(u+du,v,0.17,h-0.55,h,mat='trim',seg=8)
    s.dormer(-2.75,-6.5,"S",6.9,w=1.15,h=1.4,depth=1.6)      # hipped dormers, rear slope (gable approx.)
    s.dormer(5.5,-6.5,"S",6.9,w=1.15,h=1.4,depth=1.6)
    s.dormer(-11,4.2,"N",6.2,w=1.3,h=1.1,depth=1.5)          # eyebrow dormer, west wing (approx.)
    s.dormer(16.5,-6.8,"S",5.2,w=1.05,h=1.3,depth=1.5)       # garage dormer
    s.roof_shed_v(-0.7,3.7,6.3,8.25,4.15,3.55,over=0.18)     # shed-roof porch between gables
    for u in (-0.35,1.5,3.35): s.column(u,8.0,0.2,3.55,0.13)
    s.rail(((-0.5,8.05),(3.5,8.05)),0.55,1.35,n=9)
    s.band(-6,9,-9,3,0.55,0.85,mat='trim',off=0.1)           # projecting water table
    s.band(-17.5,-5,-3,6.5,0.55,0.85,mat='trim',off=0.1)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Front gables eave 6.8 m, ridges 10.2 m, chimney pots to 11.4 m from 2.5-story steep-roof photos; Overture height 5.82 m is below eaves/ridge, not used. Garage eave 4.6 m, ridge 7.6 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
