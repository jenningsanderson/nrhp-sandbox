#!/usr/bin/env python3
"""Jenne, L.P., Block (98001151), Derby, Orleans County, VT.
Evidence: Original 2.5-story 6x4-bay gable-front wood-frame clapboard block 42.5x37.5ft incl. recessed two-story front porch, stone/concrete foundation, asphalt/corrugated roof, plain raking cornice, facing east Main St.
Evidence: Recessed porch five posts each level, boxed capitals/bases, square balusters upper, plain valance lower; two front doorways, tripartite windows, 2/2 sash flat surrounds, two gable windows.
Evidence: Rear 2.5-story gable addition lower/narrower with shed dormer of eight 1/1 sash, breezeway, fire escape; gambrel barn razed 1995. Photos front/north, east/south with addition.
Match: Chosen f0e0ae6e score41.7 name L. P. Jenne Block dist16.6m; rejected nearer 91b2f048 (6.6m) as Derby House Hotel, claimed by 98001150, duplicate claim resolved.
Footprint problem: complex: footprint merges main block (42.5x37.5ft incl. porch) and rear 2.5-story addition; razed barn/one-story section not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 73 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import sys
from pathlib import Path
REF="98001151"; NAME='Jenne, L.P., Block'; GERS="f0e0ae6e-9d4e-4ca2-b771-afeaed844e13"
ANG=73; EAVE=7.2; TOTAL=11.4
WALL=[0.89, 0.86, 0.79]; ROOF=[0.36, 0.34, 0.33]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.1342503, 44.94723283333334)
FOOTPRINTS=[
 {'gersId': 'f0e0ae6e-9d4e-4ca2-b771-afeaed844e13', 'version': 2, 'outline': [[-72.1344289, 44.9471989], [-72.134133, 44.9471327], [-72.1340792, 44.9472531], [-72.1342253, 44.9472858], [-72.1342428, 44.9472465], [-72.1343926, 44.94728], [-72.1344289, 44.9471989]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c948ac7b9a0852c0512745d03d7946401f1494a2950852c070bcf1a43b794640bac4ecc0940852c06ec4ee963f794640ee72b625970852c08c7b3da9407946404dee1c6f970852c00f60915f3f794640c3746be3990852c0d313967840794640c948ac7b9a0852c0512745d03d794640",-72.1342503,44.94723283333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-7.9,6.2,-12.2,-0.2,0,7.2); s.roof_gable(-7.9,6.2,-12.2,-0.2,7.2,11.4,axis="v")
    # rear addition lower and narrower than the main block
    s.walls(-6.2,0.8,-0.2,12.4,0,5.6); s.roof_gable(-6.2,0.8,-0.2,12.4,5.6,8.6,axis="v")
    # openings / identity
    s.box(-7.9,6.2,-12.2,-9.4,0,0.45,mat="trim"); s.box(-7.9,6.2,-12.2,-9.4,3.55,3.85,mat="trim")
    # five posts per level with boxed bases/capitals; valance below, balusters above
    for u in (-7.3,-3.8,0,3.8,5.7):
        for h0,h1 in ((0.45,3.55),(3.85,7.2)):
            s.box(u-0.2,u+0.2,-12.32,-11.92,h0,h1,mat="trim")
            s.box(u-0.3,u+0.3,-12.4,-11.84,h0,h0+0.3,mat="trim")
            s.box(u-0.3,u+0.3,-12.4,-11.84,h1-0.32,h1,mat="trim")
    s.box(-7.9,6.2,-12.38,-12.14,3.08,3.55,mat="trim")  # plain lower valance
    s.rail(((-7.9,-12.2),(6.2,-12.2)),3.85,4.9,n=30)   # square balusters
    W(((-7.9,-9.4),(6.2,-9.4)),(0.2,0.8),2.2,0.9,3.2)
    for uc in (-5.08,3.38):  # tripartite subdivision
        for du in (-0.37,0.37):
            s.box(uc+du-0.04,uc+du+0.04,-9.47,-9.38,0.9,3.2,mat="trim")
    s.win(((-7.9,-9.4),(6.2,-9.4)),0.16,1.4,0.45,3.2,"door")
    s.win(((-7.9,-9.4),(6.2,-9.4)),0.5,1.3,0.45,3.2,"door")
    W(((-7.9,-9.4),(6.2,-9.4)),(0.18,0.36,0.64,0.82),1.05,4.5,6.7)
    W(((-7.9,-12.2),(6.2,-12.2)),(0.38,0.62),1.0,8.0,9.8)
    for v in (-10.5,-7.5,-4.5,-1.5):  # 4-bay side rhythm
        W(((-7.9,-12.2),(-7.9,-0.2)),((v+12.2)/12,),1.05,1.2,3.4); W(((-7.9,-12.2),(-7.9,-0.2)),((v+12.2)/12,),1.05,4.5,6.7)
        W(((6.2,-12.2),(6.2,-0.2)),((v+12.2)/12,),1.05,1.2,3.4); W(((6.2,-12.2),(6.2,-0.2)),((v+12.2)/12,),1.05,4.5,6.7)
    for v in (3,7,11):
        W(((-6.2,-0.2),(-6.2,12.4)),((v+0.2)/12.6,),1.0,1.2,3.2); W(((-6.2,-0.2),(-6.2,12.4)),((v+0.2)/12.6,),1.0,4.0,5.4)
        W(((0.8,-0.2),(0.8,12.4)),((v+0.2)/12.6,),1.0,1.2,3.2)
    W(((-6.2,12.4),(0.8,12.4)),(0.3,0.7),1.05,1.2,3.2)
    # shed dormer of eight 1/1 sash on the addition
    s.walls(-6.2,-4.6,1.5,9.5,6.0,7.5,sides="NSW")
    s.roof_shed_u(-6.2,-4.6,1.5,9.5,7.5,7.95)
    for i in range(8):
        W(((-6.2,1.5),(-6.2,9.5)),((i+0.5)/8,),0.52,6.25,7.3)
    # breezeway link and fire escape on the addition's east face
    s.box(0.8,2.3,-0.2,2.6,2.55,2.8,mat="roof")
    for v in (0.1,2.3): s.column(2.15,v,0,2.55,r=0.09)
    s.box(0.8,1.75,4.0,7.2,3.0,3.16,mat="accent")
    s.rail(((1.75,4.0),(1.75,7.2)),3.16,4.05,n=7)
    for i in range(6):
        s.box(0.85,1.7,7.2+i*0.42,7.62+i*0.42,2.7-i*0.45,2.86-i*0.45,mat="accent")
    # materials / refinement
    s.chimney(-1,-6,9.6,12.1,w=0.75,mat="accent")
    s.band(-7.9,6.2,-12.2,-0.2,6.85,7.2,mat="trim",off=0.1)
    s.steps(((-7.9,-12.2),(6.2,-12.2)),0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 11.4m from 2.5-story gable-front block photos; Overture height 4.26m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
