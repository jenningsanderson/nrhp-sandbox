#!/usr/bin/env python3
"""United States Post Office Coalgate (09000214), 38 N. Main St., Coalgate.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1940-42 US Post Office Coalgate: 1-story + basement, buff polychromatic brick, Art Moderne flat roof, nearly square plan, loading dock/small workroom rear, asymmetrical west facade with 5 windows, centered entrance, tall slender window far right, four large metal double-casement windows with surrounding panes forming band continuing on north elevation, oversized transom above entrance, chimney stack rear, buff concrete accents. Photos 1-2 mural interior viewed; exterior described in text.
MATCH: score 103.9 point-in-footprint + name 'Coalgate Post Office', area 373.1m2, margin 90.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -11.8deg from east; model rect u[-12.7,12.7] v[-9.4,9.4] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000214"; NAME='United States Post Office Coalgate'; GERS="377d912f-af8c-4d94-a107-4bbace9b0cc9"
ANG=-11.8; EAVE=4.6; TOTAL=5.4
U0,U1,V0,V1=-12.7,12.7,-9.4,9.4
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.34, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-96.21781414,34.53917586)
FOOTPRINTS=[
 {'gersId': '377d912f-af8c-4d94-a107-4bbace9b0cc9', 'version': 2, 'outline': [[-96.2177989, 34.5392271], [-96.2177921, 34.5392601], [-96.2179632, 34.5392843], [-96.2179969, 34.5391221], [-96.2178199, 34.5390972], [-96.2178133, 34.5391286], [-96.217773, 34.5391229], [-96.2177663, 34.539155], [-96.2177157, 34.5391479], [-96.2177021, 34.5392134], [-96.2177989, 34.5392271]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b526cc6af00d58c0f7cec36405454140f0b4464ef00d58c0d3c4967906454140d1eeeb1bf30d58c085df974407454140480845a9f30d58c08206f6f301454140c0bae0c2f00d58c0beae152301454140910832a7f00d58c04cab7c2a02454140ea3c2afeef0d58c02903acfa01454140f02a10e2ef0d58c0c93cf20703454140d9d4d40def0d58c0821a63cc0245414050f1c9d4ee0d58c05148d7f104454140b526cc6af00d58c0f7cec36405454140",-96.21781414,34.53917586)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.28,mat='roof')
    s.box(U1,U1+3.2,-4,3,0,3.4,mat='wall')  # rear loading dock/workroom E
    [s.win(Lf,t,2.6,1.5,3.9) for t in (0.16,0.36,0.64,0.84)]  # west facade large windows
    s.win(Lf,0.5,1.9,0.2,3.1,'door'); s.win(Lf,0.5,2.4,3.25,4.15)  # entrance + oversized transom
    s.win(Lf,0.95,0.8,1.2,4.1)  # tall slender window
    [s.win(F,t,2.2,1.6,3.9) for t in (0.15,0.32,0.49,0.66,0.83)]  # north window band
    [s.win(Bk,t,1.6,1.6,3.8) for t in (0.2,0.45,0.7)]
    [s.win(Rt,t,1.5,1.6,3.8) for t in (0.3,0.65)]
    s.band(U0,U1,V0,V1,4.15,4.6,mat='trim',off=0.09)  # Moderne parapet band
    s.chimney(U1-2.2,-5.5,4.4,6.6,1.0)  # rear chimney stack
    s.box(U0-0.35,U0+0.1,-9.4,9.4,4.0,4.35,mat='trim')  # brick band over facade windows
    s.steps(Lf,0.5,w=2.6,top=0.7,n=3); s.column(U0-2.6,V1+1.5,0,6.4,0.05,mat='trim')  # steps + flagpole NE
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
