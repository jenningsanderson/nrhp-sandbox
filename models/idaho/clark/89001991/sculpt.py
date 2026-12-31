#!/usr/bin/env python3
"""Spencer Rock House (89001991), Off US 91 at Huntley Canyon, Spencer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1919 two-storied side-gabled rough-cut igneous fieldstone Craftsman house, balanced rectangle appearing square with front/back porches sun/utility rooms, three shed dormers evenly across front (east) and one large rear shed dormer, moderately steep roof exposed rafters east/west, metal roof, full-width front porch under main roof concrete with partial stone walls concrete cap, four 2ft-square stone porch supports, three long concrete steps to front door and narrower steps south end, stone chimney. Photos front from east viewed. Accompanying barn not modelled.
MATCH: Nearest footprint 10.8 m, 210.7 m2, 15.7x14.9 m; fits house+porches square plan. Assumptive nearest<=25 m flagged (off US 91). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at 8deg, v depth 17.5m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: ridge lowered 8.6->8.0 m (1.5-storey read), dormers lowered with stone cheek triangles + fasciae closing the floating-slab gap, wall darkened to fieldstone brown-grey with coursing bands and staggered vertical joints. Stage-5 fix (HELD round): true shed dormers (3 front paired casements, 1 large rear); porch under main roof with partial stone wall/concrete cap and four stone supports; envelope reconciled to 14.8x15.2 m footprint scale; exposed rafters, stone coursing, concrete lintels/sills. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="89001991"; NAME="Spencer Rock House"; GERS="61022a7a-6911-426c-a0f8-a077044e6677"
ANG=8; EAVE=4.4; TOTAL=8.0; W=18.32; D=17.55
U0=-9.14; U1=9.19; V0=-8.80; V1=8.75
WALL=[0.42, 0.36, 0.29, 1]; ROOF=[0.72, 0.72, 0.7, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-112.189577250,44.363580250)
FOOTPRINTS=[
 {'gersId': '61022a7a-6911-426c-a0f8-a077044e6677', 'version': 4, 'outline': [[-112.189471, 44.363633], [-112.189658, 44.363652], [-112.189683, 44.363528], [-112.189497, 44.363508], [-112.189471, 44.363633]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009622f94a200c5cc0895fb1868b2e46402fdb4e5b230c5cc0009013268c2e4640dc662ac4230c5cc01497e315882e46402b6c06b8200c5cc0cdea1d6e872e46409622f94a200c5cc0895fb1868b2e4640",-112.189577250,44.363580250)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    # envelope reconciled to footprint scale: 14.8 x 15.2 m overall incl. porch (was 18.3 x 17.6)
    pwalls(-7.4,3.6,-7.6,7.6,0,EAVE)  # stone main block
    s.roof_gable(-7.4,7.4,-7.6,7.6,EAVE,TOTAL,axis='v',over=0.7)  # main roof carried over front porch
    for h in (0.72,1.45,2.18,2.9,3.62): s.band(-7.4,3.6,-7.6,7.6,h,h+0.1,mat='accent',off=0.03)  # fieldstone coursing
    for v in (-6.3,-4.9,-3.4,-1.8,-0.3,1.3,2.8,4.4,5.9):  # staggered vertical stone joints, front wall
        s.box(3.6,3.7,v-0.05,v+0.05,0.15,4.25,mat='accent')
    for u in (-6.2,-4.7,-3.1,-1.6,0.0,1.6,3.0):  # joints, gable-end walls
        s.box(u-0.05,u+0.05,7.6,7.7,0.15,4.25,mat='accent'); s.box(u-0.05,u+0.05,-7.7,-7.6,0.15,4.25,mat='accent')
    # full-width front porch under main roof: concrete deck, partial stone walls with concrete cap, four 2 ft stone supports
    s.box(3.6,7.4,-7.6,7.6,0,0.65,mat='trim')  # concrete porch deck
    s.box(6.95,7.4,-7.6,7.6,0.65,1.32,mat='wall')  # partial stone porch wall
    s.box(6.88,7.48,-7.65,7.65,1.32,1.48,mat='trim')  # continuous concrete cap
    for v in (-5.7,-1.9,1.9,5.7):
        s.box(6.55,7.16,v-0.31,v+0.31,0.65,4.32,mat='wall')  # stone porch supports
        s.box(6.48,7.23,v-0.38,v+0.38,4.05,4.32,mat='trim')  # support caps under eave
    s.win(((3.6,-7.6),(3.6,7.6)),0.5,1.25,0.65,3.15,'door')  # front door
    for vc in (-3.8,3.8):  # tripartite first-floor windows either side of entrance
        for dv in (-1.05,0.0,1.05): s.win(((3.6,-7.6),(3.6,7.6)),(vc+dv+7.6)/15.2,0.85,1.25,3.15)
        s.box(3.58,3.78,vc-1.75,vc+1.75,3.15,3.38,mat='trim')  # concrete lintel
        s.box(3.58,3.78,vc-1.75,vc+1.75,1.02,1.25,mat='trim')  # concrete sill
    for t in (0.25,0.75): s.win(((-7.4,7.6),(-7.4,-7.6)),t,1.5,1.25,3.15)  # rear windows, regular
    for t in (0.3,0.7):
        s.win(((-7.4,7.6),(3.6,7.6)),t,1.15,1.3,3.05); s.win(((3.6,-7.6),(-7.4,-7.6)),t,1.15,1.3,3.05)
        s.win(((-7.4,7.6),(3.6,7.6)),t,1.0,4.7,6.2); s.win(((3.6,-7.6),(-7.4,-7.6)),t,1.0,4.7,6.2)  # gable-end windows
    # three true shed dormers evenly spaced across east front, paired casements each
    def tri(mat,a,b,c): s.B.g.triangle(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]))
    for v in (-4.6,0.0,4.6):
        s.walls(4.5,6.65,v-1.15,v+1.15,4.8,6.3)
        s.roof_shed_u(4.35,6.95,v-1.3,v+1.3,6.82,6.38,over=0.06)  # shed roof sloping to eave
        for sgn in (-1,1): tri('wall',(4.5,v+sgn*1.15,6.3),(6.65,v+sgn*1.15,6.3),(4.5,v+sgn*1.15,6.82))  # stone cheeks closing roof gap
        s.box(6.78,6.98,v-1.36,v+1.36,6.12,6.44,mat='accent')  # dormer fascia, no floating slab
        for dv in (-0.55,0.55): s.win(((6.65,v-1.15),(6.65,v+1.15)),(dv+1.15)/2.3,0.8,5.05,6.1)
    # one large shed dormer on reverse (west), paired double casements
    s.walls(-6.65,-4.3,-2.3,2.3,4.8,6.45)
    s.roof_shed_u(-6.95,-4.15,-2.45,2.45,6.52,6.98,over=0.06)
    for sgn in (-1,1): tri('wall',(-6.65,sgn*2.3,6.45),(-4.3,sgn*2.3,6.45),(-4.3,sgn*2.3,6.98))  # rear dormer cheeks
    s.box(-6.98,-6.78,-2.5,2.5,6.26,6.58,mat='accent')  # rear dormer fascia
    for dv in (-1.15,1.15): s.win(((-6.65,2.3),(-6.65,-2.3)),(2.3-dv)/4.6,1.5,5.05,6.25)
    s.brackets(((7.4,-7.6),(7.4,7.6)),EAVE,n=15)  # exposed rafters, east eave over porch
    s.brackets(((-7.4,7.6),(-7.4,-7.6)),EAVE,n=15)  # exposed rafters, west eave
    s.chimney(-1.5,3.4,TOTAL-1.5,TOTAL+0.8,0.62)
    s.steps(((7.4,-7.6),(7.4,7.6)),0.5,w=2.6,top=0.65,n=3)  # three long concrete steps to front door
    s.steps(((3.6,-7.6),(7.4,-7.6)),0.72,w=1.6,top=0.65,n=3)  # narrower south-end porch steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
