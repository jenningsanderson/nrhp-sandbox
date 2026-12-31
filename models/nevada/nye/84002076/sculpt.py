#!/usr/bin/env python3
"""Berg, William H., House (Mariposa and Davis Sts., Round Mountain).
Evidence: 1914-15 one-story rectangular hipped-roof rusticated concrete-block Bungaloid house faces north, broad asphalt hip overhanging eaves simple cornice paired brackets plain frieze, small central gable dormer above facade, shallow hipped full-width facade porch four concrete elephantine posts on block piers plain cornice/frieze, solid-and-void textured block porch wall, two concrete steps; nomination also root cellar west + ice house east (Section 7 + photos viewed; main house modelled, outbuildings flagged not modelled).
MATCH: Top 1.9m score38.1, 161m2 main house+porch; nearby 50/42m2 candidates likely outbuildings, not merged.
Frame u at 119.15 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -8.59..8.59 m, V -4.74..4.74 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="84002076"; NAME='Berg, William H., House'; GERS="09be45ed-ccf5-41dd-b861-761c921cf69b"
ANG=119.15; EAVE=3.9; TOTAL=6.3
U0,U1,V0,V1=-8.59,8.59,-4.74,4.74
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.62, 0.56, 0.48, 1]; TEXTURE="ashlar"
ANCHOR=(-117.06894, 38.710322000000005)
FOOTPRINTS=[
 {'gersId': '09be45ed-ccf5-41dd-b861-761c921cf69b', 'version': 1, 'outline': [[-117.06894, 38.71041], [-117.069035, 38.710369], [-117.06894, 38.710234], [-117.068845, 38.710275], [-117.06894, 38.71041]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b858518369445dc02d6002b7ee5a4340e1d1c6116b445dc0ce8b135fed5a4340b858518369445dc0ee409df2e85a43408fdfdbf467445dc04d158c4aea5a4340b858518369445dc02d6002b7ee5a4340",-117.06894,38.710322000000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0+2.0,V1,0,EAVE); s.roof_hip(U0,U1,V0+2.0,V1,EAVE,TOTAL,3.0,over=0.55)
    #2
    W(((U0,V0+2.0),(U1,V0+2.0)),[0.25,0.75],1.15,1.1,3.2); W(((U0,V0+2.0),(U1,V0+2.0)),[0.5],1.25,0.4,2.9,'door')
    W(B,[0.25,0.5,0.75],1.05,1.1,3.2); W(L,[0.5],1.05,1.1,3.2); W(R,[0.5],1.05,1.1,3.2)
    s.dormer(0,V0+3.0,'S',EAVE+0.55,1.35,1.3,depth=1.6)
    s.box(U0,U1,V0,V0+2.0,0.15,0.45,mat='trim'); s.box(U0,U1,V0,V0+0.35,0.45,1.15,mat='wall')
    for u in (U0+0.7,-2.4,2.4,U1-0.7): s.column(u,V0+0.45,0.45,3.35,0.24)
    s.roof_hip(U0-0.3,U1+0.3,V0-0.25,V0+2.3,3.35,4.35,2.6,over=0.2); s.steps(F,0.5,w=2.2,top=0.45,n=2)
    #3
    s.band(U0,U1,V0+2.0,V1,EAVE-0.35,EAVE-0.02); s.brackets(((U0,V0+2.0),(U1,V0+2.0)),EAVE-0.35,n=12); s.chimney(U1-2.2,V1-1.8,EAVE+1.0,TOTAL+0.4,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
