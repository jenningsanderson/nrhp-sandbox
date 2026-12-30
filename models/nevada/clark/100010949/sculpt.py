#!/usr/bin/env python3
"""LULAC Multi-Purpose Senior Center (330 N. 13th Street, Las Vegas).
Evidence: LULAC Multi-Purpose Senior Center (1985-86), 330 N 13th St. NPS Text/Photos PDFs not yet digitized (placeholder PDFs); substitute source: Nevada SHPO release + nomination summary in Board packet (URLs in README); Mapillary panorama search found no coverage within 300 m. Single-story Spanish Colonial Revival, original 1985-86 massing at core despite 2015 addition. Modelled as long stucco block with red-tile hipped roof, arched openings and projecting entry pavilion; bay rhythm inferred from footprint (40x21 m) and labelled inference. NOT NPS-photo-reviewed.
MATCH: ACCEPT top: score 90.0, point-in-footprint, 704.2 m2, margin 90.0 (all other candidates 0).
Frame u at -88 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100010949"; NAME='LULAC Multi-Purpose Senior Center'; GERS="80e77dc0-015c-4ac1-93e1-0e244793a61a"
ANG=-88; EAVE=4.2; TOTAL=6.0
WALL=[0.88, 0.8, 0.66, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-115.129556, 36.168658375)
FOOTPRINTS=[
 {'gersId': '80e77dc0-015c-4ac1-93e1-0e244793a61a', 'version': 2, 'outline': [[-115.129421, 36.168451], [-115.129433, 36.168727], [-115.129508, 36.168725], [-115.129511, 36.168812], [-115.129672, 36.168808], [-115.129666, 36.168649], [-115.129623, 36.16865], [-115.129614, 36.168445], [-115.129421, 36.168451]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000999a046f48c85cc03ffd67cd8f1542407c8159a148c85cc0e179a9d8981542408124ecdb49c85cc04182e2c798154240395e81e849c85cc01096b1a19b1542403ecdc98b4cc85cc0cea623809b154240cd599f724cc85cc066c0594a96154240cd7344be4bc85cc0363cbd5296154240a4c684984bc85cc05d16139b8f154240999a046f48c85cc03ffd67cd8f154240",-115.129556,36.168658375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-16.8,23.2,-9.8,11.2,0,0.4,mat='trim')
    s.walls(-16.6,23.0,-9.6,5.2,0.4,4.2)
    s.walls(-16.6,-2.0,5.2,11.0,0.4,4.2)  # cross wing / addition massing
    s.roof_hip(-16.6,23.0,-9.6,5.2,4.2,6.0,5.5,over=0.45)
    s.roof_hip(-16.6,-2.0,5.2,11.0,4.2,5.7,3.2,over=0.4)
    s.walls(1.0,7.0,-11.0,-9.6,0.4,4.7,sides='NESW')  # entry pavilion, W side
    s.pyramid(4.0,-10.3,3.4,1.3,4.7,6.0)
    W((-16.6,-9.6),(23.0,-9.6),[0.08,0.2,0.34,0.66,0.8,0.92],1.3,1.0,3.3,'arch')
    W((1.0,-11.0),(7.0,-11.0),[0.24,0.5,0.76],1.15,0.4,3.35,'arch')  # triple-arch entry pavilion
    W((-16.6,5.2),(23.0,5.2),[0.12,0.3,0.5,0.7,0.88],1.3,1.0,3.3,'arch')
    W((23.0,-9.6),(23.0,5.2),[0.3,0.7],1.3,1.0,3.3,'arch')
    W((-16.6,11.0),(-16.6,-9.6),[0.25,0.55,0.85],1.3,1.0,3.3,'arch')
    s.band(-16.6,23.0,-9.6,5.2,3.85,4.2,mat='trim',off=0.07)
    s.band(-16.6,23.0,-9.6,5.2,0.4,0.85,mat='accent',off=0.05)
    for u in (1.4,6.6): s.column(u,-10.85,0.4,4.7,0.16)

    # Stage-5 fix: entry pavilion + original/2015 distinction (inference retained,
    # substitute-source, NOT NPS-photo-reviewed). Regular pilasters between the
    # existing front arches; a recessed joint + contrasting band marks the
    # cross-wing/addition junction without inventing a documented height change.
    for u in (-13.2,-8.6,-3.9,11.8,16.4,20.6):
        s.box(u-0.22,u+0.22,-9.78,-9.52,0.4,3.85,mat='trim')
    s.box(-2.25,-1.75,5.0,11.15,0.4,4.25,mat='accent')  # addition joint strip
    s.band(-16.6,-2.0,5.2,11.0,3.45,3.8,mat='accent',off=0.07)
    s.band(0.85,7.15,-11.15,-9.45,4.35,4.7,mat='trim',off=0.06)
    for u in (1.35,4.0,6.65): s.column(u,-11.05,0.4,4.7,0.15)
    s.box(-11.1,17.5,-2.38,-2.02,5.86,6.0,mat='accent')  # tile ridge cap
    s.steps(((1.0,-11.0),(7.0,-11.0)),0.5,w=3.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m, tile hip ridge 6.0 m (single story, tall ceilings); Overture height 5.37 m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
