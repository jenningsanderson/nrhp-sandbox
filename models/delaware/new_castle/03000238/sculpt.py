#!/usr/bin/env python3
"""Delaware Trust Building (900-912 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 pp.1-2 + Photos viewed (Market facade arches, 9th St banking-hall windows, north tower/arm). Classical Revival, NE corner E.9th/N.Market: 'main block rises 13 stories in a U-shape with a 22-story modern office tower in its center'; 'fifteen registers along N. Market Street, fifteen registers on E. 9th Street and fourteen registers on N. King Street'; north 'two 13-story three register sections flanking the 22-story multi-light tower'. 'limestone-clad two-story plus mezzanine base surmounted by a shaft of buff colored brick', granite watertable, dentilled cornice above 2nd, belt courses 3rd/above 11th, crowning cornice, top arched tripartite windows, three monumental arched Market entrances.
MATCH: top candidate kept (score 41.2, dist 13.3 m, 2682.7 m2) despite Overture name 'Louis A. Redding City/County Building' (name conflict flagged): SW corner/address/register lengths converge. FOOTPRINT PROBLEM: outline is T-shaped (full southern half + central north block), missing NW/NE 13-storey U arms shown in Photos/nomination; model restores U arms within footprint bbox, tower in centre, anchor unverified. Frame u ESE (grid east), v NNE (grid north).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000238"; NAME="Delaware Trust Building"; GERS="bc5e2019-6663-4816-9e2e-44107665a786"
ANG=-28.4; EAVE=50.0; TOTAL=76.0
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.5467627, 39.7428601375)
FOOTPRINTS=[
 {'gersId': 'bc5e2019-6663-4816-9e2e-44107665a786', 'version': 1, 'outline': [[-75.5470907, 39.7429951], [-75.5472626, 39.7427602], [-75.5466458, 39.7425044], [-75.5464795, 39.7427457], [-75.5465815, 39.7427911], [-75.5464282, 39.7430177], [-75.5467343, 39.7431479], [-75.546879, 39.742919], [-75.5470907, 39.7429951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000871cb68803e352c04ccba3761adf4340bb54b65906e352c09de227c412df4340ba5faa3efce252c06c9159620adf4340ce1b2785f9e252c0505f854a12df434050c6f830fbe252c043215dc713df43402d27fcadf8e252c0b1ec38341bdf43407e86dcb1fde252c0a84b6b781fdf4340a1f7c61000e352c0dc4944f817df4340871cb68803e352c04ccba3761adf4340",-75.5467627,39.7428601375)
T,_th=uv_transform(ANG)

def massing(s):
    # U-plan 13-storey main block within footprint bbox (arms restored, see docstring)
    s.walls(-32.3,-19.5,-30,29.3,0,9.5,mat="trim"); s.walls(15.5,27.5,-30,29.3,0,9.5,mat="trim")
    s.walls(-19.5,15.5,-30,-13,0,9.5,mat="trim")  # limestone base, south block
    s.walls(-32.3,-19.5,-30,29.3,9.5,50); s.walls(15.5,27.5,-30,29.3,9.5,50)
    s.walls(-19.5,15.5,-30,-13,9.5,50)  # buff-brick shaft
    for r in [(-32.3,-19.5,-30,29.3),(15.5,27.5,-30,29.3),(-19.5,15.5,-30,-13)]:
        s.box(r[0],r[1],r[2],r[3],50,50.5,mat="roof")  # flat roof caps
    # 22-storey glass centre tower, narrower than courtyard (Photos #7-8):
    # 19x22 m plan leaves light courts to both U arms and the north alley,
    # with a stepped crown (setback tier + penthouse) to the 76 m total.
    s.walls(-9,10,-2,20,0,70,mat="accent")
    s.box(-9,10,-2,20,70,70.4,mat="roof")
    s.walls(-7.5,8.5,-0.5,18.5,70.4,73.6,mat="accent")
    s.box(-7.5,8.5,-0.5,18.5,73.6,74.0,mat="roof")
    s.walls(-5,6,2,15,74.0,76,mat="accent")
    s.box(-5,6,2,15,76,76.3,mat="roof")

def openings(s):
    # shaft windows: 15 registers Market(west u=-32.3)/9th(south v=-30), 14 King(east)
    for f in range(9):  # floors 3-11
        h0=11.2+f*3.9
        for k in range(15):
            t=(k+0.5)/15
            s.win(((-32.3,-30),(-32.3,29.3)),t,1.15,h0,h0+2.1)
            s.win(((-32.3,-30),(27.5,-30)),t,1.15,h0,h0+2.1)
        for k in range(14):
            s.win(((27.5,-30),(27.5,29.3)),(k+0.5)/14,1.15,h0,h0+2.1)
    for k in range(15):  # top arched tripartite storey, west+south
        t=(k+0.5)/15
        s.win(((-32.3,-30),(-32.3,29.3)),t,1.5,46.3,49.4,"arch")
        s.win(((-32.3,-30),(27.5,-30)),t,1.5,46.3,49.4,"arch")
    for k in range(14):
        s.win(((27.5,-30),(27.5,29.3)),(k+0.5)/14,1.5,46.3,49.4,"arch")
    for f in range(9):  # north arm ends: regular 3 registers x shaft floors
        h0=11.2+f*3.9
        for k in range(3):
            s.win(((-32.3,29.3),(-19.5,29.3)),(k+0.5)/3,1.15,h0,h0+2.1)
            s.win(((15.5,29.3),(27.5,29.3)),(k+0.5)/3,1.15,h0,h0+2.1)
    for k in range(3):  # north arm ends, base + arched top storey
        t=(k+0.5)/3
        s.win(((-32.3,29.3),(-19.5,29.3)),t,1.5,46.3,49.4,"arch")
        s.win(((15.5,29.3),(27.5,29.3)),t,1.5,46.3,49.4,"arch")
        s.win(((-32.3,29.3),(-19.5,29.3)),t,1.4,1.2,7.6)
        s.win(((15.5,29.3),(27.5,29.3)),t,1.4,1.2,7.6)
    for f in range(9):  # courtyard faces: regular 8-register dark panes
        h0=11.2+f*3.9
        for k in range(8):
            v=-13+(k+0.5)*42.3/8
            s.seg((-19.5,v-0.57),(-19.5,v+0.57),h0,h0+2.1,mat="accent",off=0.04)
            s.seg((15.5,v+0.57),(15.5,v-0.57),h0,h0+2.1,mat="accent",off=0.04)
    # base: tall banking-hall windows south, storefronts east, 3 arched Market entrances
    for k in range(12):
        s.win(((-32.3,-30),(27.5,-30)),(k+0.5)/12,1.7,1.2,7.6)
    for k in range(10):
        s.win(((27.5,-30),(27.5,29.3)),(k+0.5)/10,1.8,0.8,5.2)
    for t in (0.14,0.5,0.86):
        s.win(((-32.3,-30),(-32.3,29.3)),t,3.4,0.2,8.2,"arch")
    for f in range(17):  # tower curtain wall: floor bands + vertical mullions
        s.band(-9,10,-2,20,8+f*3.7,8.22+f*3.7,mat="trim",off=0.05)
    for k in range(11):  # mullions, north/south tower faces (multi-light, #7)
        u=-9+k*1.9
        s.box(u-0.06,u+0.06,19.94,20.06,4,70,mat="trim")
        s.box(u-0.06,u+0.06,-2.06,-1.94,4,70,mat="trim")
    for k in range(13):  # mullions, east/west tower faces
        v=-2+k*22/12
        s.box(9.94,10.06,v-0.06,v+0.06,4,70,mat="trim")
        s.box(-9.06,-8.94,v-0.06,v+0.06,4,70,mat="trim")
    for f in range(2):  # setback-tier floor bands
        s.band(-7.5,8.5,-0.5,18.5,71.2+f*1.6,71.4+f*1.6,mat="trim",off=0.05)

def refine(s):
    for r in [(-32.3,-19.5,-30,29.3),(15.5,27.5,-30,29.3),(-19.5,15.5,-30,-13)]:
        s.band(r[0],r[1],r[2],r[3],9.2,9.9,mat="trim",off=0.18)   # dentilled cornice above base
        s.band(r[0],r[1],r[2],r[3],44.8,45.4,mat="trim",off=0.14) # belt above 11th
        s.band(r[0],r[1],r[2],r[3],49.4,50.15,mat="trim",off=0.22) # crowning cornice
        s.band(r[0],r[1],r[2],r[3],0,0.8,mat="roof",off=0.1)      # granite watertable

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"13-storey main block cornice 50 m (2-storey+mezzanine limestone base ~9.5 m + shaft), 22-storey centre tower 76 m, from Sec.7 storey counts + Photos; Overture height 54 m/floors 11 not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
