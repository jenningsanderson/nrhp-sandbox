#!/usr/bin/env python3
"""Mount Washington Hotel (78000213), Off US 302, Bretton Woods.
Evidence: Large wood-frame Y-shaped Spanish-Renaissance hotel 1900-02, two five-story octagonal towers, ~236 rooms, four floors above lobby + one below, porch completely around, porte-cochere west, white clapboard, dark hipped roofs, long veranda wings. Photos viewed: distant front elevation, construction, porte-cochere/veranda. North annex footprint 5dfaec48 (Omni Mount Washington Hotel, 1679m2) is separate GERS, not in this footprint.
MATCH: confident: score137.8 point-in-footprint, polygon-overlap 0.96, name 'Omni Mount Washington Resort', 7721m2 Y-plan outline. GERS 586151a3-cf2b-4172-8662-93213e96fe5b v1 score 137.8 dist 0.0m area 7721.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="78000213"; NAME='Mount Washington Hotel'; GERS="586151a3-cf2b-4172-8662-93213e96fe5b"
ANG=0; EAVE=17.0; TOTAL=29.0
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.36, 0.38, 0.4, 1]; ACCENT=[0.45, 0.42, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-71.4391348,44.2571267)
FOOTPRINTS=[{'gersId': '586151a3-cf2b-4172-8662-93213e96fe5b', 'version': 1, 'outline': [[-71.4396695, 44.2577508], [-71.4400605, 44.2579271], [-71.4401731, 44.2577849], [-71.4397815, 44.2576236], [-71.4394623, 44.2566151], [-71.4393604, 44.2566324], [-71.439347, 44.2566055], [-71.4393074, 44.2565848], [-71.4392612, 44.2565786], [-71.4391995, 44.2565882], [-71.4391646, 44.2566286], [-71.4391565, 44.2566728], [-71.439172, 44.2567286], [-71.4389355, 44.256778], [-71.4388546, 44.2565342], [-71.4387586, 44.2565537], [-71.4388027, 44.2566612], [-71.4383102, 44.2567481], [-71.4383449, 44.2568581], [-71.4383809, 44.2568517], [-71.4384541, 44.2570833], [-71.4385842, 44.2570646], [-71.4385748, 44.2570311], [-71.4388426, 44.2569824], [-71.43883, 44.2569449], [-71.4389718, 44.2569282], [-71.4389614, 44.2568888], [-71.4390897, 44.2568635], [-71.439137, 44.2569743], [-71.4391744, 44.2570618], [-71.4391969, 44.2571561], [-71.4392295, 44.2572404], [-71.4392652, 44.2573255], [-71.4392347, 44.2573338], [-71.4391638, 44.2573718], [-71.439154, 44.2573869], [-71.4391303, 44.2574236], [-71.4391462, 44.257496], [-71.439206, 44.2575592], [-71.4392955, 44.2575913], [-71.4394328, 44.2575871], [-71.4394543, 44.2576678], [-71.4391143, 44.2581005], [-71.4392907, 44.2581768], [-71.4396286, 44.2577561], [-71.4396695, 44.2577508]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002e0000001de38a8b23dc51c048426cfafd204640bbf083f329dc51c046a055c1032146400d45cbcb2bdc51c089737918ff204640b1f84d6125dc51c0c25664cff9204640cc947b2620dc51c073147bc3d8204640144a157b1edc51c0088c9a54d92046402026e1421edc51c0a33cf372d820464003f9c89c1ddc51c04a534ec5d7204640b61902db1cdc51c03eed4b91d7204640da3a38d81bdc51c00fc5d3e1d7204640e6a3d6451bdc51c0f01bba34d9204640da54dd231bdc51c0e9e280a7da2046406954e0641bdc51c05479967bdc2046406b63ec8417dc51c0882afc19de204640bfac9a3116dc51c01ba7d71cd6204640ae75f39e14dc51c07a956bc0d62046406079eb5715dc51c079133246da20464035a039460ddc51c0b3672a1fdd2046409477c4d70ddc51c03a9be9b9e02046403a2cc36e0edc51c004b63984e02046400413c9a10fdc51c083ec061be8204640b5e276c311dc51c0cbfa287ee720464062b6099c11dc51c007472465e6204640ddc545ff15dc51c0e4d29dcce42046403ca06cca15dc51c0df2f0b92e320464071372d1d18dc51c0c735f405e3204640354d8ef117dc51c0b65a71bbe1204640ab60af0b1adc51c09f0436e7e0204640ab5d13d21adc51c0cd34ab88e4204640634ff16e1bdc51c08406ac66e72046404b8050cd1bdc51c0c4bbb77dea2046400f7c0c561cdc51c0e09ae040ed2046405611c9eb1cdc51c0a376bf0af02046402df1db6b1cdc51c0e4935f50f020464093a57b421bdc51c0d2f4238ff120464016fa60191bdc51c09cf5ce0df2204640b14bf9b51adc51c0fb9bab41f320464069caa9f81adc51c0e86c01a1f52046403f8d7bf31bdc51c058642ab3f7204640eb71df6a1ddc51c0f89d70c0f82046408b32c0aa1fdc51c08d2f359df82046408aa5ed0420dc51c0bb1d2b42fb2046402e6ddd721adc51c0664aeb6f09214640f77bbd561ddc51c0004bf8ef0b214640b9d8fedf22dc51c019ece126fe2046401de38a8b23dc51c048426cfafd204640",-71.4391348,44.2571267)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: NW/north arms rebuilt as real diagonal wings (walls,
    # 4 floors of windows, veranda, pitched hip roofs) traced from the
    # Y footprint polygon; octagonal towers restored proud of the south
    # facade at the footprint's semicircular bumps, 5 stories + cones.
    def P3(p,h):
        x,y=s.T(*p); return [x,h,-y]
    def mid(p,q,t=0.5): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    def win2(p,q,t,w,z0,z1,mat='accent'):
        # window on segment p-q, offset to the side away from wing centre
        # is handled by caller ordering: normal = right of p->q
        import math as _m
        d=(q[0]-p[0],q[1]-p[1]); L=_m.hypot(*d); d=(d[0]/L,d[1]/L)
        n=(d[1],-d[0]); c=mid(p,q,t)
        for ww,zz0,zz1,off,mm in ((w+0.18,z0-0.06,z1+0.06,0.055,'trim'),(w,z0,z1,0.085,mat)):
            a=(c[0]-d[0]*ww/2+n[0]*off,c[1]-d[1]*ww/2+n[1]*off)
            b=(c[0]+d[0]*ww/2+n[0]*off,c[1]+d[1]*ww/2+n[1]*off)
            s.B.g.quad(mm,P3(a,zz0),P3(b,zz0),P3(b,zz1),P3(a,zz1))
        # centre mullion
        a=(c[0]+n[0]*0.1,c[1]+n[1]*0.1)
        s.B.g.quad('trim',P3((a[0]-d[0]*0.035,a[1]-d[1]*0.035),z0),
                   P3((a[0]+d[0]*0.035,a[1]+d[1]*0.035),z0),
                   P3((a[0]+d[0]*0.035,a[1]+d[1]*0.035),z1),
                   P3((a[0]-d[0]*0.035,a[1]-d[1]*0.035),z1))
    def wing(A,B,C,D,eave=15.0,ridge=19.2,nbay=12,veranda=True):
        # A-B = front long edge (veranda side, outward = right of A->B),
        # B-C = far end, C-D = back long edge, D-A = junction end
        for p,q in ((A,B),(B,C),(C,D),(D,A)): s.seg(p,q,0,eave)
        m0,m1=mid(A,D),mid(B,C); r0,r1=mid(m0,m1,0.10),mid(m0,m1,0.90)
        s.B.roof_quad('roof',(s.T(*A),eave),(s.T(*B),eave),(s.T(*r1),ridge),(s.T(*r0),ridge))
        s.B.roof_quad('roof',(s.T(*C),eave),(s.T(*D),eave),(s.T(*r0),ridge),(s.T(*r1),ridge))
        s.B.g.triangle('roof',P3(B,eave),P3(C,eave),P3(r1,ridge))
        s.B.g.triangle('roof',P3(D,eave),P3(A,eave),P3(r0,ridge))
        # eave cornice strips on both long edges
        for p,q in ((A,B),(C,D)):
            s.B.strip(s.T(*p),s.T(*q),eave-0.8,eave,'trim',0.14)
        for fl in range(4):
            z=3.4+fl*3.4
            for i in range(nbay):
                t=(i+0.5)/nbay
                win2(A,B,t,1.1,z,z+2.0)          # front, outward right of A->B
                win2(C,D,t,1.1,z,z+2.0)          # back, outward right of C->D
        if veranda:
            import math as _m
            d=(B[0]-A[0],B[1]-A[1]); L=_m.hypot(*d); n=(d[1]/L,-d[0]/L)
            A2=(A[0]+n[0]*3.4,A[1]+n[1]*3.4); B2=(B[0]+n[0]*3.4,B[1]+n[1]*3.4)
            s.prism([A,B,B2,A2],3.5,4.1,mat='roof',cap='roof')  # veranda roof
            s.prism([A,B,B2,A2],0.0,0.35,mat='trim',cap='trim')  # veranda deck
            ncol=max(3,int(L/6))
            for i in range(ncol+1):
                p=mid(A2,B2,i/ncol); s.column(p[0],p[1],0.35,3.5,0.2)
    s.walls(-24,30,-58,-38,0,17); s.roof_hip(-24,30,-58,-38,17,21,9)  # south/front bar
    # Stage-6: central Y-junction roof broken into two hip masses at
    # different ridge heights, split by a transverse valley band, so it
    # no longer reads as one merged hip with the south/east roofs.
    s.walls(-8,24,-40,32,0,17)
    s.roof_hip(-8,24,-40,-4,17,21.5,8)   # spine south of junction
    s.roof_hip(-8,24,0,32,17,20.3,7)     # spine north of junction
    s.box(-9,25,-4,0,16.9,17.7,mat='roof')  # transverse valley band
    s.band(-8,24,-4,0,16.1,17.0,mat='trim',off=0.16)  # junction cornice
    s.walls(24,64,-42,-8,0,15); s.roof_hip(24,64,-42,-8,15,19,12)  # east wing
    # west wedge / long west facade: footprint west edge (-26,-55)-(-50,52)
    wing((-26,-55),(-50,52),(-25,59),(-4,28),eave=15.0,ridge=19.4,nbay=16)
    # NW arm of the Y: (-52,55)-(-83,73)-(-74,89)-(-43,69)
    wing((-52,55),(-83,73),(-74,89),(-43,69),eave=15.0,ridge=19.2,nbay=11)
    # north arm of the Y: (-25,58)-(2,108)-(-12,116)-(-39,68)
    wing((-25,58),(2,108),(-12,116),(-39,68),eave=15.0,ridge=19.2,nbay=14)
    # Stage-6: two five-story octagonal towers enlarged (r 7.5->8.8),
    # moved south (centre v -53->-56, face ~6.8m proud of the -58 south
    # facade, through the veranda) and raised (wall 20.5->23.0, cone to
    # 29.0) so they read full-height, not as cones swallowed by the
    # south block. Floor rings mark each story on the tower shaft.
    for tx in (-10,25):
        s.cyl(tx,-56,8.8,0,23.0,seg=8)
        for z in (4.4,8.3,12.2,16.1,20.0):
            s.cyl(tx,-56,8.95,z,z+0.28,mat='trim',seg=8)  # story ring
        s.cyl(tx,-56,9.3,22.2,23.0,mat='trim',seg=8)  # tower cornice
        s.cone(tx,-56,9.8,23.0,29.0,seg=8)
        for fl in range(5):
            z=2.4+fl*3.9
            win2((tx+3.5,-64.2),(tx-3.5,-64.2),0.5,1.4,z,z+2.2)   # south face
            win2((tx-8.4,-51.3),(tx-6.1,-62.4),0.5,1.2,z,z+2.2)  # SW face
            win2((tx+6.1,-62.4),(tx+8.4,-51.3),0.5,1.2,z,z+2.2)  # SE face
    for fl in range(4):
        z=3.2+fl*3.6
        for i in range(14): s.win(((-24,-58),(30,-58)),(i+0.5)/14,1.1,z,z+2.0)
        for i in range(10): s.win(((24,-42),(64,-42)),(i+0.5)/10,1.1,z,z+2.0)
        for i in range(10): s.win(((64,-8),(24,-8)),(i+0.5)/10,1.1,z,z+2.0)
        for i in range(12): s.win(((24,-40),(24,32)),(i+0.5)/12,1.1,z,z+2.0)
    s.win(((-24,-58),(30,-58)),0.5,3.4,0.4,3.6,'door')
    s.box(-26,32,-62,-58,3.4,4.0,mat='roof'); s.box(24,66,-46,-42,3.4,4.0,mat='roof')  # veranda roofs
    s.box(-26,32,-62,-58,0,0.35,mat='trim'); s.box(24,66,-46,-42,0,0.35,mat='trim')  # veranda decks
    for u in range(-24,31,6): s.column(u,-61,0.35,3.4,0.22)
    for u in range(26,65,6): s.column(u,-45,0.35,3.4,0.22)
    s.band(-24,30,-58,-38,16.2,17.0,mat='trim',off=0.15)
    s.band(24,64,-42,-8,14.2,15.0,mat='trim',off=0.15)
    # porte-cochere west: open canopy on columns, not a solid block
    s.box(-36,-24,-53,-41,4.4,5.0,mat='roof')
    for u,v in ((-35,-52),(-35,-47),(-35,-42),(-29,-52),(-29,-42)):
        s.column(u,v,0,4.4,0.24)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0m/total 29.0m (raised tower caps, stage-6) from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
