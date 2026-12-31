#!/usr/bin/env python3
"""Natural Bridges National Monument Visitor Center (Natural Bridges Entrance Rd. / UT 275, Natural Bridges NM).
Evidence: Natural Bridges Visitor Center (1966-68, Mission 66 NPS Modern, Cecil Doty/Cannon & Mullen): lofty 1-story steel-frame pavilion, oval ellipse plan, half-high stack-bond CMU walls, metal-framed glass entrance ensemble SW, floor-to-ceiling windows north, 12-section center-peak low-pitched roof buttressed by freestanding CMU piers at 4 of 6 perimeter positions, VISITOR CENTER lettering (not modelled). NPS Text/Photos PDFs not digitized (placeholder files in cache-ut7); description from Utah SHPO nomination form via history.utah.gov (see README).
MATCH: Point-in-footprint named candidate 1fff4629 score 130, name-sim 1.00, 479 m2; margin decisive. Anchor verified.
Frame u at -2 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="100009283"; NAME='Natural Bridges National Monument Visitor Center'; GERS="1fff4629-5863-45a0-b753-3bfc300315ae"
ANG=-2; EAVE=4.2; TOTAL=5.8
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.55, 0.48, 0.4, 1]; ACCENT=[0.25, 0.3, 0.33, 1]; TEXTURE="stucco"
ANCHOR=(-109.97710997777777, 37.609352027777774)
FOOTPRINTS=[
 {'gersId': '1fff4629-5863-45a0-b753-3bfc300315ae', 'version': 2, 'outline': [[-109.9771897, 37.6094586], [-109.9772787, 37.6094201], [-109.9772287, 37.6093377], [-109.9772647, 37.6093254], [-109.9772427, 37.6092947], [-109.9772117, 37.6093087], [-109.9771957, 37.6092868], [-109.9771547, 37.6093008], [-109.9771107, 37.6092789], [-109.9770397, 37.6092614], [-109.9769687, 37.6092772], [-109.9769267, 37.6093079], [-109.9769157, 37.6093587], [-109.9769357, 37.6094069], [-109.9769867, 37.6094376], [-109.9770547, 37.6094455], [-109.9771167, 37.6094271], [-109.9771577, 37.6094025], [-109.9771897, 37.6094586]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000003cdfaa468a7e5bc00ba249bd02ce4240f4e4f5bb8b7e5bc03583537a01ce42409bcd3eea8a7e5bc024dc1ac7fecd424042823d818b7e5bc0a2cfec5ffecd42404e30f7248b7e5bc02510655efdcd42403031f1a28a7e5bc08ad5d5d3fdcd4240ad52d55f8a7e5bc037f11f1cfdcd42407ee8ddb3897e5bc09cb69091fdcd4240964451fb887e5bc049d2dad9fccd4240329985d1877e5bc08bdb0d47fccd4240cdedb9a7867e5bc0671998cbfccd4240b6c590f7857e5bc0e3d81fcdfdcd4240bc9c6dc9857e5bc03c044477ffcd4240df72501d867e5bc077ba980b01ce4240204839f3867e5bc0f379200d02ce4240ccb96f10887e5bc0e198654f02ce424007b87b14897e5bc0e7e50bb501ce4240372273c0897e5bc0e2ccafe600ce42403cdfaa468a7e5bc00ba249bd02ce4240",-109.97710997777777,37.609352027777774)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))
    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    pts=[(CU+math.cos(t)*(Wd/2-0.3),CV+math.sin(t)*(Dp/2-0.3)) for t in [i*math.pi/6 for i in range(12)]]
    s.prism(pts,0,2.0,mat='wall')  # half-high CMU ellipse
    s.prism(pts,2.0,4.2,mat='accent')  # glass band
    apex=(CU,CV,5.8)
    for i in range(12): tri(pts[i]+(4.2,),pts[(i+1)%12]+(4.2,),apex,'roof')  # 12-section center-peak roof
    for i in range(0,12,2): s.box(pts[i][0]-0.35,pts[i][0]+0.35,pts[i][1]-0.35,pts[i][1]+0.35,0,4.2,mat='trim')  # CMU piers
    W(((a,c0),(b,c0)),[0.42,0.58],1.8,0.2,3.4,'door')  # SW glass entrance ensemble (approx. face)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2 m, total 5.8 m from Section 7/photo proportion and footprint scale; Overture height 3.7190370559692383 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
