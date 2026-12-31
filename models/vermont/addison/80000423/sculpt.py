#!/usr/bin/env python3
"""Larrabee's Point Complex (80000423), Shoreham, Addison County, VT.
Evidence: Larrabee's Point stone store/warehouse 1823: three-story random-course gray limestone, 3x2 bays, slate gable roof, plain wooden cornice projecting at gable peak (Sec.7).
Evidence: Recessed brick semi-circular arch with raised 1823 date panel, original 12/12 third-story and 12/8 lower sash, attic pulley/wheel at west gable.
Evidence: Brick Greek Revival house c.1835 2.5-story 4x4-bay in complex is separate footprint, not modelled; chosen footprint is stone store.
Match: matched (score 58.1, 11.9m, polygon overlap). Chosen 7761fb31-be18-4ec4-8a11-51b5bceb2613 score 58.1 dist 11.9m.
Footprint problem: complex: stone store only; brick house/wharf/ferry dock not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 13.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="80000423"; NAME="Larrabee's Point Complex"; GERS="7761fb31-be18-4ec4-8a11-51b5bceb2613"
ANG=13.2; EAVE=8.6; TOTAL=11.6
WALL=[0.62, 0.55, 0.47]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-73.37645090000001, 43.855683150000004)
FOOTPRINTS=[
 {'gersId': '7761fb31-be18-4ec4-8a11-51b5bceb2613', 'version': 1, 'outline': [[-73.3765344, 43.8556249], [-73.3763404, 43.8556569], [-73.3763674, 43.8557419], [-73.3765614, 43.8557089], [-73.3765344, 43.8556249]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006a74bd23195852c05792e11d85ed4540788a0bf6155852c0620c512a86ed4540f5914a67165852c0902859f388ed4540e77bfc94195852c0b53286de87ed45406a74bd23195852c05792e11d85ed4540",-73.37645090000001,43.855683150000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.0,8.0,-4.8,4.8,0,8.6)
    s.roof_gable(-8.0,8.0,-4.8,4.8,8.6,11.6,axis='u')
    # stage-2 identity/openings
    W(((-8.0,-4.8),(8.0,-4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.1,'rect')
    W(((8.0,4.8),(-8.0,4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.1,'rect')
    W(((-8.0,4.8),(-8.0,-4.8)),[0.25, 0.75],1.05,1.1,3.1,'rect')
    W(((8.0,-4.8),(8.0,4.8)),[0.25, 0.75],1.05,1.1,3.1,'rect')
    W(((-8.0,-4.8),(8.0,-4.8)),[0.167, 0.5, 0.833],1.05,4.0,6.0,'rect')
    W(((8.0,4.8),(-8.0,4.8)),[0.167, 0.5, 0.833],1.05,4.0,6.0,'rect')
    W(((-8.0,4.8),(-8.0,-4.8)),[0.25, 0.75],1.05,4.0,6.0,'rect')
    W(((8.0,-4.8),(8.0,4.8)),[0.25, 0.75],1.05,4.0,6.0,'rect')
    W(((-8.0,-4.8),(8.0,-4.8)),[0.167, 0.5, 0.833],1.05,6.9,8.3,'rect')
    W(((8.0,4.8),(-8.0,4.8)),[0.167, 0.5, 0.833],1.05,6.9,8.3,'rect')
    W(((-8.0,4.8),(-8.0,-4.8)),[0.25, 0.75],1.05,6.9,8.3,'rect')
    W(((8.0,-4.8),(8.0,4.8)),[0.25, 0.75],1.05,6.9,8.3,'rect')
    s.win(((-8.0,-4.8),(8.0,-4.8)),0.5,1.35,0.2,2.9,'door')
    s.win(((-8.0,-4.8),(8.0,-4.8)),0.5,1.6,7.0,8.6,'arch')
    s.chimney(-6.5,0,10.6,12.4,w=0.9,mat='accent')
    # stage-3 materials/refinement
    s.band(-8.0,8.0,-4.8,4.8,8.15,8.6,mat='trim',off=0.11); s.band(-8.0,8.0,-4.8,4.8,0,0.6,mat='accent',off=0.08)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: recessed brick semicircular arch, 1823 date panel, pulley/wheel
    seg=((-8.0,-4.8),(8.0,-4.8))
    POLY(seg,0.5,3.1,[(-.5,0.1),(.5,0.1),(.5,4.6),(-.5,4.6)],'accent')
    s.win(seg,0.5,2.5,0.25,4.35,'arch',mat='trim')
    s.win(seg,0.5,1.9,0.25,3.7,'arch')
    s.box(-0.85,0.85,-5.02,-4.86,4.85,5.55,mat='trim')   # raised 1823 date panel (plain)
    s.box(-0.6,0.6,-5.06,-4.98,5.02,5.38,mat='accent')
    s.box(-8.9,-7.9,-0.14,0.14,9.7,10.0,mat='trim')      # attic pulley beam at west gable
    s.cyl(-8.75,0,0.42,8.85,9.7,mat='accent',seg=12)     # pulley wheel
    for t in (0.167,0.833):
        for z0,z1 in ((1.1,3.1),(4.0,6.0),(6.9,8.3)):
            POLY(seg,t,0.09,[(-.5,z0),(.5,z0),(.5,z1),(-.5,z1)],'trim')
            POLY(seg,t,1.05,[(-.5,(z0+z1)/2),(.5,(z0+z1)/2),(.5,(z0+z1)/2+0.13),(-.5,(z0+z1)/2+0.13)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/ridge 11.6m from 3 stories; Overture height 10.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
