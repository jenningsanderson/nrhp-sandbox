#!/usr/bin/env python3
"""New Hampshire Savings Bank Building (88000658), 97 N. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1926-27 five-story Italian Renaissance Revival granite bank, SW corner N Main/Capitol, faces east. Lower two stories banking: central two-story arched east entrance flanked 12-light windows, small 6/6 above; north three two-story arched windows + office entrance near NW; stone cornice/foliate band between floors 2-3, quoins, modillion cornice/frieze inscription, upper three floors six 6/6 east windows each, regular 6/6 north/west, south brick/stucco U-infill 4x 8/8 upper, gravel flat roof, two south chimneys. Photo1 viewed looking SW at east+north.
MATCH: Confident: score90.0 dist0.0 area457.3m2 point-in-footprint, 15.6x29.7m rectangle matching 5000sqft parcel/corner siting; next candidate 905m2 south rejected as neighbouring block.
Frame: u 15.7m along east facade S->N at 104.2deg, v 29.7m westward depth, east front v=-14.84. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000658"; NAME="New Hampshire Savings Bank Building"; GERS="00ebc59a-0ebe-4724-82e6-f61185c1141d"
ANG=104.2; EAVE=18.5; TOTAL=19.2
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-71.53680385,43.20667685)
FOOTPRINTS=[
 {'gersId': '00ebc59a-0ebe-4724-82e6-f61185c1141d', 'version': 1, 'outline': [[-71.5370047, 43.2067126], [-71.5369578, 43.2065763], [-71.536603, 43.2066411], [-71.5366499, 43.2067774], [-71.5370047, 43.2067126]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001713f6485ee251c0e855f88e759a454041953f845de251c079509a17719a4540dffb1bb457e251c036412f37739a4540b579d27858e251c0a5468dae779a45401713f6485ee251c0e855f88e759a4540",-71.53680385,43.20667685)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.83,7.83,-14.84,14.84,0,EAVE)
    s.box(-7.83,7.83,-14.84,14.84,EAVE,TOTAL,mat='roof')  # flat gravel roof/parapet
    F=((-7.83,-14.84),(7.83,-14.84)); N=((7.83,-14.84),(7.83,14.84)); Bk=((7.83,14.84),(-7.83,14.84)); S=((-7.83,14.84),(-7.83,-14.84))
    s.win(F,0.5,2.6,0.2,7.6,'arch')  # two-story arched main entrance
    for t in (0.22,0.78):
        s.win(F,t,1.5,1.2,5.2); s.win(F,t,1.1,6.2,7.8)
    for fl in range(3):
        z=9.3+fl*3.1
        for i in range(6): s.win(F,(i+0.5)/6,1.15,z,z+1.9)
        for i in range(9): s.win(N,(i+0.5)/9,1.15,z,z+1.9)
        for i in range(6): s.win(Bk,(i+0.5)/6,1.05,z,z+1.8)
        for i in range(4): s.win(S,0.18+i*0.2,1.15,z,z+1.9)
    for t in (0.14,0.30,0.46): s.win(N,t,1.9,1.0,7.6,'arch')  # north two-story arches
    for t in (0.62,0.74): s.win(N,t,1.2,1.2,4.6); s.win(N,t,1.1,5.6,7.6)
    s.win(N,0.90,1.8,0.2,3.6,'door')  # NW office entrance
    s.win(Bk,0.5,2.6,1.4,4.2)  # west tripartite
    for t in (0.18,0.82): s.win(Bk,t,1.1,1.4,4.0); s.win(Bk,t,1.1,5.4,7.6)
    for fl in range(3): s.win(S,0.88,1.0,9.3+fl*3.1,11.2+fl*3.1)
    s.band(-7.83,7.83,-14.84,14.84,8.35,8.95,mat='trim',off=0.14)  # cornice dividing lower/upper
    s.band(-7.83,7.83,-14.84,14.84,17.55,18.5,mat='trim',off=0.18)  # modillion cornice/frieze
    s.band(-7.83,7.83,-14.84,14.84,0,0.9,mat='accent',off=0.08)
    for u in (-7.83,7.83):
        for v in (-14.84,14.84): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,EAVE,mat='trim')  # quoins
    s.chimney(-5.5,12.5,18.5,20.2,0.9); s.chimney(4.5,12.8,18.5,19.9,0.7)
    s.steps(((-7.83,-14.84),(7.83,-14.84)),0.5,w=3.0,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 18.5m/total 19.2m: five stories, tall two-story banking base, from photo proportion vs 15.7m east front; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
