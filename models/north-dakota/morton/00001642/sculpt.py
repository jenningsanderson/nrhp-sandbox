#!/usr/bin/env python3
"""German Evangelical St. Johns Church--Deutsche Evangelische St. Johannes Kirche (00001642), 624 Church Ave., Hebron.
Evidence: Gothic Revival light-brown Hebron brick church, lancet/decorated windows, three-step buttresses with dark stone shoulder capping, ashlar sandstone foundation, corbelled dripline below steeply pitched roof eaves, tall central bell tower with spire over entrance. Section 7 + Photos read/viewed 2026-12-30.
Match: score 37.0 >=34, 3.0m from point, but 804.8m2 footprint merges church with adjacent hall/school mass; held merged, church nave/tower placed in west portion, remainder as low hall. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='00001642'; NAME='German Evangelical St. Johns Church--Deutsche Evangelische St. Johannes Kirche'; GERS='cdc815b7-8a3c-4776-a527-6b50b42d9f19'
ANG=-83; EAVE=7.0; TOTAL=24.0
WALL=[0.72, 0.55, 0.38, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.45, 0.32, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-102.0468346467, 46.9036998867)
FOOTPRINTS=[
 {"gersId": 'cdc815b7-8a3c-4776-a527-6b50b42d9f19', "version": 1, "outline": [[-102.0467593, 46.9034859], [-102.0468012, 46.9037338], [-102.0465163, 46.9037562], [-102.046537, 46.9038785], [-102.0468493, 46.9038539], [-102.0468506, 46.9038615], [-102.046935, 46.9038549], [-102.0469296, 46.903823], [-102.0469699, 46.9037882], [-102.0469587, 46.903722], [-102.0469849, 46.90372], [-102.0469519, 46.9035245], [-102.0468628, 46.9035315], [-102.0468539, 46.9034785], [-102.0467593, 46.9034859]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f0000002b12b81afe8259c0d5720c6da573474078da75cafe8259c018a5958cad734740c7ce801ffa8259c053477d48ae73474074435376fa8259c05d876a4ab2734740cbd53494ff8259c0586e0e7cb173474012b3a899ff8259c0874ecfbbb17347406b82a8fb008359c028ea7184b1734740b84d02e5008359c0b22fd978b07347405e190a8e018359c05fc1ec54af734740d030105f018359c07e569929ad734740f939f4cc018359c0dd5ed218ad7347400bbf8a42018359c04051d9b0a67347408959d4ccff8259c0f2b391eba67347402a0c80a7ff8259c0cf11f92ea57347402b12b81afe8259c0d5720c6da5734740',-102.0468346467,46.9036998867)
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
    s.walls(U0+8,U1-1,V0+1.5,V0+13.5,0,EAVE)
    s.roof_gable(U0+8,U1-1,V0+1.5,V0+13.5,EAVE,12.0,axis="u")
    s.walls(U0+3.2,U0+8.6,V0+4.6,V0+10.4,0,16.5)
    s.walls(U0+6,U1-2,V0+15.5,V1-1.5,0,4.2)  # hall lowered (stage-5: church dominates)
    s.roof_gable(U0+6,U1-2,V0+15.5,V1-1.5,4.2,6.3,axis="u")

def identity(s):
    s.win(((U0+3.2,V0+4.6),(U0+3.2,V0+10.4)),0.5,1.7,0.3,3.6,"gothic")
    s.win(((U0+3.2,V0+4.6),(U0+3.2,V0+10.4)),0.5,1.25,6.2,9.6,"gothic")
    s.win(((U0+3.2,V0+4.6),(U0+3.2,V0+10.4)),0.5,1.5,12.2,15.4,"gothic")
    for t in (0.16,0.36,0.56,0.76,0.92):
        s.win(((U0+8,V0+1.5),(U1-1,V0+1.5)),t,1.15,1.8,5.9,"gothic")
        s.win(((U0+8,V0+13.5),(U1-1,V0+13.5)),t,1.15,1.8,5.9,"gothic")
    for t in (0.2,0.4,0.6,0.8): s.win(((U0+6,V1-1.5),(U1-2,V1-1.5)),t,1.2,1.2,3.6)

def finish(s):
    s.cone(U0+5.9,V0+7.5,3.9,16.5,24.0,seg=4)
    s.cyl(U0+5.9,V0+7.5,0.1,24.0,25.0,mat="trim",seg=6)
    for i in range(5):
        u=U0+11+i*6.2
        s.box(u-0.45,u+0.45,V0+0.85,V0+1.65,0,5.6,mat="wall")
        s.box(u-0.45,u+0.45,V0+13.35,V0+14.15,0,5.6,mat="wall")
    s.steps(((U0+3.2,V0+4.6),(U0+3.2,V0+10.4)),0.5,w=2.6,top=0.3,n=2)
    # stage-5 fix: stepped buttresses, taller lancets, corbelled dripline; hall already lowered
    for i in range(5):
        u=U0+11+i*6.2
        for v0,v1 in ((V0+0.55,V0+1.65),(V0+13.35,V0+14.45)):
            s.box(u-0.62,u+0.62,v0,v1,0,2.0,mat="wall"); s.box(u-0.5,u+0.5,v0+0.1,v1-0.1,2.0,3.9,mat="wall")
            s.box(u-0.38,u+0.38,v0+0.2,v1-0.2,3.9,5.9,mat="accent")  # dark stone shoulder capping
    for t in (0.16,0.36,0.56,0.76,0.92):
        s.win(((U0+8,V0+1.5),(U1-1,V0+1.5)),t,1.35,1.55,6.25,"gothic")
        s.win(((U0+8,V0+13.5),(U1-1,V0+13.5)),t,1.35,1.55,6.25,"gothic")
    s.band(U0+8,U1-1,V0+1.5,V0+13.5,6.45,7.0,mat="accent",off=0.16)  # corbelled dripline
    s.brackets(((U0+8,V0+1.5),(U1-1,V0+1.5)),6.45,n=16); s.brackets(((U0+8,V0+13.5),(U1-1,V0+13.5)),6.45,n=16)
    s.band(U0+8,U1-1,V0+1.5,V0+13.5,0,0.85,mat="accent",off=0.09)  # ashlar foundation

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 7.0m ridge 12.0m; tower spire total 24.0m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
