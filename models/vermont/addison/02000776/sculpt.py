#!/usr/bin/env python3
"""Glen Dale (02000776), Cornwall, Addison County, VT.
Evidence: c.1870 Italianate house 2-story 2x4-bay gable-front frame, ell off south side, central chimney, raised limestone basement, narrow clapboards, slate roofs, 2/2 sash (Sec.7).
Evidence: Front left door with small porch paired square columns; right 1-story three-sided bay window; circular gable window and triangular louvered vent.
Evidence: 1.5-story ell with four-bay front porch, wall dormer; English barn c.1780 is separate footprint, not modelled.
Match: matched (score 38.1, 1.9m, L footprint = house + ell). Chosen 17d03bb0-6ecf-4904-a8b5-151e8504e0bc score 38.1 dist 1.9m.
Footprint problem: complex farm: house+ell modelled; English barn separate footprint not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -83.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="02000776"; NAME='Glen Dale'; GERS="17d03bb0-6ecf-4904-a8b5-151e8504e0bc"
ANG=-83.6; EAVE=6.6; TOTAL=9.8
WALL=[0.97, 0.97, 0.95]; ROOF=[0.40, 0.42, 0.45]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.208936, 44.00300561666666)
FOOTPRINTS=[
 {'gersId': '17d03bb0-6ecf-4904-a8b5-151e8504e0bc', 'version': 1, 'outline': [[-73.2088323, 44.0030185], [-73.2088467, 44.0031108], [-73.2090518, 44.0030943], [-73.209021, 44.0028962], [-73.2089239, 44.002904], [-73.2089403, 44.0030099], [-73.2088323, 44.0030185]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004db626825d4d52c0396403e96200464029988cbe5d4d52c0d82148ef65004640e00acd1a614d52c0eaa6de646500464058cb9d99604d52c02f2416e75e004640947659025f4d52c0888384285f00464040d422475f4d52c03908dfa0620046404db626825d4d52c0396403e962004640",-73.208936,44.00300561666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-10.8,-0.5,-8.1,8.4,0,6.6)
    s.roof_gable(-10.8,-0.5,-8.1,8.4,6.6,9.8,axis='v')
    s.walls(-0.5,11.3,-8.1,-0.3,0,4.8)
    s.roof_gable(-0.5,11.3,-8.1,-0.3,4.8,7.4,axis='u')
    # identity/openings
    W(((-10.8,-8.1),(-0.5,-8.1)),[0.25, 0.75],1.22,1.1,3.1,'rect')
    W(((-0.5,8.4),(-10.8,8.4)),[0.25, 0.75],1.22,1.1,3.1,'rect')
    W(((-10.8,8.4),(-10.8,-8.1)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-0.5,-8.1),(-0.5,8.4)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-10.8,-8.1),(-0.5,-8.1)),[0.25, 0.75],1.22,4.2,6.1,'rect')
    W(((-0.5,8.4),(-10.8,8.4)),[0.25, 0.75],1.22,4.2,6.1,'rect')
    W(((-10.8,8.4),(-10.8,-8.1)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.1,'rect')
    W(((-0.5,-8.1),(-0.5,8.4)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.1,'rect')
    W(((-0.5,-8.1),(11.3,-8.1)),[0.125, 0.375, 0.625, 0.875],1.22,1.0,2.9,'rect')
    W(((11.3,-0.3),(-0.5,-0.3)),[0.125, 0.375, 0.625, 0.875],1.22,1.0,2.9,'rect')
    W(((-0.5,-0.3),(-0.5,-8.1)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((11.3,-8.1),(11.3,-0.3)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((-0.5,-8.1),(11.3,-8.1)),[0.125, 0.375, 0.625, 0.875],1.22,3.7,5.2,'rect')
    W(((11.3,-0.3),(-0.5,-0.3)),[0.125, 0.375, 0.625, 0.875],1.22,3.7,5.2,'rect')
    W(((-0.5,-0.3),(-0.5,-8.1)),[0.25, 0.75],1.22,3.7,5.2,'rect')
    W(((11.3,-8.1),(11.3,-0.3)),[0.25, 0.75],1.22,3.7,5.2,'rect')
    s.win(((-10.8,8.4),(-10.8,-8.1)),0.3,1.35,0.2,2.9,'door')
    s.box(-12.0,-10.8,-6.5,-3.5,0,3.0,mat='wall'); s.box(-12.2,-10.7,-6.7,-3.3,3.0,3.3,mat='roof')
    for v in (-1.5,1.8): s.box(-11.7,-10.8,v-1.3,v+1.3,0,3.2,mat='wall')
    s.win(((-10.8,-8.1),(-10.8,8.4)),0.5,1.25,7.5,8.75,'disc'); s.win(((-10.8,-8.1),(-10.8,8.4)),0.5,0.7,8.85,9.45,'disc')
    s.box(-0.6,11.4,-9.35,-8.0,2.85,3.25,mat='roof'); s.box(-0.6,11.4,-9.4,-9.15,2.55,2.9,mat='trim')
    for u in (0.5,4.0,7.5,10.5): s.column(u,-9.05,0,2.85,r=0.17)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(-5.6,0.2,8.6,10.6,w=0.65,mat='wall'); s.dormer(6.5,-7.6,'S',5.3,w=1.2,h=1.3,depth=1.4)
    s.band(-10.8,-0.5,-8.1,8.4,6.2,6.6,mat='trim',off=0.1); s.band(-10.8,-0.5,-8.1,8.4,0,0.9,mat='trim',off=0.07)
    for v in (-1.5,1.8):
        s.win(((-11.7,v-1.3),(-11.7,v+1.3)),0.5,1.5,0.8,2.9,'rect')
        s.win(((-11.7,v+1.3),(-10.8,v+1.3)),0.5,0.8,0.8,2.9,'rect')
    s.rail(((0.5,-9.05),(10.5,-9.05)),0.2,1.05,n=18); s.brackets(((-0.5,-9.2),(11.3,-9.2)),2.55,n=12)
    s.band(-0.5,11.3,-8.1,-0.3,0,0.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.8m from 2 stories; Overture height 9.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
