#!/usr/bin/env python3
"""Van Schaick, Nellie Mae Kellogg, House (11000575), 4141 N. Pontatoc Rd., Tucson.
Evidence: 1953 Joesler Ranch crescent, mortar-washed burnt adobe, complex telescoping gabled red terra-cotta tile roof, split-level NW wing, arched breezeway, recessed entry porch posts/brackets, vented brick chimney + weathervane, steel casements. Section 7 read.
MATCH: identity_held: nearest 21m score19 area492m2; crescent size converges, assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 28m at 49.2deg, v depth 16m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000575"; NAME="Van Schaick, Nellie Mae Kellogg, House"; GERS="8e802be0-a0dc-4b7d-8a24-bd1c07ddfdfc"
ANG=49.2; EAVE=3.7; TOTAL=6.2; W=28; D=16
WALL=[0.78, 0.66, 0.54, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.12, 0.15, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-110.90431002,32.28406096)
FOOTPRINTS=[{'gersId': '8e802be0-a0dc-4b7d-8a24-bd1c07ddfdfc', 'version': 2, 'outline': [[-110.9042924, 32.2841162], [-110.9043697, 32.2841188], [-110.9043705, 32.2841029], [-110.9044608, 32.2841059], [-110.9044643, 32.2840323], [-110.9044414, 32.2840252], [-110.904445, 32.2839541], [-110.9042974, 32.2839488], [-110.9042999, 32.2838992], [-110.904225, 32.2838965], [-110.9042161, 32.2840732], [-110.9041711, 32.2840716], [-110.9041668, 32.284159], [-110.904232, 32.2841613], [-110.9042338, 32.2841266], [-110.9042918, 32.2841286], [-110.9042924, 32.2841162]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000005e013beddfb95bc0c4a16deb5d244040933f7331e1b95bc0e2163d015e244040e63dce34e1b95bc07119dc7b5d244040e5208dafe2b95bc0e28c06955d24404092393bbee2b95bc0fbc09f2b5b24404080892e5ee2b95bc0b49e10f05a244040f701486de2b95bc05688a29b58244040e7b63302e0b95bc085de2c6f58244040ab11b00ce0b95bc027ae19cf5624404070ce88d2deb95bc0747973b856244040118134addeb95bc0c5d5b7825c244040411f76f0ddb95bc077dc4b755c24404041086ddeddb95bc09aee75525f244040c9ffe4efdeb95bc0f924c1655f24404005bc71f7deb95bc03b76ab425e2440409fc2b6eadfb95bc0dc6d72535e2440405e013beddfb95bc0c4a16deb5d244040",-110.90431002,32.28406096)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # crescent one-room-wide plan: arc segments, telescoping tile caps, breezeway VOID at one joint
    angs=[-55,-36,-18,0,18,54]; hs=[4.4,4.0,3.7,3.7,3.5,3.4]  # gap at 36deg = breezeway
    for a_deg,h in zip(angs,hs):
        a=math.radians(a_deg); cu=17*math.sin(a); cv=9*(math.cos(a)-1)
        tx,tv=math.cos(a),-math.sin(a); rx,rv=math.sin(a),math.cos(a)
        pts=[(cu+tx*dx+rx*dy,cv+tv*dx+rv*dy) for dx,dy in ((-3.6,-3.25),(3.6,-3.25),(3.6,3.25),(-3.6,3.25))]
        base=0.55 if a_deg==-55 else 0.0  # split-level NW wing raised
        s.prism(pts,base,h,mat='wall')
        top=[(cu+(p[0]-cu)*0.52,cv+(p[1]-cv)*0.30) for p in pts]
        s.prism(pts,h,h+0.18,mat='roof'); s.prism(top,h+0.18,h+1.55,mat='roof',cap='roof')  # stepped tile hip
        s.win((pts[3],pts[2]),0.5,1.8,base+1.0,base+2.9)
        s.win((pts[1],pts[0]),0.5,1.5,base+1.0,base+2.8)
    # breezeway void: arch bridge over open gap between 18deg and 54deg segments
    a=math.radians(36); cu=17*math.sin(a); cv=9*(math.cos(a)-1)
    tx,tv=math.cos(a),-math.sin(a); rx,rv=math.sin(a),math.cos(a)
    for sgn in (-1,1):
        s.box(cu+tx*sgn*2.6-0.35,cu+tx*sgn*2.6+0.35,cv+tv*sgn*2.6-0.35,cv+tv*sgn*2.6+0.35,0,3.3,mat='wall')
    bridge=[(cu+tx*dx+rx*dy,cv+tv*dx+rv*dy) for dx,dy in ((-3.4,-3.25),(3.4,-3.25),(3.4,3.25),(-3.4,3.25))]
    s.prism(bridge,3.3,3.85,mat='wall'); s.prism(bridge,3.85,4.05,mat='roof',cap='roof')
    s.seg(bridge[3],bridge[2],2.75,3.3,mat='trim',off=0.06)  # arch band over void
    # recessed entry porch on concave side + walled patio arc
    for a_deg in range(-24,25,12):
        a=math.radians(a_deg)
        s.column(17*math.sin(a)-math.sin(a)*5.2,9*(math.cos(a)-1)-math.cos(a)*5.2,0,3.1,0.13,mat='trim')
        s.box(17*math.sin(a)-math.sin(a)*5.2-0.3,17*math.sin(a)-math.sin(a)*5.2+0.3,
              9*(math.cos(a)-1)-math.cos(a)*5.2-0.3,9*(math.cos(a)-1)-math.cos(a)*5.2+0.3,2.65,3.1,mat='trim')
    for a_deg in range(-30,31,15):
        a1,a2=math.radians(a_deg),math.radians(a_deg+15)
        p1=(17*math.sin(a1)-math.sin(a1)*8.2,9*(math.cos(a1)-1)-math.cos(a1)*8.2)
        p2=(17*math.sin(a2)-math.sin(a2)*8.2,9*(math.cos(a2)-1)-math.cos(a2)*8.2)
        s.seg(p1,p2,0,1.75,mat='wall',off=0.0)
    s.chimney(-3,0.5,4.6,6.4,1.05)
    for dx in (-0.28,0.28): s.box(-3+dx-0.11,-3+dx+0.11,0.28,0.72,6.05,6.4,mat='accent')  # vents
    s.column(-3,0.5,6.4,7.25,0.05,mat='accent'); s.box(-3.6,-2.4,0.42,0.58,6.95,7.12,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
