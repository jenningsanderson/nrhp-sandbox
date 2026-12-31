#!/usr/bin/env python3
"""Navajo Nation Council Chamber (04001155), W008-013 Circle Boulevard, Window Rock.
Evidence: 1935 Navajo Nation Council Chamber: flat-roofed octagonal Dakota-sandstone structure 70 ft diameter, 30 ft high, monumental hogan form, two tiers on radiating ponderosa vigas, battered rectangular piers projecting from eight corners rising 10+ ft above parapet, half-story octagonal clerestory recessed ~14 ft rising ~10 ft, east-facing main entrance with hand-adzed lintel, windowless north wall, two main-floor windows flanking entrance walls, eight clerestory window groups, canales. Aerial photo viewed.
MATCH: score 115.0 point-in-footprint, dist 0.0 m, area 590.6 m2, exact name, margin 115; footprint bbox includes corner piers/steps, octagon built to documented 70 ft. Identity certain.
Frame: u width 21.3 m at 0 deg, v depth 21.3 m, centre offset (-5.0,1.9) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001155"; NAME="Navajo Nation Council Chamber"; GERS="af6e2060-ad6f-455e-a284-1b7b76c407ee"
ANG=0; EAVE=5.5; TOTAL=9.1; W=21.3; D=21.3; OU=-5.0; OV=1.9
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.55, 0.44, 0.36, 1]; ACCENT=[0.32, 0.22, 0.16, 1]; TEXTURE="ashlar"  # stage-5 : red Dakota sandstone (was pale tan)
ANCHOR=(-109.05076267,35.68004085)
FOOTPRINTS=[
 {'gersId': 'af6e2060-ad6f-455e-a284-1b7b76c407ee', 'version': 2, 'outline': [[-109.050814, 35.6801494], [-109.0508223, 35.6802039], [-109.0509583, 35.6801325], [-109.0509851, 35.6800148], [-109.0508933, 35.6799113], [-109.0508579, 35.6799588], [-109.0507955, 35.6799489], [-109.0507952, 35.6799375], [-109.0507476, 35.6799378], [-109.050753, 35.6799538], [-109.0506964, 35.6799832], [-109.0506608, 35.6799852], [-109.0506556, 35.6800172], [-109.0506507, 35.6800473], [-109.0506681, 35.6800541], [-109.0506703, 35.6800603], [-109.0506829, 35.680059], [-109.0506836, 35.6800846], [-109.0507191, 35.6801374], [-109.0507359, 35.6801344], [-109.0507704, 35.6801464], [-109.050814, 35.6801494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000740b5d8940435bc06fb2b2220fd74140141a2dac40435bc04b8ee0eb10d741406dfd99e642435bc02e39ee940ed741405545025743435bc0e36597b90ad7414079c5f8d541435bc026d75e5507d74140914f7e4141435bc04f50d4e308d741402dd2c43b40435bc0c039c89008d74140cdb2823a40435bc079e9263108d741406e96dc723f435bc03728ab3308d7414021cb82893f435bc03de5e2b908d7414099011d9c3e435bc02bea82b009d741401ccccb063e435bc0cbe149c109d74140fe56fcf03d435bc0d75bb9cd0ad7414040016fdc3d435bc0d69d38ca0bd74140d41c6a253e435bc05f8143030cd741403958a42e3e435bc06be745370cd74140da7d7d633e435bc0dc2c5e2c0cd74140631c6d663e435bc0b2c11d030dd7414015f252fb3e435bc0abe408be0ed74140eccec9413f435bc03a71dea40ed74140b6e67dd23f435bc0fe3e88090fd74140740b5d8940435bc06fb2b2220fd74140",-109.05076267,35.68004085)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    OCT=[(OU+10.65*math.cos(math.radians(22.5+45*i)),OV+10.65*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    s.prism(OCT,0,EAVE,mat='wall',cap='roof')
    CLR=[(OU+6.4*math.cos(math.radians(22.5+45*i)),OV+6.4*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    s.prism(CLR,EAVE,8.6,mat='wall',cap='roof')
    # Stage 2: openings/features
    s.win(((OU+9.84,OV-4.08),(OU+9.84,OV+4.08)),0.5,2.0,0.15,3.4,'door')
    s.win(((OU+9.84,OV+4.08),(OU+4.08,OV+9.84)),0.5,1.7,1.6,3.6)
    s.win(((OU+4.08,OV-9.84),(OU+9.84,OV-4.08)),0.5,1.7,1.6,3.6)
    for i in range(8):
        a=CLR[i]; b=CLR[(i+1)%8]
        if i!=2: s.win((a,b),0.5,2.2,6.3,8.0)
    # Stage 3: materials/refinement
    for i in range(8):
        px,py=OCT[i]
        s.box(px-0.85,px+0.85,py-0.85,py+0.85,0,8.9,mat='wall')
        s.box(px-1.0,px+1.0,py-1.0,py+1.0,8.9,9.1,mat='accent')
    s.box(OU+9.7,OU+10.6,OV-1.7,OV+1.7,3.55,3.95,mat='accent')
    for i in range(8):
        a=OCT[i]; b=OCT[(i+1)%8]; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        s.box(mx-0.18,mx+0.18,my-0.18,my+0.18,EAVE-0.3,EAVE-0.02,mat='accent')  # canales
    # stage-5: radiating ponderosa vigas projecting THROUGH the eight corner piers
    # (two tiers, per nomination: 'two tiers supported by radiating vigas').
    for i in range(8):
        ang=math.radians(22.5+45*i); dx,dy=math.cos(ang),math.sin(ang); px,py=-dy,dx
        for r0,r1,h0,h1,w in ((8.2,12.6,EAVE-0.75,EAVE-0.2,0.28),(4.6,8.0,7.95,8.4,0.24)):
            pts=[(OU+dx*r0+px*w,OV+dy*r0+py*w),(OU+dx*r1+px*w,OV+dy*r1+py*w),
                 (OU+dx*r1-px*w,OV+dy*r1-py*w),(OU+dx*r0-px*w,OV+dy*r0-py*w)]
            s.prism(pts,h0,h1,mat='accent',cap='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5 m/total 9.1 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
