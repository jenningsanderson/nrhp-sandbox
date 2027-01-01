#!/usr/bin/env python3
"""El Monte Golf Course Clubhouse (1300 Valley Dr., Ogden).
Evidence: 1934-35 El Monte clubhouse: picturesque bungalow, rectangular plan, low-pitched gable roof, long side principal elevation, gabled entrance porch slightly off-center, multi-colored random rock facing + stone chimney, exposed purlins/false half-timbering in gables, exposed rafters, porch on massive stone piers, basement exposed at rear. Photo p.1: stone front, shingle gable roof, porch right of center.
MATCH: Point-in-footprint score 90, 295 m2, margin 90; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="85000823"; NAME='El Monte Golf Course Clubhouse'; GERS="653dbc81-90bd-43f3-b602-a0e684523709"
ANG=0; EAVE=4.2; TOTAL=6.1
WALL=[0.68, 0.62, 0.54, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="stone"
ANCHOR=(-111.94528224,41.23371017)
FOOTPRINTS=[
 {'gersId': '653dbc81-90bd-43f3-b602-a0e684523709', 'version': 1, 'outline': [[-111.9452861, 41.2337724], [-111.945312, 41.2338029], [-111.9454164, 41.2337644], [-111.9453825, 41.2337083], [-111.9454282, 41.2336859], [-111.9453865, 41.2336342], [-111.9453289, 41.2336495], [-111.9452982, 41.2336062], [-111.9452, 41.2336434], [-111.9452123, 41.2336681], [-111.9451871, 41.2336778], [-111.9452027, 41.233704], [-111.9451613, 41.2337205], [-111.9452038, 41.2337791], [-111.9452486, 41.2337655], [-111.9452612, 41.2337805], [-111.9452861, 41.2337724]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000423745917ffc5bc08d5a0641ec9d44400c21e7fd7ffc5bc0e09ae040ed9d444088c6c9b381fc5bc00a7ceafdeb9d44407ced992581fc5bc0e2a65027ea9d4440d5ed47e581fc5bc0a604696be99d44401de5603681fc5bc0121db8b9e79d4440ad5dc94480fc5bc0069d103ae89d4440ee7d05c47ffc5bc04892d6cee69d4440780b24287efc5bc08ff6e406e89d4440b911bb5b7efc5bc02acf17d6e89d444078c608f27dfc5bc08f667627e99d4440d12577337efc5bc0e2783e03ea9d4440783cd2857dfc5bc0cff3a78dea9d4440844314387efc5bc0817e3a79ec9d4440bfe5fbf37efc5bc06fb72407ec9d4440600bd5287ffc5bc0a5f8f884ec9d4440423745917ffc5bc08d5a0641ec9d4440",-111.94528224,41.23371017)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     s.walls(U0+1.5,U1-1.5,V0+2,V1-2,0,4.2)
     s.roof_gable(U0+1.5,U1-1.5,V0+2,V1-2,4.2,6.1,axis='u',over=0.85)  # low-pitched gable (stage 5)
     s.walls(CU+0.5,CU+6.5,V0-0.6,V0+2,0,3.2)  # entrance porch bay, off-center
     s.roof_gable(CU+0.5,CU+6.5,V0-0.6,V0+2,3.2,4.35,axis='v',over=0.55)

def openings(s):
     rows(s,((U0+2,V0+2),(CU-0.5,V0+2)),3,1.4,1.2,3.2)
     rows(s,((CU+7,V0+2),(U1-2,V0+2)),2,1.4,1.2,3.2)
     s.win(((CU+1,V0-0.6),(CU+6,V0-0.6)),0.5,1.6,0.2,2.9,'door')
     rows(s,((U0+2,V1-2),(U1-2,V1-2)),5,1.3,1.2,3.2)
     rows(s,((U1-1.5,V0+3),(U1-1.5,V1-3)),3,1.2,1.2,3.2)
     rows(s,((U0+1.5,V1-3),(U0+1.5,V0+3)),3,1.2,1.2,3.2)
     for u in (CU+0.9,CU+6.1): s.box(u-0.68,u+0.68,V0-1.15,V0+0.1,0,3.2,mat='wall')  # massive stone piers

def refine(s):
     s.chimney(CU-5,CV,4.9,7.3,w=1.55,mat='wall')  # main stone chimney, seated on ridge slope
     s.brackets(((U0+2,V0+1.6),(U1-2,V0+1.6)),4.15,n=10)
     s.brackets(((U0+2,V1-1.6),(U1-2,V1-1.6)),4.15,n=10)
     for u in (U0+1.2,U1-1.2): s.box(u-0.15,u+0.15,CV-0.15,CV+0.15,6.2,6.5,mat='trim')  # exposed purlin ends

def stage5(s):
    # El Monte: half-timber gables, purlins/rafters, stone porch (roof lowered above)
    for u in (U0+1.5,U1-1.5):  # false half-timbering in gable ends
        for v in (CV-3.2,CV,CV+3.2): s.box(u-0.16,u+0.16,v-0.16,v+0.16,4.2,5.75,mat='accent')
        s.box(u-0.16,u+0.16,CV-4.6,CV+4.6,4.95,5.25,mat='accent')
        s.box(u-0.16,u+0.16,CV-2.6,CV+2.6,5.55,5.82,mat='accent')
    for i in range(11):  # exposed rafter tails, south/north eaves
        u=U0+2.2+i*(Wd-4.4)/10
        s.box(u-0.11,u+0.11,V0+1.15,V0+2.05,3.82,4.22,mat='accent')
        s.box(u-0.11,u+0.11,V1-2.05,V1-1.15,3.82,4.22,mat='accent')
    for u in (U0+1.1,U1-1.1):
        for v in (CV-3.4,CV+3.4): s.box(u-0.42,u+0.42,v-0.16,v+0.16,5.15,5.45,mat='accent')  # purlin ends
    s.box(CU+0.2,CU+6.8,V0-1.05,V0-0.55,0,0.55,mat='wall')  # stone porch base
    s.rail(((CU+0.7,V0-0.95),(CU+6.3,V0-0.95)),0.55,1.45,n=10)
    rows(s,((CU+1.2,V0-0.6),(CU+5.8,V0-0.6)),2,1.15,1.25,3.0)  # porch windows flanking door

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2, low ridge 6.1 (stage 5), stone chimney 7.3; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
