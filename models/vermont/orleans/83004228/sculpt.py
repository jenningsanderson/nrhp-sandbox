#!/usr/bin/env python3
"""Goodrich Memorial Library (83004228), Newport, Orleans County, VT.
Evidence: 3x3-bay 2.5-story hip-roofed brick Queen Anne-Romanesque library, prominent round corner tower, projecting central pavilions front (south) and west, granite foundation/watertable/stringcourses.
Evidence: Entrance in central pavilion recessed behind round granite arch with radiating voussoirs and dated imposts, Goodrich Memorial plaque, patterned brick band and semicircular window above.
Evidence: Tower band of 1/1 windows each floor between granite stringcourses, polygonal brick band and bracketed cornice below polygonal roof; rear ten tall narrow first-floor windows, five-bay second floor. Photos front/tower and rear.
Match: Chosen bb82330e score40.7 name-sim 1.00 dist24.3m; rejected point-in 65fece56 (score90) and 48e00525 as adjacent Main St commercial blocks, 63893fe7 as Dickerman House.
Footprint problem: reassigned: NRHP point falls in unnamed neighbour 65fece56 east; chosen named footprint bb82330e includes tower/pavilion plan
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 24 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import math, sys
from pathlib import Path
REF="83004228"; NAME='Goodrich Memorial Library'; GERS="bb82330e-bd26-438b-8b9b-824eb486228d"
ANG=24; EAVE=8.6; TOTAL=14.8
WALL=[0.52, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.34]; ACCENT=[0.17, 0.21, 0.26]; TEXTURE="brick"
ANCHOR=(-72.21021232105262, 44.93578488421053)
FOOTPRINTS=[
 {'gersId': 'bb82330e-bd26-438b-8b9b-824eb486228d', 'version': 1, 'outline': [[-72.210275, 44.9358685], [-72.2103136, 44.9358564], [-72.210277, 44.9357982], [-72.2102912, 44.9357937], [-72.2102665, 44.9357546], [-72.2102511, 44.9357594], [-72.2102248, 44.9357178], [-72.2102408, 44.9357127], [-72.2102408, 44.9356928], [-72.2102241, 44.9356799], [-72.2102019, 44.9356747], [-72.2101831, 44.9356795], [-72.2101711, 44.9356909], [-72.2100211, 44.935738], [-72.2100954, 44.9358565], [-72.2101315, 44.9359151], [-72.2101612, 44.9359057], [-72.2101747, 44.9359272], [-72.2102892, 44.9358912], [-72.210275, 44.9358685]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000a60a4625750d52c0a46dfc89ca774640dc792cc7750d52c04be07b24ca7746407786a92d750d52c0ed53443cc8774640bea83869750d52c0c3a68416c8774640713c9f01750d52c0710a86cec6774640ac9c07c1740d52c059f6c9f6c6774640b933b852740d52c07da4d299c57746403b12d495740d52c0d7790a6fc57746403b12d495740d52c0248d1bc8c47746403095c84f740d52c02403e55bc4774640a783abf2730d52c0e9184630c4774640002bd1a3730d52c0d1048a58c47746401e447c71730d52c018552bb8c477464014fe56fc700d52c0eecf4543c67746409002fa33720d52c0e09f5225ca774640011764cb720d52c0922ae510cc774640d738f647730d52c0ebd10ac2cb77464095bc9580730d52c0ebb76576cc774640ee2cd560750d52c09e4e6848cb774640a60a4625750d52c0a46dfc89ca774640",-72.21021232105262,44.93578488421053)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-4,11.5,-10.5,10.5,0,8.6); s.roof_hip(-4,11.5,-10.5,10.5,8.6,12.0,inset=6.0)
    s.walls(1,8,10.5,13.2,0,10.0); s.roof_gable(1,8,10.5,13.2,10.0,12.2,axis="v")
    s.cyl(-3.6,-9.2,2.9,0,10.2,mat="wall",seg=12); s.cone(-3.6,-9.2,3.3,10.2,14.8,seg=12)
    s.walls(-6.2,-4,-2,5,0,8.2); s.roof_gable(-6.2,-4,-2,5,8.2,10.2,axis="u")
    # openings / identity
    s.win(((1,13.2),(8,13.2)),0.5,2.1,0.3,4.2,"arch")
    W(((1,13.2),(8,13.2)),(0.32,0.68),1.1,5.6,8.2)
    s.win(((1,13.2),(8,13.2)),0.5,1.6,8.7,10.1,"arch")
    for u in (-2,0,9.5):
        W(((-4,10.5),(11.5,10.5)),((u+4)/15.5,),1.15,1.2,4.0); W(((-4,10.5),(11.5,10.5)),((u+4)/15.5,),1.15,5.6,8.1)
    # rear: five symmetrical pairs of tall narrow windows under five bays
    for tc in (0.1,0.3,0.5,0.7,0.9):
        W(((-4,-10.5),(11.5,-10.5)),(tc-0.035,tc+0.035),0.7,1.2,4.1)
        W(((-4,-10.5),(11.5,-10.5)),(tc,),1.15,5.6,8.1)
    # tower: band of three 1/1 windows per floor between stringcourses
    for h0 in (1.2,5.0,8.4):
        for deg in (-52,0,52):
            a=math.radians(deg); cx,cy=-3.6+2.92*math.sin(a),-9.2-2.92*math.cos(a)
            tx,ty=math.cos(a),math.sin(a)
            s.win(((cx-0.45*tx,cy-0.45*ty),(cx+0.45*tx,cy+0.45*ty)),0.5,0.75,h0,h0+2.4)
    for h0,h1 in ((4.5,4.95),(7.9,8.3)):
        s.cyl(-3.6,-9.2,2.98,h0,h1,mat="trim",seg=12)
    W(((-6.2,-2),(-6.2,5)),(0.5,),1.6,5.4,8.0,"arch")
    for v in (-7,7,9.5):
        W(((11.5,-10.5),(11.5,10.5)),((v+10.5)/21,),1.1,1.2,4.0); W(((11.5,-10.5),(11.5,10.5)),((v+10.5)/21,),1.1,5.6,8.1)
    # materials / refinement
    s.band(-4,11.5,-10.5,10.5,4.55,4.95,mat="trim",off=0.11)
    s.band(-4,11.5,-10.5,10.5,8.15,8.6,mat="trim",off=0.12)
    s.brackets(((-4,10.5),(11.5,10.5)),8.15,n=11)
    s.chimney(7,-4,10.4,12.8,w=0.85,mat="wall")
    s.box(2.2,6.8,13.15,13.45,4.45,4.95,mat="trim")  # Goodrich Memorial plaque band
    # east polygonal oriel, patterned brick band, semicircular window
    s.prism([(11.5,-2.0),(12.3,-1.2),(12.5,0.0),(12.3,1.2),(11.5,2.0)],4.8,7.8,mat="wall",cap="roof")
    s.win(((12.3,-1.2),(12.5,0.0)),0.5,0.6,5.3,7.3)
    s.win(((12.5,0.0),(12.3,1.2)),0.5,0.6,5.3,7.3)
    for i in range(10):
        u=2.0+i*0.5
        s.box(u,u+0.32,13.2,13.34,5.05,5.42,mat="trim" if i%2 else "accent")
    s.win(((1,13.2),(8,13.2)),0.5,1.0,5.7,6.7,"disc")
    s.steps(((1,13.2),(8,13.2)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, tower cone to 14.8m from 2.5-story library + corner tower photos; Overture height 11.4m corroborates main roof.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
