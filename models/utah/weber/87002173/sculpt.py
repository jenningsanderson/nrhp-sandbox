#!/usr/bin/env python3
"""McGregor Apartments (802--810 Twenty-fifth St., Ogden).
Evidence: 1924-26 McGregor complex of three detached 3-story (+basement) brick flat-roof buildings, Prairie motifs: northern rectangular narrow side to Monroe 24 units; southern horizontal block two vestibules on 25th St facade; eastern horizontal block two vestibules to alley; two-color striated brick, pilasters with cast-stone Prairie motifs, tile entry surrounds, broad eave/cornice, flat-arched tri-part casements. Photo p.1: southern block on 25th + eastern/northern blocks behind. All three blocks modelled from their traces; garages demolished.
MATCH: Overlapping point-in traces 127/147 m2 rejected as partial splits; matched GERS is southern apartments trace 325 m2/25x15 m, northern/eastern blocks added from adjacent traces 59efce08/c6fe1702 at documented complex positions; identity_held for complex/split traces.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002173"; NAME='McGregor Apartments'; GERS="71504842-b7db-495f-8444-2f942a8f9db7"
ANG=0; EAVE=10.8; TOTAL=12.3
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95897973,41.22083062)
FOOTPRINTS=[
 {'gersId': '71504842-b7db-495f-8444-2f942a8f9db7', 'version': 2, 'outline': [[-111.9588389, 41.2208918], [-111.9591178, 41.2208952], [-111.9591206, 41.2207695], [-111.9588416, 41.220766], [-111.9588389, 41.2208918]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007d68d59d5dfd5bc02f7ab82e469c4440bc00a02f62fd5bc0f4eb3d4b469c4440e07a5e3b62fd5bc0263acb2c429c4440d68228a95dfd5bc0cc086f0f429c44407d68d59d5dfd5bc02f7ab82e469c4440",-111.95897973,41.22083062)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.8)  # southern block, 25th St
     block(s,U0+0.6,U1-0.6,V1+6,V1+16.5,10.8)  # northern block (trace 59efce08 north)
     block(s,U1+3,U1+15,V0-4,V1+10,10.8)  # eastern block (trace c6fe1702)

def openings(s):
     for b in [1.5,4.8,8.1]:
      rows(s,((U0+1.6,V0+0.6),(U1-1.6,V0+0.6)),7,1.7,b,b+1.9)
      rows(s,((U0+1.6,V1+6),(U1-1.6,V1+6)),7,1.7,b,b+1.9)
      rows(s,((U1+3,V0-2),(U1+3,V1+8)),7,1.7,b,b+1.9)
      rows(s,((U1+15,V1+8),(U1+15,V0-2)),7,1.5,b,b+1.9)
     for u in (CU-5,CU+5): s.win(((u-1,V0+0.6),(u+1,V0+0.6)),0.5,1.6,0.25,3.1,'door')

def refine(s):
     for (a,b,c,d) in [(U0+0.1,U1-0.1,V0+0.1,V1-0.1),(U0+0.1,U1-0.1,V1+5.5,V1+17),(U1+2.5,U1+15.5,V0-4.5,V1+10.5)]:
      s.box(a,b,c,d,10.8,11.35,mat='roof')  # broad cornice, flat roofs flat
     s.chimney(CU,CV,10.4,12.3,w=0.8)

def stage5(s):
    # McGregor: all three blocks windowed, vestibules, Prairie pilasters
    for b in (1.5,4.8,8.1):
        rows(s,((U0+1.6,V1+16.5),(U1-1.6,V1+16.5)),7,1.45,b,b+1.9)  # northern block, north
        rows(s,((U1-0.6,V1+7.2),(U1-0.6,V1+15.3)),4,1.25,b,b+1.9)  # northern block, east
        rows(s,((U0+0.6,V1+15.3),(U0+0.6,V1+7.2)),4,1.25,b,b+1.9)  # northern block, west
        rows(s,((U0+1.6,V1-0.6),(U1-1.6,V1-0.6)),7,1.45,b,b+1.9)  # southern block, north
        rows(s,((U1+3.8,V1+10),(U1+14.2,V1+10)),5,1.35,b,b+1.9)  # eastern block, north
        rows(s,((U1+14.2,V0-4),(U1+3.8,V0-4)),5,1.35,b,b+1.9)  # eastern block, south
    for u in (CU-5,CU+5):  # southern-block vestibules on 25th St
        s.walls(u-2.0,u+2.0,V0-1.5,V0+0.6,0,7.6)
        s.box(u-2.4,u+2.4,V0-1.9,V0+0.6,7.6,7.95,mat='roof')
        s.win(((u-1.0,V0-1.5),(u+1.0,V0-1.5)),0.5,1.55,0.2,3.25,'door')
        for dv in (-1.35,1.35): s.box(u+dv-0.30,u+dv+0.30,V0-1.72,V0-1.28,0,3.9,mat='trim')  # tile entry surround
        s.win(((u-1.25,V0-1.5),(u+1.25,V0-1.5)),0.5,2.0,4.7,6.7)
    for v in (CV-3.5,CV+4.5):  # eastern-block vestibules to alley (west)
        s.walls(U1+1.45,U1+3,V0+v-CV-2.0,V0+v-CV+2.0,0,7.6)
        s.box(U1+1.1,U1+3,v-2.4,v+2.4,7.6,7.95,mat='roof')
        s.win(((U1+1.45,v-1.0),(U1+1.45,v+1.0)),0.5,1.55,0.2,3.25,'door')
        s.win(((U1+1.45,v-1.25),(U1+1.45,v+1.25)),0.5,2.0,4.7,6.7)
    for (a,b,c,d) in [(U0+0.6,U1-0.6,V0+0.6,V1-0.6),(U0+0.6,U1-0.6,V1+6,V1+16.5),(U1+3,U1+15,V0-4,V1+10)]:
        for (u,v) in ((a,c),(a,d),(b,c),(b,d)):
            s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,10.8,mat='wall')  # Prairie pilasters
            s.pyramid(u,v,0.62,0.62,10.35,11.05,mat='trim')  # cast-stone Prairie motif caps
        s.band(a-0.08,b+0.08,c-0.08,d+0.08,10.28,10.82,mat='trim',off=0.12)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + basement eave 10.8 all blocks, cornice 11.35, chimney 12.3.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
