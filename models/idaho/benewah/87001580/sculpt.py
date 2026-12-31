#!/usr/bin/env python3
"""Benewah County Courthouse (87001580), College Ave. and Seventh St., St. Maries.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1924 detached three-story Neoclassical courthouse on raised basement, rectangular plan, five-bay front divided by terra-cotta attached columns/brick pilasters, each bay three vertical window sections, middle three bays recessed, centered entrance, ivory pressed brick street sides (north/east), red brick other walls, concrete foundation, flat roof, 1/1 sash singly/groups of three, diagonal-muntin window banks upper center bays, basketweave/diamond raised-brick panels, terra-cotta entry surround rosette, bracketed entablature, denticulated terra-cotta cornice. Photo from northeast viewed.
MATCH: Point-in-footprint named 'Benewah County Courthouse', 599.6 m2, 31.6x20.9 m; exact name+point identity. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.6m at 0deg, v depth 20.9m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (HELD round): middle three front bays recessed behind outer bays; bay pilasters/columns with capitals; three-section window banks with diagonal muntins on centre bays; two-tone brick (ivory street, red south/west); diamond/basketweave panels, rosette entry. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="87001580"; NAME="Benewah County Courthouse"; GERS="61818c54-ab99-4613-a881-4e3fd9d8371d"
ANG=0; EAVE=13.0; TOTAL=13.7; W=31.61; D=20.86
U0=-9.34; U1=22.28; V0=-10.99; V1=9.87
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.5, 0.3, 0.24, 1]; ACCENT=[0.26, 0.24, 0.22, 1]; TEXTURE="brick"  # ROOF reddened stage-5: doubles as red-brick non-street walls

ANCHOR=(-116.567151487,47.315070287)
FOOTPRINTS=[
 {'gersId': '61818c54-ab99-4613-a881-4e3fd9d8371d', 'version': 2, 'outline': [[-116.5668563, 47.3151552], [-116.5672352, 47.3151596], [-116.5672367, 47.315098], [-116.567274, 47.3150985], [-116.5672752, 47.3150526], [-116.5672358, 47.3150522], [-116.5672377, 47.3149753], [-116.566861, 47.3149709], [-116.5668563, 47.3151552]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000000582a55f47245dc009956e0157a84740f648de944d245dc09e82572657a84740d2e5289b4d245dc07b849a2155a84740c0779b374e245dc06342cc2555a847403df5a33c4e245dc088c2c2a453a84740b58762974d245dc034c467a153a84740bba35a9f4d245dc01e46521c51a847402f185c7347245dc0895869f750a847400582a55f47245dc009956e0157a84740",-116.567151487,47.315070287)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    def quad(mat,a,b,c,d): s.B.g.quad(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]),P(s.T(d[0],d[1]),d[2]))
    # five-bay front, middle three bays recessed 0.8 m behind the outer bays
    pwalls(-6.5,22.0,V0+0.4,8.87,0,EAVE)  # main block to recessed front plane
    s.walls(-6.5,-0.85,8.87,9.67,0,EAVE)  # outer bay projection, west
    s.walls(16.35,22.0,8.87,9.67,0,EAVE)  # outer bay projection, east
    s.box(-6.5,22.0,V0+0.4,9.67,EAVE,EAVE+0.35,mat='roof')  # flat roof
    s.band(-6.5,22.0,V0+0.4,9.67,0,1.45,mat='accent',off=0.08)  # raised basement
    # two-tone brick: ivory pressed brick street sides (front/east, wall), red brick other walls (roof mat, reddened)
    pseg((22.0,V0+0.4),(-6.5,V0+0.4),1.45,EAVE,'roof',0.045)  # south red-brick wall
    pseg((-6.5,9.67),(-6.5,V0+0.4),1.45,EAVE,'roof',0.045)  # west red-brick wall
    for fl in range(3):  #S2 east street elevation, regular
        for t in (0.18,0.42,0.66,0.88): s.win(((22.0,V0+0.4),(22.0,9.67)),t,1.5,2.0+fl*3.45,4.65+fl*3.45)
    for fl in range(3):  # south/west regular, on red-brick walls
        for t in (0.2,0.4,0.6,0.8): s.win(((-6.5,V0+0.4),(22.0,V0+0.4)),t,1.3,2.0+fl*3.45,4.65+fl*3.45)
        for t in (0.3,0.7): s.win(((-6.5,V0+0.4),(-6.5,9.67)),t,1.3,2.0+fl*3.45,4.65+fl*3.45)
    # front window banks: three sections per bay; centre bays recessed with diagonal-muntin banks above entry floor
    bays=[(-3.6,9.67),(1.9,8.87),(7.75,8.87),(13.4,8.87),(19.1,9.67)]
    for u,v in bays:
        seg=((u-2.8,v),(u+2.8,v))
        for fl,(h0,h1) in enumerate(((2.0,4.65),(5.45,8.1),(8.9,11.55))):
            if u==7.75 and fl==0: continue  # centred entrance bay
            for du in (-1.15,0.0,1.15): s.win(seg,(2.8+du)/5.6,0.88,h0,h1)
            if v<9.0 and fl>0:  # diagonal muntins across centre-bay banks
                for (a,b) in (((u-1.55,h0+0.15),(u+1.55,h1-0.15)),((u-1.55,h1-0.15),(u+1.55,h0+0.15))):
                    du,dh=b[0]-a[0],b[1]-a[1]; L=(du*du+dh*dh)**0.5; pu,ph=-dh/L*0.045,du/L*0.045
                    quad('trim',(a[0]+pu,v+0.13,a[1]+ph),(a[0]-pu,v+0.13,a[1]-ph),(b[0]-pu,v+0.13,b[1]-ph),(b[0]+pu,v+0.13,b[1]+ph))
        s.win(seg,0.5,1.2,0.45,1.35)  # basement window per bay, regular
    s.win(((4.95,8.87),(10.55,8.87)),0.5,2.1,1.45,4.15,'door')  # centred double doors
    s.box(6.35,9.15,8.8,9.25,4.15,4.62,mat='trim')  # bracketed entry entablature
    s.win(((4.95,8.87),(10.55,8.87)),0.5,0.55,4.72,5.27,'disc',mat='trim')  # terra-cotta rosette
    # terra-cotta attached columns / brick pilasters dividing the five bays, on their bay planes
    for u,v in ((-6.2,9.67),(-0.85,9.27),(4.9,8.87),(10.6,8.87),(16.2,9.27),(21.7,9.67)):
        s.box(u-0.34,u+0.34,v-0.05,v+0.42,1.45,12.15,mat='trim')
        s.box(u-0.48,u+0.48,v-0.05,v+0.55,11.65,12.15,mat='trim')  # capital
        s.box(u-0.48,u+0.48,v-0.05,v+0.55,1.45,1.95,mat='trim')  # base
    s.band(-6.5,22.0,V0+0.4,9.67,12.15,13.0,mat='trim',off=0.16)  # denticulated terra-cotta cornice
    for u in (-3.6,19.1):  # diamond brick panels on outer bays between floors
        quad('accent',(u,9.76,5.0),(u+0.62,9.76,5.62),(u,9.76,6.24),(u-0.62,9.76,5.62))
    for u in (1.9,7.75,13.4): s.box(u-1.55,u+1.55,8.9,9.0,4.82,5.32,mat='accent')  # basketweave panels under centre banks
    s.steps(((4.95,8.87),(10.55,8.87)),0.5,w=3.0,top=1.45,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 13.7m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
