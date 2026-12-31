#!/usr/bin/env python3
"""St. Maries Masonic Temple No. 63 (11000699), 208 S. 8th St., St. Maries.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Three-story Neoclassical/Greek Revival Masonic temple, footprint 37x81 ft, east-west, front west, concrete/stucco raised foundation, gabled composition roof, entry door glass-block trim pedimented hood consoles split stairs, foundation 1/1 windows flanking, four colossal inset pilasters with ionic-like volutes supporting large pediment/entablature, two louvered vents in pediment, 1/1 windows between pilasters with bracketed sills and 8-triangular-pane fixed windows above, north elevation west third mimics front, rear five foundation windows, south mirror, chimney near SE roof. Exterior photo looking northeast viewed (Photos in Text PDF; Photos PDF is a 1.9KB stub).
MATCH: Point-in-footprint 649.8 m2 but outline 23.5x26.8 m is merged/oversize vs stated 11.3x24.7 m temple; identity by point+corner lot, footprint_problem merged. Temple modelled as 24.7x11.3 m block in western/northern part of outline, front west. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.9m at 0deg, v depth 26.8m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: foundation band offset lowered so tall foundation windows (0.30-2.10 m) are not buried by it (was reading as slits); wider/taller entry with glass-block sidelights and trim surround; rear foundation windows added. Stage-5 fix (HELD round): north/south fenestration corrected: tall windows western third only, five foundation + small high paired windows rear two-thirds; triangular pediment with raking cornice and louver vents over colossal pilasters; light foundation. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="11000699"; NAME="St. Maries Masonic Temple No. 63"; GERS="c0acdd1e-dbf7-43be-a1e1-80c98594b6de"
ANG=0; EAVE=9.2; TOTAL=11.0; W=25.86; D=26.79
U0=-18.17; U1=7.69; V0=-13.26; V1=13.54
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-116.568466613,47.316963638)
FOOTPRINTS=[
 {'gersId': 'c0acdd1e-dbf7-43be-a1e1-80c98594b6de', 'version': 2, 'outline': [[-116.5683962, 47.3170861], [-116.5687074, 47.3170855], [-116.5687062, 47.3168437], [-116.5683986, 47.3168444], [-116.568399, 47.3169229], [-116.5683647, 47.316923], [-116.568365, 47.3170018], [-116.5683958, 47.3170017], [-116.5683962, 47.3170861]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ec8a749a60245dc012c2fe4696a8474090ffb8b365245dc09544f64196a847401382b0ae65245dc0c9b898558ea84740e68585a460245dc0dbf5775b8ea84740100533a660245dc03f6df9ed90a84740dbac551660245dc0d42cd0ee90a847403acc971760245dc0f6e2d58393a84740c30bc79860245dc06123ff8293a84740ec8a749a60245dc012c2fe4696a84740",-116.568466613,47.316963638)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    def tri(mat,a,b,c): s.B.g.triangle(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]))
    def quad(mat,a,b,c,d): s.B.g.quad(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]),P(s.T(d[0],d[1]),d[2]))
    x1=U0+24.2
    pwalls(U0,x1,-5.6,5.6,0,EAVE)
    s.roof_gable(U0,x1,-5.6,5.6,EAVE,TOTAL,axis='u',over=0.35)
    s.band(U0,x1,-5.6,5.6,0,1.5,mat='trim',off=0.02)  # light raised foundation, behind window planes
    s.win(((U0,5.6),(U0,-5.6)),0.5,1.9,0.2,3.0,'door')  # west entry, widened to read
    for v in (-1.45,1.45): s.win(((U0,5.6),(U0,-5.6)),(5.6-v)/11.2,0.55,0.35,2.85)  # glass-block sidelights
    for v in (-1.95,1.95): s.box(U0-0.34,U0-0.04,v-0.16,v+0.16,0.15,3.1,mat='trim')  # entry surround jambs
    s.box(U0-0.34,U0-0.04,-2.1,2.1,2.98,3.18,mat='trim')  # entry surround head
    for t in (0.24,0.5,0.76): s.win(((U0,5.6),(U0,-5.6)),t,1.0,4.1,7.3); s.win(((U0,5.6),(U0,-5.6)),t,1.05,7.65,8.35)  #S2 between pilasters + blind triangular-pane window above
    for t in (0.16,0.84): s.win(((U0,5.6),(U0,-5.6)),t,1.1,0.3,2.1)  # tall foundation windows flanking entry
    # north (and mirrored south) elevation per text/photo: tall windows only in western third,
    # five foundation windows with small high paired windows over the rear two-thirds
    for v,sgn in ((5.6,1),(-5.6,-1)):
        seg=((U0,v),(x1,v))
        for u in (U0+2.3,U0+5.5):
            s.win(seg,(u-U0)/24.2,1.1,0.3,2.1); s.win(seg,(u-U0)/24.2,1.0,4.1,7.1); s.win(seg,(u-U0)/24.2,1.05,7.65,8.35)
        s.box(U0+1.2,U0+6.6,v+sgn*0.02,v+sgn*0.42,7.32,7.55,mat='trim')  # pedimented hood over western pair
        tri('trim',(U0+1.2,v+sgn*0.42,7.55),(U0+6.6,v+sgn*0.42,7.55),(U0+3.9,v+sgn*0.42,8.05))
        for u in (U0+10.2,U0+13.2,U0+16.2,U0+19.2,U0+22.2):
            s.win(seg,(u-U0)/24.2,1.1,0.3,2.1)  # tall foundation window, regular five
            for du in (-0.42,0.42): s.win(seg,(u+du-U0)/24.2,0.55,7.55,8.55)  # small high paired window below entablature
        s.seg((U0,v),(x1,v),8.62,8.95,'trim',0.09)  # side entablature line
    for v in (-4.6,-1.55,1.55,4.6):
        s.box(U0-0.42,U0-0.05,v-0.42,v+0.42,3.3,8.65,mat='trim')  # colossal pilasters
        s.box(U0-0.52,U0-0.02,v-0.55,v+0.55,8.25,8.65,mat='trim')  # squared ionic-like capitals
    s.box(U0-0.5,U0+0.1,-5.9,5.9,8.65,9.2,mat='trim')  # entablature
    # large triangular pediment over pilasters/entablature, raking cornice, paired louver vents at peak
    tri('wall',(U0-0.5,-5.9,9.2),(U0-0.5,5.9,9.2),(U0-0.5,0,TOTAL))
    for sgn in (-1,1):
        quad('trim',(U0-0.62,sgn*5.95,9.08),(U0-0.62,sgn*5.55,9.08),(U0-0.62,0,TOTAL-0.28),(U0-0.62,0,TOTAL+0.08))
    for v in (-0.85,0.85): s.box(U0-0.66,U0-0.5,v-0.22,v+0.22,9.85,10.45,mat='accent')  # louvered pediment vents
    s.box(U0-0.75,U0+1.15,-1.5,1.5,3.05,3.35,mat='trim')  # entry hood
    tri('trim',(U0-0.75,-1.5,3.35),(U0-0.75,1.5,3.35),(U0-0.75,0,3.95))  # pedimented entry hood
    for v in (-4.4,-2.2,0.0,2.2,4.4): s.win(((x1,-5.6),(x1,5.6)),(v+5.6)/11.2,1.1,0.3,2.1)  # rear five tall foundation windows
    s.chimney(U0+22.5,-3.8,TOTAL-1.0,TOTAL+0.85,0.65)  #S3 near southeast roof corner
    s.steps(((U0,5.6),(U0,-5.6)),0.5,w=3.2,top=0.35,n=2)  #S3
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
