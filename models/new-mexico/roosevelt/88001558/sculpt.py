#!/usr/bin/env python3
"""Administration Building (88001558), S side of University Pl. and campus green., ENMU, Portales.
Evidence read/viewed: 1931 three-story brick Collegiate Gothic Revival Administration Building (ENMU), steeply pitched slate roof, pointed pedimented gable ends, 6/6 windows grouped with concrete lintels/sills, cast-concrete pointed-arch entries, relief shields between floors, 1936 addition, rectangular plan 200x100ft boundary. Photo 1 viewed (front, central gabled block, long wing).
MATCH: Score 50.0 dist 15.0m exact name; footprint 72.1x24.4m includes addition/wings. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88001558'; NAME='Administration Building'; GERS='db9653bc-3817-48d9-8237-321e478b46df'
ANG=0; EAVE=10.5; TOTAL=14.5
WALL=[0.54, 0.3, 0.24, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-103.34797260416667,34.17897997083333)
FOOTPRINTS=[{"gersId": 'db9653bc-3817-48d9-8237-321e478b46df', "version": 2, "outline": [[-103.3481311, 34.1790395], [-103.3483512, 34.1790409], [-103.3483515, 34.1789456], [-103.3483529, 34.1788583], [-103.3482589, 34.1788577], [-103.3482586, 34.1788865], [-103.3480426, 34.1788851], [-103.3480082, 34.1788849], [-103.3479805, 34.1788838], [-103.3476495, 34.1788874], [-103.3476493, 34.1788736], [-103.34757, 34.1788745], [-103.3475752, 34.1790496], [-103.3476521, 34.17905], [-103.3476523, 34.1790367], [-103.3478578, 34.179038], [-103.3478576, 34.1790579], [-103.3479373, 34.1790584], [-103.3479375, 34.1790379], [-103.3479901, 34.1790382], [-103.3480275, 34.1790386], [-103.3480602, 34.179039], [-103.3480598, 34.1790784], [-103.3481308, 34.1790788], [-103.3481311, 34.1790395]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000190000001d4eaac747d659c09a982ec4ea1641406ee1d4624bd659c0bd12edcfea164140ce0017644bd659c0ade17db0e7164140df3df6694bd659c0208f2ad4e41641409f82b2df49d659c0a31122cfe41641403f6370de49d659c01399b9c0e51641405927785446d659c0f01efbb4e5164140596f2fc445d659c0c69f4db3e516414054c9005045d659c0616413aae5164140213eb0e33fd659c04f5546c8e51641408c7ed9e23fd659c0140f8354e516414087c43d963ed659c04fcb0f5ce5164140a4390dac3ed659c0522ee818eb164140b0f897ee3fd659c0a52c431ceb16414044b86eef3fd659c052a4b1acea16414025aa5c4d43d659c0e15e99b7ea16414090ea854c43d659c0934b885eeb164140bf23cf9a44d659c07c09ba62eb16414054e3a59b44d659c04c9fc2b6ea1641403cb5447845d659c00bde46b9ea164140f4a6221546d659c05edca1bcea16414083024a9e46d659c0b2dafcbfea16414059839c9c46d659c0c3b57f0aec164140be2e68c647d659c016b4da0dec1641401d4eaac747d659c09a982ec4ea164140',-103.34797260416667,34.17897997083333)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-35,37,-11.5,7.5,0,10.5)
    s.roof_gable(-35,37,-11.5,7.5,10.5,14.5,axis='u',over=.5)
    s.walls(-18,-1,7.5,12.4,0,13.0)
    s.roof_gable(-18,-1,7.5,12.4,13.0,17.6,axis='v',over=.4)
    # Stage 2: openings/features
    s.win(S(-18,12.4,-1,12.4),.5,3.1,.2,4.8,'gothic')
    for t in (.06,.14,.22,.3,.42,.54,.66,.78,.9): s.win(S(-35,7.5,37,7.5),t,1.8,1.4,4.0); s.win(S(-35,7.5,37,7.5),t,1.8,5.4,8.0); s.win(S(-35,7.5,37,7.5),t,1.5,8.8,10.2)
    for t in (.15,.4,.65,.88): s.win(S(37,-11.5,-35,-11.5),t,1.7,1.4,8.0)
    for t in (.3,.7): s.win(S(37,7.5,37,-11.5),t,1.6,5.4,9.6,'gothic'); s.win(S(-35,-11.5,-35,7.5),t,1.6,5.4,9.6,'gothic')
    # Stage 3: materials/refinement
    s.band(-35,37,-11.5,7.5,4.55,4.85,mat='trim',off=.07)
    s.band(-35,37,-11.5,7.5,10.15,10.5,mat='trim',off=.09)
    s.dormer(-24,3.2,'N',11.2,w=2.9,h=2.5,depth=2.6); s.dormer(6,3.2,'N',11.2,w=2.9,h=2.5,depth=2.6); s.dormer(24,3.2,'N',11.2,w=2.9,h=2.5,depth=2.6)
    s.chimney(-28,-2,12.8,15.6,.9); s.chimney(30,-2,12.8,15.6,.9)
    s.steps(S(-18,12.4,-1,12.4),.5,w=5.2,top=.55,n=3)
    # Stage 5 fix: central pointed pedimented gable block at full scale; grouped 6/6 windows; shields
    s.win(S(-18,12.4,-1,12.4),.5,3.0,5.8,12.0,'gothic')
    for u in (-18,-1): s.box(u-.55,u+.55,11.8,12.65,0,13.0,mat='wall')
    for t in (.2,.8): s.win(S(-18,12.42,-1,12.42),t,1.0,4.9,5.9,'disc',mat='trim')
    for t in (.1,.18,.26,.46,.58,.7,.82,.94): s.win(S(-35,7.5,37,7.5),t,1.25,5.4,8.0)
    s.band(-35,37,-11.5,7.5,8.15,8.45,mat='trim',off=.08)
    s.brackets(S(-35,7.5,37,7.5),10.15,n=24)
    # Stage 6 fix: central gable block enlarged above; cross-gables + rear elevation completed
    s.cone(-9.5,12.4,0.22,17.6,18.7,mat='trim',seg=8)
    s.roof_gable(-35,-26,-11.5,7.5,10.5,14.8,axis='v',over=.35)
    s.roof_gable(28,37,-11.5,7.5,10.5,14.8,axis='v',over=.35)
    s.win(S(-35,7.5,-26,7.5),.5,1.7,5.6,9.8,'gothic'); s.win(S(28,7.5,37,7.5),.5,1.7,5.6,9.8,'gothic')
    for t in (.08,.16,.24,.38,.5,.62,.76,.84,.92):
        s.win(S(37,-11.5,-35,-11.5),t,1.5,1.4,4.0); s.win(S(37,-11.5,-35,-11.5),t,1.5,5.4,8.0); s.win(S(37,-11.5,-35,-11.5),t,1.3,8.8,10.2)
    s.dormer(-15,-7.2,'S',11.2,w=2.9,h=2.5,depth=2.6); s.dormer(15,-7.2,'S',11.2,w=2.9,h=2.5,depth=2.6)
    s.win(S(37,-11.52,-35,-11.52),.5,2.6,.2,4.2,'gothic')
    s.band(-35,37,-11.5,7.5,4.55,4.88,mat='trim',off=.1); s.band(-35,37,-11.5,7.5,8.15,8.48,mat='trim',off=.1)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m/total 14.5m from nomination form, photo proportion and Overture height 12.242395401000977; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
