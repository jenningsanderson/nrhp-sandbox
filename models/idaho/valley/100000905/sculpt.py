#!/usr/bin/env python3
"""Payette Lakes Club (100000905), 1585 Warren Wagon Rd., McCall, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1914-15 Payette Lakes Club/Inn: three-story side-gabled wood-frame T plan, main section 33x100 ft, three front-facing (east/lake) gables, jerkinhead north/south ends with six large wooden brackets each, cross-gable brackets, steep corrugated-metal roof (orig. shingles), wide eaves/exposed rafter tails, gabled dormers (seven east), 34x16 ft recessed front porch under cross-gable on eight square timbers with low balustrade, multi-light casements/French doors/double-hung multi-light, clapboard with board-and-batten gable ends, SW kitchen ell 22x24 ft, brick chimneys. Photos viewed: east/southeast elevations, dark stained siding, white shutters, metal roof; roof plan figure also viewed.
MATCH: Top candidate score 90 point-in-footprint, 595 m2 T/complex outline 33x25 m vs documented main 30.5x10.1 m plus ell/porch; decisive margin. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000905"; NAME='Payette Lakes Club'; GERS="3b6fb2cf-6518-4063-8c9c-2c487c5a82e9"
ANG=90; EAVE=9.0; TOTAL=13.8; W=30.5; D=10.1
WALL=[0.3, 0.2, 0.14, 1]; ROOF=[0.72, 0.74, 0.72, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="wood"
ANCHOR=(-116.1275569,44.9239277)
FOOTPRINTS=[
 {'gersId': '3b6fb2cf-6518-4063-8c9c-2c487c5a82e9', 'version': 4, 'outline': [[-116.127693, 44.923868], [-116.127694, 44.923787], [-116.127455, 44.923786], [-116.127454, 44.92389], [-116.127376, 44.923889], [-116.127374, 44.923986], [-116.12746, 44.923987], [-116.127459, 44.924084], [-116.127622, 44.924085], [-116.127624, 44.923981], [-116.127667, 44.923981], [-116.127669, 44.923868], [-116.127693, 44.923868]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000066bb421f2c085dc014e97e4e417646404f7974232c085dc027bc04a73e7646408c2d043928085dc05740a19e3e764640a46fd23428085dc0fc8c0b0742764640e692aaed26085dc02c11a8fe41764640161747e526085dc01efb592c4576464015e3fc4d28085dc0ee76bd34457646402d25cb4928085dc0e1606f6248764640021077f52a085dc0b1dcd26a48764640d28bdafd2a085dc00c90680245764640d27135b22b085dc00c90680245764640a2ed98ba2b085dc014e97e4e4176464066bb421f2c085dc014e97e4e41764640",-116.1275569,44.9239277)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: east/lake front = -v face, main 33x100 ft section along u
    # (north +u), SW kitchen ell at -u/+v. Stage-5: jerkinhead ends, three
    # front cross-gables with large brackets, seven east dormers, casement/
    # French-door mix (plain dark sash, white shutters), square porch timbers.
    s=UVSculptor(PTS,T,_th)
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    def tri(mat,pts): s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    def brackets(u_list,v,h,along='u'):
        for u in u_list:  # large stepped wooden brackets under eave
            for i in range(3):
                if along=='u': s.box(u-0.13,u+0.13,v-0.13-i*0.16,v+0.30,h-0.95+i*0.30,h-0.62+i*0.30,mat='wall')
                else: s.box(u-0.30,u+0.13+i*0.16,v-0.13,v+0.13,h-0.95+i*0.30,h-0.62+i*0.30,mat='wall')
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2+1.7,W2-1.7,-D2,D2,EAVE,13.2,axis='u',over=0.85)  # main roof, clipped ends
    for sgn in (-1,1):                                  # jerkinheads N/S
        ue=sgn*W2; ui=sgn*(W2-1.7)
        tri('roof',[(ue,-D2-0.85,EAVE),(ue,D2+0.85,EAVE),(ui,0,13.2)])
        tri('wall',[(ue,-D2,EAVE),(ue,D2,EAVE),(ue,0,11.55)])
        for v in (-3.6,-2.2,-0.75,0.75,2.2,3.6):        # six brackets each end
            for i in range(3):
                s.box(ue-0.30-0.16*i if sgn<0 else ue-0.13,ue+0.13 if sgn<0 else ue+0.30+0.16*i,
                      v-0.13,v+0.13,EAVE-0.95+i*0.30,EAVE-0.62+i*0.30,mat='wall')
    s.walls(-W2,-W2+7.3,D2,D2+6.7,0,6.4)                # SW kitchen ell 22x24 ft
    s.roof_gable(-W2,-W2+7.3,D2,D2+6.7,6.4,9.2,axis='v',over=0.6)
    for cu,cw,ch in ((-10.5,4.6,11.3),(10.5,4.6,11.3)):  # side cross-gables (front)
        s.walls(cu-cw/2,cu+cw/2,-D2-1.15,-D2+1.6,0,8.1)
        s.roof_gable(cu-cw/2,cu+cw/2,-D2-1.15,-D2+2.2,8.1,ch,axis='v',over=0.55)
        brackets([cu-1.9,cu-1.15,cu-0.4,cu+0.4,cu+1.15,cu+1.9],-D2-1.15,8.1)
        dark(( (cu-cw/2,-D2-1.15),(cu+cw/2,-D2-1.15)),0.5,1.15,5.6,7.45)
    # centre cross-gable over recessed porch 34x16 ft
    s.box(-5.2,5.2,-D2-4.9,-D2,0,0.38,mat='wall')       # porch deck, seated
    s.walls(-5.2,5.2,-D2-1.4,-D2,0,6.2)
    s.roof_gable(-5.2,5.2,-D2-4.9,-D2+2.0,6.2,10.75,axis='v',over=0.65)
    brackets([-4.6,-2.8,-0.95,0.95,2.8,4.6],-D2-4.55,6.2)
    for u in (-4.9,-3.5,-2.1,-0.7,0.7,2.1,3.5,4.9):    # eight square timbers
        s.box(u-0.19,u+0.19,-D2-4.85,-D2-4.47,0.38,6.2,mat='wall')
    s.rail(((-5.2,-D2-4.9),(5.2,-D2-4.9)),0.38,1.28,n=17)
    s.steps(((-5.2,-D2-4.9),(5.2,-D2-4.9)),0.5,w=2.6,top=0.38,n=2)
    s.column(0,-D2-3.2,10.55,12.35,0.05)                # flagpole on gable peak
    F=((-W2,-D2),(W2,-D2))
    for u in (-13.6,-6.6,6.6,13.6):                     # ground French doors + transoms
        dark(F,(u+W2)/W,1.55,0.35,3.05); dark(F,(u+W2)/W,1.55,3.15,3.55)
    for u in (-13.6,-10.5,-6.6,-3.4,3.4,6.6,10.5,13.6):  # upper casements + shutters
        for h0 in (4.15,7.05):
            dark(F,(u+W2)/W,1.02,h0,h0+1.75)
            for du in (-0.72,0.72): s.box(u+du-0.16,u+du+0.16,-D2-0.16,-D2+0.02,h0,h0+1.75,mat='accent')
    dark(((-5.2,-D2-1.4),(5.2,-D2-1.4)),0.5,1.7,0.38,3.25)  # entry under porch
    for u in (-13.9,-7.0,-3.6,0,3.6,7.0,13.9):          # seven east dormers
        s.dormer(u,-D2+0.55,'S',9.25,w=1.18,h=1.45,depth=1.65)
    for u in (-10.5,0,10.5): s.dormer(u,D2-0.55,'N',9.25,w=1.18,h=1.45,depth=1.65)  # west, reduced
    for i in range(25):                                 # exposed rafter tails, front eave
        u=-14.4+i*1.2; s.box(u-0.08,u+0.08,-D2-0.95,-D2-0.15,EAVE-0.28,EAVE-0.05,mat='wall')
    for seg in (((W2,-D2),(W2,D2)),((-W2,D2),(-W2,-D2))):
        for t in (0.30,0.70):
            for h0 in (1.2,4.2,7.1): dark(seg,t,1.0,h0,h0+1.75)
    s.chimney(-9.0,1.5,11.0,13.8,0.85); s.chimney(10.5,1.0,11.0,13.6,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 13.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
