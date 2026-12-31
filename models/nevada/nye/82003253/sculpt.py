#!/usr/bin/env python3
"""Tonapah Volunteer Firehouse and Gymnasium (Brougher and Burro Sts., Tonopah).
Evidence: Firehouse 1907 two-story pitched roof behind high metal false front 35x50ft horizontal corrugated iron, cornice console ends, three 2nd-floor double-hung, two double vehicle openings+central doorway, early hipped front porch three posts, side 2-over-2 both levels; adjacent gymnasium 1+2-story masses 70ft deep x30ft wide common wall similar false front cornice consoles, small central entry flanked two double-hung each side, front 1-story + taller 1.5-story gym proper independent pitched metal roofs clerestory eaves (survey+photo looking SE viewed).
MATCH: Same point as Water Co; combined documented ~358m2 matches chosen 398m2 at 9.5m; Water Co assigned 119m2, duplicate avoided.
Frame u at -161.99 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.45..13.93 m, V -9.51..9.60 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003253"; NAME='Tonapah Volunteer Firehouse and Gymnasium'; GERS="124da333-8847-412e-be1b-fdeb85092b16"
ANG=-161.99; EAVE=7.4; TOTAL=9.2
U0,U1,V0,V1=-10.45,13.93,-9.51,9.60
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.44, 0.44, 0.44, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="metal"
ANCHOR=(-117.22964016666667, 38.06857316666667)
FOOTPRINTS=[
 {'gersId': '124da333-8847-412e-be1b-fdeb85092b16', 'version': 1, 'outline': [[-117.229561, 38.068684], [-117.229825, 38.068616], [-117.229756, 38.068452], [-117.229569, 38.068501], [-117.229603, 38.068583], [-117.229527, 38.068603], [-117.229561, 38.068684]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f9db9e20b14e5dc015e126a3ca08434068b3ea73b54e5dc0bdfdb968c8084340d3838252b44e5dc043acfe08c30843403acb2c42b14e5dc0245f09a4c40843401004c8d0b14e5dc0e107e753c708434023a30392b04e5dc029b4acfbc7084340f9db9e20b14e5dc015e126a3ca084340",-117.22964016666667,38.06857316666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U0+10.7,V0,V1,0,EAVE); s.roof_gable(U0,U0+10.7,V0+0.6,V1,EAVE-0.6,TOTAL,axis='v',over=0.3)
    s.walls(U0+10.7,U1,V0,V0+7,0,4.2); s.walls(U0+10.7,U1,V0+7,V1,0,6.2); s.roof_gable(U0+10.7,U1,V0+7,V1,6.2,8.4,axis='v',over=0.3)
    s.box(U0,U0+10.7,V0-0.25,V0+0.35,0,EAVE+0.7,mat='wall'); s.box(U0+10.7,U1,V0-0.25,V0+0.35,0,5.2,mat='wall')
    #2
    W(F,[0.12,0.24,0.36],1.15,4.9,6.9); W(F,[0.13,0.35],2.9,0.2,3.4,'door'); W(F,[0.24],1.1,0.2,2.9,'door')
    W(F,[0.56,0.66,0.84,0.94],1.05,1.4,3.4); W(F,[0.75],1.2,0.2,2.9,'door')
    W(B,[0.2,0.45,0.7,0.9],1.05,1.6,3.6); W(B,[0.2,0.45],1.05,4.9,6.9); W(L,[0.3,0.6,0.85],1.05,1.6,3.6); W(R,[0.4,0.75],1.05,2.2,4.2)
    s.box(U0+1,U0+9.7,V0-2.0,V0,0.15,0.4,mat='trim')
    for u in (U0+1.6,U0+5.3,U0+9.1): s.column(u,V0-1.75,0.4,3.5,0.12)
    s.roof_hip(U0+0.8,U0+9.9,V0-2.2,V0+0.2,3.5,4.5,1.5,over=0.2)
    #3
    s.band(U0,U0+10.7,V0-0.25,V0+0.35,EAVE+0.35,EAVE+0.7); s.band(U0+10.7,U1,V0-0.25,V0+0.35,4.85,5.2)
    for u in (U0+0.3,U0+10.4,U0+11.0,U1-0.3): s.box(u-0.25,u+0.25,V0-0.45,V0+0.1,4.4,5.0,mat='trim')

    #5 judge fix: high metal false fronts + cornice consoles (openings re-cut
    # on panel face), vehicle openings, hipped porch, gym clerestory eaves
    s.box(U0,U0+10.7,V0-0.52,V0-0.18,0,EAVE+1.15,mat='roof')
    s.box(U0+10.7,U1,V0-0.52,V0-0.18,0,6.05,mat='roof')
    s.box(U0-0.15,U0+10.85,V0-0.72,V0-0.05,EAVE+0.82,EAVE+1.22,mat='trim')
    s.box(U0+10.55,U1+0.15,V0-0.72,V0-0.05,5.72,6.12,mat='trim')
    for u in (U0+0.35,U0+10.35,U0+11.05,U1-0.35): s.box(u-0.34,u+0.34,V0-0.85,V0-0.1,4.25,5.15,mat='trim')
    FP=((U0,V0-0.56),(U1,V0-0.56))
    W(FP,[0.12,0.24,0.36],1.2,4.9,6.95); W(FP,[0.13,0.35],3.0,0.18,3.5,'door'); W(FP,[0.24],1.15,0.18,2.95,'door')
    W(FP,[0.56,0.66,0.84,0.94],1.1,1.35,3.45); W(FP,[0.75],1.25,0.18,2.95,'door')
    for u in (U0+1.6,U0+5.3,U0+9.1): s.column(u,V0-1.85,0.38,3.55,0.18,mat='trim')
    s.roof_hip(U0+0.7,U0+10.0,V0-2.35,V0-0.35,3.55,4.65,1.6,over=0.18)
    W(R,[0.28,0.5,0.72],1.05,4.55,5.9); s.band(U0+10.7,U1,V0+7,V1,5.95,6.25,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Firehouse 2 stories/gym 1.5; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
