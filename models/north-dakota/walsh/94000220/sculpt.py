#!/usr/bin/env python3
"""Pisek School (94000220), E end of Main St. at Lovick Ave., Pisek.
Evidence read/viewed 2026-12-30: Pisek School 1913 Classical Revival, raised basement+2 floors+high attic under bell-cast deck roof, red pressed brick, poured concrete foundation, Bedford limestone trim/banding, symmetrical west facade 3 bays with projecting central entrance bay and fully pedimented gable, double doors with sidelights, grouped triple windows with continuous limestone sills, wide frieze/eaves with consoles, hipped dormers west/north/south/east, rear exit. Section 7 read; Photos PDF fetched.
Match: certain: point-in footprint score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='94000220'; NAME='Pisek School'; GERS='68cb23bb-52b9-43be-b6bf-5cf61cced660'
ANG=-88.9; EAVE=9.8; TOTAL=13.2
WALL=[0.56, 0.27, 0.2, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-97.70619397499999,48.31022975)
FOOTPRINTS=[
 {"gersId": '68cb23bb-52b9-43be-b6bf-5cf61cced660', "version": 1, "outline": [[-97.7061046, 48.3103259], [-97.7062886, 48.3103236], [-97.7062833, 48.3101336], [-97.7060994, 48.3101359], [-97.7061046, 48.3103259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000882359d1306d58c007cd53c2b827484068a219d5336d58c0a79608afb827484080cddebe336d58c004b23275b22748406aae89bb306d58c063e87d88b2274840882359d1306d58c007cd53c2b8274840',-97.70619397499999,48.31022975)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.07),X(0.93),Y(0.07),Y(0.93),0,9.8)
    s.roof_hip(X(0.07),X(0.93),Y(0.07),Y(0.93),9.8,12.5,3.6)
    s.box(X(0.21000000000000002),X(0.79),Y(0.21000000000000002),Y(0.79),12.5,13.2,mat="roof")

def identity(s):
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.083,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.250,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.750,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.917,1.1,1.0,2.6,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.167,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.167,1.1,1.0,2.6,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.500,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.500,1.1,1.0,2.6,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.833,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.833,1.1,1.0,2.6,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.083,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.250,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.417,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.583,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.750,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.917,1.15,3.8,6.2,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.167,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.167,1.15,3.8,6.2,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.500,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.500,1.15,3.8,6.2,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.833,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.833,1.15,3.8,6.2,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.083,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.250,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.417,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.583,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.750,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.917,1.15,7.2,9.4,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.167,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.167,1.15,7.2,9.4,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.500,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.500,1.15,7.2,9.4,"rect")
    s.win(((X(0.93),Y(0.07)),(X(0.93),Y(0.93))),0.833,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.93)),(X(0.07),Y(0.07))),0.833,1.15,7.2,9.4,"rect")
    s.win(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.5,1.8,0.15,3.2,"door")

def finish(s):
    s.roof_gable(X(0.3),X(0.7),Y(0.07)-0.25,Y(0.07)+1.6,9.8,11.5,axis="v",over=0.15)
    s.dormer(X(0.25),Y(0.11000000000000001),"S",9.4,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.75),Y(0.11000000000000001),"S",9.4,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.7),Y(0.8),11.399999999999999,13.6,0.85)
    s.steps(((X(0.07),Y(0.07)),(X(0.93),Y(0.07))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# bell cupola on deck roof, limestone banding/sills, pedimented central bay columns
    s.box(X(0.5)-1.15,X(0.5)+1.15,Y(0.5)-1.15,Y(0.5)+1.15,13.2,14.7,mat="wall")
    for seg in (((X(0.5)-1.15,Y(0.5)-1.15),(X(0.5)+1.15,Y(0.5)-1.15)),
                ((X(0.5)+1.15,Y(0.5)-1.15),(X(0.5)+1.15,Y(0.5)+1.15)),
                ((X(0.5)-1.15,Y(0.5)+1.15),(X(0.5)-1.15,Y(0.5)-1.15))):
        s.win(seg,0.5,0.95,13.45,14.5,"arch")
    s.pyramid(X(0.5),Y(0.5),1.45,1.45,14.7,16.3)
    s.box(X(0.5)-0.07,X(0.5)+0.07,Y(0.5)-0.07,Y(0.5)+0.07,16.3,17.2,mat="trim")
    for h in (2.85,6.35,9.55):
        s.band(X(0.07),X(0.93),Y(0.07),Y(0.93),h,h+0.30,mat="trim",off=0.07)
    s.brackets(((X(0.09),Y(0.06)),(X(0.91),Y(0.06))),9.85,n=16)
    for f in (0.34,0.66):
        s.column(X(f),Y(0.07)-0.45,0.4,9.6,0.22)
    s.box(X(0.30),X(0.70),Y(0.07)-0.62,Y(0.07)+0.02,9.6,9.95,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.8m, total 13.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
