#!/usr/bin/env python3
"""Burdick, E. E., House (248 Prospect St., Tonopah).
Evidence: 1906 single-story undressed irregular stone, square plan 35 ft to a side, single hipped roof with bellcast eaves, classical cornice with wood brackets, flat deck of pyramidal form demarcated by balustrade, two opposing hipped dormers front/rear, symmetrical plan/elevation, central doorway flanked by double-hung windows, hipped front porch almost full north facade enclosed with four-light casements (c.1907 rear photo viewed).
MATCH: Nearest 12.9 m, 11.2x12.5 m vs documented 10.7 m square + porch - size-convergent assumptive.
Frame u at -136.54 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.09..6.09 m, V -5.43..5.43 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003223"; NAME='Burdick, E. E., House'; GERS="afca835a-641a-4b9b-a35f-45696f62bf5c"
ANG=-136.54; EAVE=3.8; TOTAL=6.2
U0,U1,V0,V1=-6.09,6.09,-5.43,5.43
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.46, 0.4, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-117.23125565000001, 38.065198550000005)
FOOTPRINTS=[
 {'gersId': 'afca835a-641a-4b9b-a35f-45696f62bf5c', 'version': 4, 'outline': [[-117.2311597, 38.0652009], [-117.2312482, 38.0652739], [-117.2313516, 38.0651962], [-117.2312631, 38.0651232], [-117.2311597, 38.0652009]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cee90d52cb4e5dc0bb95ca8058084340911040c5cc4e5dc025e428e55a08434025f8f076ce4e5dc068695d595808434062d1be03cd4e5dc0fe1afff455084340cee90d52cb4e5dc0bb95ca8058084340",-117.23125565000001,38.065198550000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0+1.9,V1,0.45,3.8)  # stage-5: main block behind enclosed porch
    s.roof_hip(U0,U1,V0+1.9,V1,3.8,5.65,2.9,over=0.45)
    # stage 2: openings / identity features
    W(((U1,V1),(U0,V1)),[0.333, 0.667],1.0,1.1,2.8)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,1.1,2.8); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,1.1,2.8)
    s.walls(U0,U1,V0,V0+1.9,0,2.8,sides='SEW'); s.roof_hip(U0,U1,V0,V0+1.9,2.8,3.7,1.6,over=0.35)
    W(((U0,V0),(U1,V0)),[0.2,0.4,0.6,0.8],1.2,0.9,2.6)
    W(((U0,V0+1.9),(U1,V0+1.9)),[0.5],1.1,0.05,2.6,'door')
    # stage 3: materials / refinement
    s.dormer(0,V0+3.1,'S',4.35,1.6,1.2,depth=1.8); s.dormer(0,V1-2.2,'N',4.35,1.6,1.2,depth=1.8)
    s.brackets(((U0,V0+1.9),(U1,V0+1.9)),3.75,n=10)

    # stage 5 fix: enclosed porch legible, flat deck + seated balustrade
    s.box(U0,U1,V0,V0+1.9,0,0.35,mat='accent')
    for _t in [0.16,0.38,0.62,0.84]: s.win(((U0,V0),(U1,V0)),_t,1.45,0.85,2.6,mat='roof')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.05,2.6,'door'); s.steps(((U0,V0),(U1,V0)),0.5,w=1.8,top=0.35,n=2)
    s.band(U0,U1,V0,V0+1.9,2.62,2.85,mat='trim',off=0.13)
    s.box(-2.45,2.45,-1.5,3.4,5.55,5.88,mat='roof')
    s.rail(((-2.45,-1.5),(2.45,-1.5)),5.88,6.2,n=12); s.rail(((-2.45,3.4),(2.45,3.4)),5.88,6.2,n=12)
    s.rail(((-2.45,-1.5),(-2.45,3.4)),5.88,6.2,n=12); s.rail(((2.45,-1.5),(2.45,3.4)),5.88,6.2,n=12)
    s.band(U0,U1,V0+1.9,V1,3.5,3.8,mat='trim',off=0.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story, truncated pyramid deck; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
