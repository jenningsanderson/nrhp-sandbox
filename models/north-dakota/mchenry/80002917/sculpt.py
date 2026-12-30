#!/usr/bin/env python3
"""McHenry County Courthouse (80002917), In Towner, Towner.
Evidence: Buff-brown brick courthouse over concrete basement, limestone water line, paired sandstone columns supporting entablature/pediment at front pavilion, Corinthian pilasters, pressed-metal frieze/cornice, stubby metal dome with antefixae on short tower with alternating windows; front paired columns, two-story entrance surround, keystone arches. Section 7 + Photos read/viewed 2026-12-30.
Match: held assumptive nearest: 606.7m2, 31.7x22.6m, Overture height 9.4m, 20.9m from NRHP point; courthouse scale/dome form converges. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='80002917'; NAME='McHenry County Courthouse'; GERS='43f0f613-f1d3-4b84-825a-15624a155813'
ANG=90; EAVE=9.5; TOTAL=16.8
WALL=[0.62, 0.45, 0.32, 1]; ROOF=[0.3, 0.32, 0.31, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-100.4044582571, 48.3431122762)
FOOTPRINTS=[
 {"gersId": '43f0f613-f1d3-4b84-825a-15624a155813', "version": 2, "outline": [[-100.4043384, 48.3429904], [-100.4043384, 48.3430827], [-100.4043122, 48.3430827], [-100.4043122, 48.3431531], [-100.4043384, 48.3431531], [-100.4043384, 48.343248], [-100.4043927, 48.343248], [-100.4043927, 48.3432609], [-100.4045295, 48.3432609], [-100.4045295, 48.343248], [-100.4045959, 48.343248], [-100.4045959, 48.3431531], [-100.4046173, 48.3431531], [-100.4046173, 48.3430827], [-100.4045959, 48.3430827], [-100.4045959, 48.3429904], [-100.4045295, 48.3429904], [-100.4045295, 48.3429744], [-100.4043927, 48.3429744], [-100.4043927, 48.3429904], [-100.4043384, 48.3429904]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001500000016212baee01959c0c56b031ce72b484016212baee01959c064294822ea2b4840ed174740e01959c064294822ea2b4840ed174740e01959c0b102d770ec2b484016212baee01959c0b102d770ec2b484016212baee01959c06e35eb8cef2b48406f4feb91e11959c06e35eb8cef2b48406f4feb91e11959c06dbf21f9ef2b48401a31b3cfe31959c06dbf21f9ef2b48401a31b3cfe31959c06e35eb8cef2b484020a633e6e41959c06e35eb8cef2b484020a633e6e41959c0b102d770ec2b484055b9f53fe51959c0b102d770ec2b484055b9f53fe51959c064294822ea2b484020a633e6e41959c064294822ea2b484020a633e6e41959c0c56b031ce72b48401a31b3cfe31959c0c56b031ce72b48401a31b3cfe31959c0c0aecb95e62b48406f4feb91e11959c0c0aecb95e62b48406f4feb91e11959c0c56b031ce72b484016212baee01959c0c56b031ce72b4840',-100.4044582571,48.3431122762)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.prism(UV,0,EAVE,cap="roof")
    s.walls(CU-4.5,CU+4.5,V1-0.6,V1+0.9,0,EAVE)
    s.roof_gable(CU-4.5,CU+4.5,V1-0.6,V1+0.9,EAVE,11.3,axis="v")

def identity(s):
    for h0,h1 in ((1.6,4.2),(5.6,8.2)):
        for t in (0.12,0.26,0.74,0.88): s.win(SEG_E,t,1.15,h0,h1,"arch")
        for t in (0.18,0.38,0.62,0.82): s.win(SEG_S,t,1.1,h0,h1); s.win(SEG_N,t,1.1,h0,h1)
    s.win(((CU-4.5,V1+0.9),(CU+4.5,V1+0.9)),0.5,2.0,0.5,3.6,"door")
    s.win(((CU-4.5,V1+0.9),(CU+4.5,V1+0.9)),0.5,1.7,5.4,8.4,"arch")

def finish(s):
    for du in (-3.4,-2.4,2.4,3.4): s.column(CU+du,V1+1.35,0.5,9.3,r=0.34)
    s.cyl(CU,CV,3.1,9.5,13.0,mat="wall",seg=8)
    s.cone(CU,CV,3.7,13.0,16.2,seg=8)
    s.cyl(CU,CV,0.16,16.2,17.0,mat="trim",seg=8)
    s.band(U0,U1,V0,V1,0,1.1,mat="accent",off=0.07)
    s.band(U0,U1,V0,V1,8.95,9.5,mat="trim",off=0.1)
    s.steps(SEG_E,0.5,w=3.6,top=0.5,n=3)
    # stage-5 fix: stubby dome on short tower enlarged, entablature/pediment, frieze, capitals
    s.box(CU-5.1,CU+5.1,V1+0.55,V1+1.55,8.85,9.55,mat="accent")  # entablature over paired columns
    s.roof_gable(CU-5.1,CU+5.1,V1+0.45,V1+1.65,9.55,11.15,axis="v",over=0.12)  # pediment
    for du in (-3.4,-2.4,2.4,3.4):
        s.box(CU+du-0.52,CU+du+0.52,V1+0.85,V1+1.85,8.35,8.9,mat="accent")  # Corinthian capitals
        s.box(CU+du-0.52,CU+du+0.52,V1+0.85,V1+1.85,0.4,0.95,mat="accent")
    for du in (-4.35,4.35): s.box(CU+du-0.34,CU+du+0.34,V1+0.72,V1+1.05,0.5,8.85,mat="accent")  # pilasters
    s.band(U0,U1,V0,V1,8.35,8.95,mat="accent",off=0.13)  # pressed-metal frieze/cornice
    s.cyl(CU,CV,4.25,9.3,13.9,mat="wall",seg=8)  # short tower, enlarged
    for i in range(8):
        a=i*math.pi/4; s.box(CU+4.15*math.cos(a)-0.28,CU+4.15*math.cos(a)+0.28,CV+4.15*math.sin(a)-0.28,CV+4.15*math.sin(a)+0.28,10.4,13.2,mat="accent")  # tower pilasters
    s.cone(CU,CV,4.95,13.9,17.3,seg=8)  # stubby dome cap
    for i in range(8):
        a=i*math.pi/4+0.39; s.box(CU+4.65*math.cos(a)-0.16,CU+4.65*math.cos(a)+0.16,CV+4.65*math.sin(a)-0.16,CV+4.65*math.sin(a)+0.16,13.75,14.3,mat="accent")  # antefixae

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m two stories (Overture height 9.41); dome/finial total 16.8m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
