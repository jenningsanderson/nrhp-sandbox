#!/usr/bin/env python3
"""Hill--Lassonde House (85003033), 269 Hanover St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1850 2.5-story vernacular Italianate wood-frame on cut granite; 3-bay facade, broad central double doorway under portico (2 square chamfered/fluted columns + antae, low concave Mansard portico roof, bracketed entablature), tall 2/2 windows with louvered blinds and cap mouldings; end elevations 2 windows/floor + rectangular attic window; deep bracketed eaves; asphalt gable roof, 2 chimneys near ridge behind central bay; rear shed extension intersected by 40ft gable wing, west 1-story porch with balustrade, 2-story bay c.1900. Photo 1 (north+west) viewed.
MATCH: Chosen 67f8e696 260.6m2 dist10.8m score29.2, rectangular 15.3x17.2m merging main block+rear wing, nearest defensible <=25m. REJECTED 63607718 660.3m2 dist12.5m named McHugh Funeral Home (wrong identity/size); rejected 1bf0eb3d 433m2 29.1m. Assumptive, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003033"; NAME="Hill--Lassonde House"; GERS="67f8e696-cadd-4859-bd26-bca1d5a8adea"
ANG=0; EAVE=7.4; TOTAL=9.8
WALL=[0.78, 0.76, 0.68, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.60, 0.60, 0.57, 1]; TEXTURE="clapboard"  # accent=cut granite; windows dark roof mat
ANCHOR=(-71.455615875,42.990674799999994)
FOOTPRINTS=[
 {'gersId': '67f8e696-cadd-4859-bd26-bca1d5a8adea', 'version': 2, 'outline': [[-71.4555213, 42.9905973], [-71.4555222, 42.9907529], [-71.4557105, 42.9907523], [-71.4557095, 42.9905967], [-71.4555213, 42.9905973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006988cf4227dd51c0c1806fe4cb7e454087e6954627dd51c065f5b3fdd07e4540677c5f5c2add51c0e877abf8d07e45407fbe2d582add51c0440367dfcb7e45406988cf4227dd51c0c1806fe4cb7e4540",-71.455615875,42.990674799999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-5.8,5.8,-0.6,7.8,0,7.4)  # main block narrowed to true 3-bay width inside merged footprint (stage 5)
    s.roof_gable(-5.8,5.8,-0.6,7.8,7.4,9.8,axis='u',over=0.55)
    s.walls(-7.5,-5.8,0.8,4.8,0,6.9)  # c.1900 two-story bay, west end
    s.roof_hip(-7.5,-5.8,0.8,4.8,6.9,7.7,0.7,over=0.2)
    s.walls(-4.2,3.2,-8.6,-0.6,0,5.6)  # rear gable wing inside footprint
    s.roof_gable(-4.2,3.2,-8.6,-0.6,5.6,7.4,axis='v',over=0.35)
    s.walls(3.2,5.8,-5.5,-0.6,0,3.4)  # rear shed extension
    s.roof_shed_v(3.2,5.8,-5.5,-0.6,3.9,3.2,over=0.2)

    F=((-5.8,7.8),(5.8,7.8))
    for u in (-3.7,3.7):
        s.win(F,(u+5.8)/11.6,1.25,0.7,3.6,mat='roof'); s.win(F,(u+5.8)/11.6,1.15,4.5,6.9,mat='roof')
        s.box(u-0.85,u-0.62,7.82,7.95,0.7,3.6,mat='trim'); s.box(u+0.62,u+0.85,7.82,7.95,0.7,3.6,mat='trim')  # louvered blinds
    s.win(F,0.5,1.15,4.5,6.9,mat='roof'); s.win(F,0.5,2.0,0.55,3.7,'door')
    for seg in (((-5.8,7.8),(-5.8,-0.6)),((5.8,-0.6),(5.8,7.8))):
        for t in (0.3,0.72):
            s.win(seg,t,1.05,0.9,3.4,mat='roof'); s.win(seg,t,1.05,4.5,6.8,mat='roof')
        s.win(seg,0.5,0.85,7.7,9.0,mat='roof')
    for z in (0.9,4.3): s.win(((-7.5,4.8),(-7.5,0.8)),.5,1.6,z,z+2.3,mat='roof')  # two-story bay windows
    for t in (0.25,0.55,0.85):
        s.win(((-4.2,-0.6),(-4.2,-8.6)),t,0.95,1.0,3.2,mat='roof'); s.win(((-4.2,-0.6),(-4.2,-8.6)),t,0.95,3.9,5.3,mat='roof')

    s.box(-2.1,2.1,7.8,8.6,3.85,4.15,mat='trim')  # portico entablature
    s.box(-2.25,2.25,7.7,8.7,4.15,4.38,mat='roof'); s.box(-1.95,1.95,7.85,8.55,4.38,4.62,mat='roof'); s.box(-1.55,1.55,8.0,8.4,4.62,4.82,mat='roof')  # low concave Mansard portico, stepped tiers
    for u in (-1.7,1.7): s.column(u,8.42,0.55,3.85,0.17)
    for u in (-2.0,2.0): s.box(u-0.18,u+0.18,7.85,8.25,0.55,3.85,mat='trim')  # antae
    s.band(-5.8,5.8,-0.6,7.8,6.95,7.4,mat='trim',off=0.12)
    s.brackets(((-5.8,8.25),(5.8,8.25)),7.35,n=11)
    s.band(-5.8,5.8,-0.6,7.8,0,0.55,mat='accent',off=0.07)  # cut-granite foundation
    s.chimney(-2.2,3.3,8.6,10.6,0.85,mat='accent'); s.chimney(2.2,3.3,8.6,10.6,0.85,mat='accent')
    s.box(-5.3,-4.2,-5.2,-1.4,3.15,3.4,mat='trim')  # rear-wing west porch roof
    for v in (-4.9,-1.7): s.column(-5.15,v,0.3,3.15,0.11)
    s.rail(((-5.3,-5.2),(-5.3,-1.4)),3.4,4.25,n=9)
    s.steps(F,0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.8m (chimneys 10.6m) from 2.5-story form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
