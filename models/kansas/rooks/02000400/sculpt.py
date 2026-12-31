#!/usr/bin/env python3
"""Rooks County Courthouse (02000400), 115 N. Walnut St., Stockton.
Evidence: 1921-24 Classical Revival four-story courthouse, approx 97x77x45 ft, Bedford limestone veneer/dressed detailing over brick, flat roof with dentil cornice, rusticated base, east primary facade to Walnut St with five recessed centre bays defined by hexastyle fluted Ionic columns in antis + paired Ionic pilasters, seven bays E/W, five N, three S, centre entrances each facade, paired metal casement windows (6 lights; transoms first/second floors), inscription Rooks County Court House under east cornice, torcheres, c.1974 four-story south limestone addition (elevator/stair, ramp entrance, salvaged windows). Photos 1-3 viewed.
MATCH: score 115.0 point-in-footprint, name-sim 1.00, dist 0.0m, area 731.9m2, margin 100.9; footprint 24.1x31.7m converges with stated 77x97ft (E-W x N-S). Identity confident. Note duplicate candidate appearance under demolished 05000555 is this courthouse, not that building.
Anchor = primary footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (footprint axes ~cardinal).
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF='02000400'; NAME='Rooks County Courthouse'; GERS='ed98a7e7-23a9-49da-a098-1172cfe8ee0b'
EAVE=12.8; TOTAL=13.7
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.28, 0.3, 0.33, 1]; TEXTURE='stone'
ANCHOR=(-99.27410778,39.43749878)
FOOTPRINTS=[
 {'gersId': 'ed98a7e7-23a9-49da-a098-1172cfe8ee0b', 'version': 2, 'outline': [[-99.2739692, 39.4373662], [-99.2739667, 39.4376263], [-99.2740253, 39.4376266], [-99.2740252, 39.437642], [-99.2741895, 39.437643], [-99.2741896, 39.4376318], [-99.2742441, 39.4376322], [-99.2742468, 39.437369], [-99.2741929, 39.4373686], [-99.274193, 39.4373571], [-99.2740256, 39.4373561], [-99.2740255, 39.4373665], [-99.2739692, 39.4373662]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000001f871cb688d158c01ab09a9dfbb743405b2ca0ab88d158c04b2f7b2304b84340b47169a189d158c00a6eff2504b84340e911fea089d158c092ad2ea704b8434006da1d528cd158c0632992af04b84340d03989528cd158c045589e5104b84340be2720378dd158c09956f95404b84340174273428dd158c061a417b5fbb74340e89260608cd158c00ea6bcb1fbb74340b2f2cb608cd158c032964451fbb743401391aba289d158c0621ae148fbb74340483140a289d158c0d9ee1ea0fbb743401f871cb688d158c01ab09a9dfbb74340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(0)

W=24.1; D=31.7; W2=W/2; D2=D/2
S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); E=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def stage1(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall')  # parapet/cornice mass, flat roof
    s.box(-W2+0.5,W2-0.5,-D2+0.5,D2-0.5,TOTAL-0.15,TOTAL,mat='roof')
    s.box(-8,8,-D2-0.7,-D2,0,12.2,mat='wall')  # c.1974 south addition projection
def stage2(s):
    for seg in (E,Wf):
        for i in range(7):
            t=(i+0.5)/7
            if i==3: s.win(seg,t,1.7,0.15,3.0,'door')
            else: s.win(seg,t,1.6,0.9,3.1)
            s.win(seg,t,1.6,4.3,7.3); s.win(seg,t,1.6,8.3,11.3)
    for i in range(5):
        t=(i+0.5)/5
        if i==2: s.win(N,t,1.6,0.15,3.0,'door')
        else: s.win(N,t,1.5,0.9,3.1)
        s.win(N,t,1.5,4.3,7.3); s.win(N,t,1.5,8.3,11.3)
    for i in range(3):  # south addition bays
        u=-5+i*5; seg=((u+1.0,-D2-0.7),(u-1.0,-D2-0.7))
        if i==1: s.win(seg,0.5,1.6,0.15,3.0,'door')
        else: s.win(seg,0.5,1.5,0.9,3.1)
        s.win(seg,0.5,1.5,4.3,7.3); s.win(seg,0.5,1.5,8.3,11.0)
def stage3(s):
    for v in (-11.3,-6.8,-2.3,2.3,6.8,11.3):  # hexastyle Ionic columns, east
        s.column(W2+0.55,v,3.6,12.3,0.42,mat='trim')
    s.box(W2-0.2,W2+1.0,-13.2,13.2,12.3,13.1,mat='trim')  # east entablature
    s.box(W2+0.95,W2+1.03,-7,7,12.5,12.95,mat='accent')  # inscription band, lettering not modelled
    s.band(-W2,W2,-D2,D2,0,2.6,mat='trim',off=0.08)  # rusticated base / high foundation
    s.band(-W2,W2,-D2,D2,12.55,13.05,mat='trim',off=0.14)  # dentil cornice (dentils simplified)
    s.steps(E,0.5,w=3.2,top=0.45,n=2)
    for v in (-3.2,3.2): s.column(W2+2.6,v,0,3.2,0.09,mat='accent')  # torcheres

def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.8m/total 13.7m from nomination dimensions/form and photo proportion; see README.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ks1-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
