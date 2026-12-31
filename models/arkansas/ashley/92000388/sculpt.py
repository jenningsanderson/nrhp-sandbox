#!/usr/bin/env python3
"""First United Methodist Church (92000388), 204 S. Main, Hamburg.
Evidence: 1910 Gothic Revival single-story brick sanctuary on raised basement, red/buff brick, composition sloping + built-up flat roofs, two square crenelated east towers (smaller south entrance tower 3 lancets over pointed-arch double door; north belfry tower louvered lancets in buff panels, double door, concrete stair), recessed gable central pointed stained window, buttresses stone offsets, north monumental tripartite stained window + smaller 45-degree west tower, south stained bays buttresses, chimney west of south gable. Sympathetic two-story brick addition wraps west/south (1950 rear), 6/6 windows, pointed-arch east door. Photos viewed east + north. Photos PDF placeholder; plates in Text viewed.
MATCH: score 90.0 point-in-footprint, area 1432.5m2, margin 90; footprint is whole sanctuary+addition complex (52.8x31.2m), flagged merged/complex; model masses both documented parts within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="92000388"; NAME='First United Methodist Church'; GERS="1acd2fff-b0de-4390-8426-48e2d8054585"
ANG=0; EAVE=8.0; TOTAL=12.0
WALL=[0.48, 0.25, 0.2, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.45, 0.55, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-91.79806774,33.22484008)
FOOTPRINTS=[{'gersId': '1acd2fff-b0de-4390-8426-48e2d8054585', 'version': 4, 'outline': [[-91.798145, 33.2249546], [-91.7984021, 33.2249635], [-91.7984155, 33.2246924], [-91.7981557, 33.2246835], [-91.7981552, 33.2246947], [-91.7979329, 33.224687], [-91.7979267, 33.2248124], [-91.7978518, 33.2248098], [-91.7978487, 33.2248725], [-91.7978808, 33.2248737], [-91.7978767, 33.2249565], [-91.7981445, 33.2249658], [-91.798145, 33.2249546]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d21dc4ce14f356c0d90af54fcb9c4040b2231f0519f356c098a59d9acb9c4040a647533d19f356c073d476b8c29c40406c27a5fb14f356c0b439ce6dc29c404078488cf914f356c0d20ac2cbc29c4040c279275511f356c00e6b2a8bc29c4040bc46263b11f356c01dde18a7c69c40408103ff0010f356c000694991c69c4040fe69fef30ff356c087a2409fc89c4040ce86a17a10f356c0829d51a9c89c4040632f6f6910f356c0e542e55fcb9c4040de3eabcc14f356c0f7dbe8adcb9c4040d21dc4ce14f356c0d90af54fcb9c4040",-91.79806774,33.22484008)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-1,17,-3,12.5,0,7.2)  # original sanctuary block
    s.roof_gable(-1,17,-3,12.5,7.2,TOTAL,axis='u',over=0.35)
    s.walls(16.5,20.2,-3.2,1.2,0,10.2)  # south entrance tower
    s.walls(16.5,20.2,8.3,12.8,0,11.4)  # north belfry tower
    s.box(16.2,20.5,-3.5,1.5,10.2,10.55,mat='trim'); s.box(16.2,20.5,8.0,13.1,11.4,11.75,mat='trim')
    s.walls(-31,-1,-16,12.5,0,7.4); s.box(-31.3,-0.7,-16.3,12.8,7.4,7.75,mat='roof')  # west two-story addition
    s.walls(-8,14,-16,-3.6,0,7.4); s.box(-8.3,14.3,-16.3,-3.3,7.4,7.75,mat='roof')  # south addition
    s.walls(-3.2,0.2,10.2,13.4,0,8.6)  # smaller NW tower (45deg read simplified)
def openings(s):
    Ef=((17,12.5),(17,-3)); N=((-1,12.5),(17,12.5)); S=((17,-3),(-1,-3))
    s.win(Ef,0.5,3.2,3.2,8.6,'gothic')
    for t in (0.28,0.72): s.win(Ef,t,1.4,1.2,3.0,'gothic')
    st=((20.2,1.2),(20.2,-3.2)); nt=((20.2,12.8),(20.2,8.3))
    s.win(st,0.5,1.7,0.4,3.2,'gothic')
    for t in (0.28,0.5,0.72): s.win(st,t,0.65,6.4,9.2,'gothic')
    s.win(nt,0.5,1.7,0.4,3.2,'gothic')
    for t in (0.32,0.68): s.win(nt,t,0.75,8.0,10.6,'gothic'); s.win(nt,t,0.8,4.6,6.4)
    s.win(N,0.5,4.2,2.2,7.0,'gothic'); s.win(N,0.16,1.6,2.2,5.6,'gothic'); s.win(N,0.84,1.6,2.2,5.6,'gothic')
    for t in (0.25,0.5,0.75): s.win(S,t,1.5,2.0,5.8,'gothic')
    addS=((14,-16),(-8,-16)); addE=((14,-3.6),(14,-16)); addW=((-31,12.5),(-31,-16))
    for seg in (addS,addW):
        for t in (0.15,0.35,0.55,0.75,0.92): s.win(seg,t,1.25,1.1,3.1); s.win(seg,t,1.25,4.4,6.5)
    s.win(addE,0.5,1.5,0.35,3.1,'gothic'); s.win(addE,0.22,1.2,4.4,6.5); s.win(addE,0.8,1.2,4.4,6.5)
def refine(s):
    for u,v in ((16.5,-3.2),(16.5,1.2),(16.5,8.3),(16.5,12.8)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,5.2,mat='wall')  # stepped buttress reads
    for i in range(5):
        s.box(16.4+i*0.85,17.0+i*0.85,-3.55,-3.2,10.55,11.05,mat='wall')  # crenellation south tower
        s.box(16.4+i*0.85,17.0+i*0.85,12.75,13.1,11.75,12.25,mat='wall')
    s.band(-31,14,-16,12.5,3.55,3.8,mat='trim',off=0.05)  # buff band (approx over complex)
    s.chimney(1.5,-3.4,7.0,10.4,0.85)
    s.steps(((20.2,9.6),(20.2,11.6)),0.5,w=1.9,top=0.5,n=4)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 12.0m from nomination form, story count and photo proportion; Overture height 4.579083442687988 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
