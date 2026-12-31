#!/usr/bin/env python3
"""Texarkana US Post Office and Courthouse (00000245), Fifth St. and State Line Ave., Texarkana.
Evidence: 1933 five-story Beaux-Arts post office/courthouse on State Line Ave; rusticated Texas pink granite plinth (basement+1st), gray Arkansas limestone walls, south primary facade with four colossal two-story Ionic columns bracketed by Tuscan pilasters, three arched entries, dentiled entablature at fifth floor, setback penthouse with inscription, east/west three-bay projected end blocks + seven-bay midsection, tall two-story courtroom windows at north ends, north loading platform canopy. Section 7 read; Photos PDF placeholder, photo sheets in Text PDF.
MATCH: score 37.4 dist 2.6m area 2024m2 name 'United States Post Office', margin large over 65m2 neighbour; 33x63m cardinal rectangle fits long E/W elevations.
Frame: u width 31.6m at 180deg, v depth 63.5m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000245"; NAME="Texarkana US Post Office and Courthouse"; GERS="e1ecfe0e-13c2-4a74-b786-5cee76d21a7d"
ANG=180; EAVE=13.5; TOTAL=16.2; W=31.6; D=63.5
U0=-15.8; U1=15.8; V0=-22.1; V1=41.4
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.28, 0.25, 1]; TEXTURE="ashlar"
ANCHOR=(-94.04308511,33.42559009)
FOOTPRINTS=[
 {'gersId': 'e1ecfe0e-13c2-4a74-b786-5cee76d21a7d', 'version': 6, 'outline': [[-94.0432712, 33.4252318], [-94.0432712, 33.4252161], [-94.043231, 33.4252159], [-94.0431555, 33.4252168], [-94.0431019, 33.4252175], [-94.0430533, 33.425218], [-94.0429969, 33.4252188], [-94.0429252, 33.4252195], [-94.0429228, 33.4253382], [-94.0429232, 33.4254814], [-94.0429191, 33.4254815], [-94.0429149, 33.4254815], [-94.0429166, 33.4255927], [-94.0429171, 33.4256078], [-94.042923, 33.4256078], [-94.0429237, 33.4256879], [-94.0429243, 33.4257275], [-94.0429245, 33.4257412], [-94.0429245, 33.42579], [-94.0429461, 33.4257899], [-94.0429594, 33.4257899], [-94.0430027, 33.4257898], [-94.0430591, 33.4257896], [-94.0430983, 33.4257895], [-94.0431126, 33.4257895], [-94.0431305, 33.4257894], [-94.0431486, 33.4257894], [-94.0431621, 33.4257894], [-94.0431755, 33.4257893], [-94.0432083, 33.4257892], [-94.0432445, 33.4257893], [-94.0432444, 33.425694], [-94.0432493, 33.425694], [-94.0432702, 33.425694], [-94.0432706, 33.4256904], [-94.0432707, 33.4256583], [-94.0432707, 33.4256531], [-94.0432708, 33.4255734], [-94.0432712, 33.4252318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000027000000f53691f4c48257c00f1ce1fe6db64040f53691f4c48257c0c89d2d7b6db6404019cbf44bc48257c09e1e80796db640401f49490fc38257c0dada0c816db640404fb9782ec28257c0ec17ec866db6404008dfa062c18257c0d4d51d8b6db6404015d51176c08257c07bd2d3916db64040278b5649bf8257c08c0fb3976db640402d90453fbf8257c0a85e6d7b71b64040570ff340bf8257c03507ad2c76b64040ecb7c02fbf8257c0c9c6832d76b64040b600231ebf8257c0c9c6832d76b64040275d4425bf8257c04bf553d279b640401b3c5d27bf8257c015f6fe507ab64040c24f1c40bf8257c015f6fe507ab640404bee0b43bf8257c0c666ecf07cb64040092d9045bf8257c001c11c3d7eb640409eec6646bf8257c0a74709b07eb640409eec6646bf8257c05f7b664980b6404068bfffa0bf8257c0cabb8f4880b640409283c8d8bf8257c0cabb8f4880b64040f188658ec08257c035fcb84780b64040e492f47ac18257c00c7d0b4680b64040d8405f1fc28257c077bd344580b64040eac2595bc28257c077bd344580b6404073bd6da6c28257c0e2fd5d4480b64040907758f2c28257c0e2fd5d4480b640404ffbf72ac38257c0e2fd5d4480b64040431f2c63c38257c04d3e874380b640409cdabeecc38257c0b87eb04280b64040d74e9484c48257c04d3e874380b640400def2884c48257c03d0d18247db64040cb44b698c48257c03d0d18247db640400c795ff0c48257c03d0d18247db6404036f80cf2c48257c04f1ce5057db64040005878f2c48257c0afe29ef87bb64040005878f2c48257c073f8ffcc7bb64040cbb7e3f2c48257c015866d3079b64040f53691f4c48257c00f1ce1fe6db64040",-94.04308511,33.42559009)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,13.5)
    s.box(U0-0.3,U1+0.3,V0-0.3,V1+0.3,13.5,13.9,mat='trim')
    s.walls(-11,11,-16,34,13.9,16.2)  # setback fifth floor / penthouse
    s.box(-11.4,11.4,-16.4,34.4,16.2,16.5,mat='roof')
# STAGE2
    for t in (0.35,0.5,0.65): s.win(F,t,2.2,0.3,4.2,'arch')
    for fl,(h0,h1) in enumerate(((5.0,7.6),(8.2,10.6),(11.0,13.2))):
        for t in (0.18,0.32,0.44,0.56,0.68,0.82): s.win(F,t,1.3,h0,h1)
    for seg in (L,R):
        for t in (0.12,0.24,0.36,0.48,0.60,0.72):
            s.win(seg,t,1.2,1.2,3.8); s.win(seg,t,1.2,5.0,7.6); s.win(seg,t,1.2,8.4,10.8)
        for t in (0.86,0.94): s.win(seg,t,1.6,8.0,13.0)  # courtroom tall windows, north end
    for t in (0.2,0.35,0.5,0.65,0.8):
        s.win(B,t,1.3,1.2,3.8); s.win(B,t,1.3,5.0,7.6)
    for t in (0.3,0.5,0.7): s.win(B,t,1.8,8.0,13.0)
# STAGE3
    s.band(U0,U1,V0,V1,0,4.4,mat='accent',off=0.12)  # rusticated granite plinth
    s.band(U0,U1,V0,V1,13.1,13.6,mat='trim',off=0.15)
    for u in (-7.5,-2.5,2.5,7.5): s.column(u,V1+0.7,4.4,12.8,0.55,mat='trim')
    for u in (-13.5,13.5): s.box(u-0.7,u+0.7,V1,V1+0.5,4.4,12.8,mat='trim')
    s.box(-8,8,V1+0.4,V1+0.75,12.8,13.5,mat='trim')
    s.box(-9,9,33.8,34.15,14.4,15.9,mat='accent')  # penthouse inscription panel, lettering not modelled
    s.box(-10,10,V0-2.2,V0,4.0,4.3,mat='roof')  # north loading canopy
    s.steps(F,0.5,w=9,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 16.2m from nomination form, storey count and photo proportion; Overture height 15.07m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
