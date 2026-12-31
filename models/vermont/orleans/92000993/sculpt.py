#!/usr/bin/env python3
"""Sweeney, J. S., Store, Barn, Livery and Hall (92000993), Charleston, Orleans County, VT.
Evidence: Sweeney Store 2.5-story gable-front wood-frame clapboard, c.30x49ft, fieldstone/concrete foundation, asphalt gable roof, plain raking cornice, faces north to VT 105.
Evidence: Two-story recessed front porch with monumental paneled Doric posts/pilasters, extended one bay c.1915; central doorway flanked by large eight-paned display windows, apartment door east.
Evidence: East 2-story shed addition with second-floor porch, rear shed additions adding 16ft; barn 60x27ft with hip cupola four feet away, livery/hall separate. Photos front store+barn, rear additions.
Match: Chosen 1158864e score54.5 name-sim 0.89 dist7.9m; rejected 2bd3ece5 (31m) as barn/livery mass.
Footprint problem: complex partial: footprint is store + rear/east additions (21x12.5m vs documented store 30x49ft); barn/livery/hall are separate masses (2bd3ece5 candidate) and not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 109 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import sys
from pathlib import Path
REF="92000993"; NAME='Sweeney, J. S., Store, Barn, Livery and Hall'; GERS="1158864e-1e72-4db9-9b8f-ce50b22049ec"
ANG=109; EAVE=7.0; TOTAL=10.6
WALL=[0.87, 0.83, 0.75]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.16, 0.19, 0.23]; TEXTURE="clapboard"
ANCHOR=(-71.98981839999999, 44.837708)
FOOTPRINTS=[
 {'gersId': '1158864e-1e72-4db9-9b8f-ce50b22049ec', 'version': 1, 'outline': [[-71.9897867, 44.8378157], [-71.9899361, 44.8377797], [-71.9898501, 44.8376003], [-71.9897007, 44.8376363], [-71.9897867, 44.8378157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002a150aa58ff51c0a5c97b8b3d6b46404ea8f11c5bff51c058607e5d3c6b46404fdc3bb459ff51c055cf937c366b464003d59a4157ff51c0a23891aa376b464002a150aa58ff51c0a5c97b8b3d6b4640",-71.98981839999999,44.837708)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-4,10.5,-5,5,0,7.0); s.roof_gable(-4,10.5,-5,5,7.0,10.6,axis="u")
    s.walls(-10.5,-4,-4.6,5.8,0,5.2); s.roof_shed_u(-10.5,-4,-4.6,5.8,4.6,6.2)
    s.walls(-2,8,5,6.2,0,5.6); s.roof_shed_v(-2,8,5,6.2,5.6,6.4)
    # openings / identity
    s.box(8.2,10.5,-5,5,0,0.45,mat="trim"); s.box(8.2,10.5,-5,5,3.45,3.75,mat="trim")
    # monumental paneled Doric posts: base, panel, capital at each level
    for v in (-4.7,-2.4,0,2.4,4.7):
        for h0,h1 in ((0.45,3.45),(3.75,6.7)):
            s.box(10.15,10.5,v-0.22,v+0.22,h0,h1,mat="trim")
            s.box(10.08,10.57,v-0.32,v+0.32,h0,h0+0.32,mat="trim")
            s.box(10.08,10.57,v-0.34,v+0.34,h1-0.34,h1,mat="trim")
            s.box(10.5,10.56,v-0.12,v+0.12,h0+0.55,h1-0.55,mat="accent")
    s.box(10.28,10.56,-5,5,3.02,3.45,mat="trim")  # lower valance
    s.box(10.28,10.56,-5,5,6.28,6.7,mat="trim")   # upper valance
    s.rail(((10.5,-5),(10.5,5)),3.75,4.8,n=17)
    W(((8.2,-5),(8.2,5)),(0.2,0.72),2.3,0.9,3.2)
    for vc in (-3.0,2.2):  # eight-paned display windows: muntin grid
        for dv in (-0.58,0.0,0.58):
            s.box(8.2,8.27,vc+dv-0.035,vc+dv+0.035,0.9,3.2,mat="trim")
        s.box(8.2,8.27,vc-1.15,vc+1.15,2.0,2.08,mat="trim")
    s.win(((8.2,-5),(8.2,5)),0.46,1.4,0.45,3.1,"door")
    s.win(((8.2,-5),(8.2,5)),0.92,0.95,0.45,3.0,"door")  # apartment door
    W(((8.2,-5),(8.2,5)),(0.25,0.5,0.75),1.05,4.4,6.4)
    s.win(((10.5,-5),(10.5,5)),0.5,1.0,7.6,9.2)
    for u in (-2,2,6):
        W(((-4,-5),(10.5,-5)),((u+4)/14.5,),1.05,1.2,3.2); W(((-4,-5),(10.5,-5)),((u+4)/14.5,),1.05,4.4,6.4)
    for u in (-8,-5.5): W(((-10.5,-4.6),(-4,-4.6)),((u+10.5)/6.5,),1.0,1.2,3.0)
    # fenestrate the east/rear shed additions (were blank wedges)
    for u in (-9.0,-6.0):
        W(((-10.5,5.8),(-4,5.8)),((u+10.5)/6.5,),1.0,1.2,3.0)
        W(((-10.5,5.8),(-4,5.8)),((u+10.5)/6.5,),1.0,3.7,5.0)
    for v in (-2.5,1.5):
        W(((-10.5,-4.6),(-10.5,5.8)),((v+4.6)/10.4,),1.0,1.2,3.0)
        W(((-10.5,-4.6),(-10.5,5.8)),((v+4.6)/10.4,),1.0,3.7,5.0)
    for u in (0.0,3.5,6.5):
        W(((-2,6.2),(8,6.2)),((u+2)/10,),1.0,1.2,3.1)
    s.win(((-2,6.2),(8,6.2)),0.88,1.0,0.3,2.8,"door")
    # materials / refinement
    s.chimney(2,0,8.8,11.0,w=0.75,mat="accent")
    s.band(-4,10.5,-5,5,6.6,7.0,mat="trim",off=0.1)
    s.box(-2,8,6.0,6.35,3.3,3.6,mat="trim"); s.rail(((-2,6.3),(8,6.3)),3.6,4.6,n=9)
    s.steps(((10.5,-5),(10.5,5)),0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.6m from 2.5-story gable-front store photos; Overture height 10.4m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
