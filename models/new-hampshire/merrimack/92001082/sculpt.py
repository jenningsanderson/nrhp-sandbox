#!/usr/bin/env python3
"""Harvey, Matthew, House (92001082), W side of Harvey Rd., 0.25 mi. N of jct. with Keyser St., Sutton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Matthew Harvey House c.1800 Georgian/Federal 2.5-story wood-frame, main block 36.5x32ft, faces south, clapboard graded exposure, wood-shingle gable, large central brick chimney through ridge, granite underpinning. South 5-bay symmetric, 9/6 first 6/6 second, blinds, monumental Tuscan central doorway pilasters/entablature two-leaf door sidelights granite slab step, projecting double eaves cornice. East secondary facade door+asymmetric windows attic centre; west balanced 2+2+attic; north 3 bays/floor centre back door intersected by 17ft-square 1.5-story wing to 18x49ft shed north (separate footprint, not modelled). Photo1 south+east viewed.
MATCH: Assumptive identity_held: score18.4 nearest dist21.6m area92.8m2 11.8x7.9m vs documented 11.1x9.8m main block (ML depth shrink), W side Harvey Rd; aligned 92.0m2 footprint 36m north matches wing/shed complex, supporting pair identity; main block only modelled.
Frame: u 11.8m ENE along south facade at 23deg, v 7.94m NNW depth, south front v=-3.97. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001082"; NAME="Harvey, Matthew, House"; GERS="55e6fab8-2a09-43d3-ae1d-1c2971a42cde"
ANG=23.0; EAVE=6.4; TOTAL=9.0
WALL=[0.94, 0.93, 0.88, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.22, 0.28, 0.24, 1]; TEXTURE="clapboard"  # dark-green blinds lightened (stage-5)
ANCHOR=(-71.9556091,43.37321635)
FOOTPRINTS=[
 {'gersId': '55e6fab8-2a09-43d3-ae1d-1c2971a42cde', 'version': 4, 'outline': [[-71.9556954, 43.3732285], [-71.9556566, 43.3731626], [-71.9555228, 43.3732042], [-71.9555616, 43.3732701], [-71.9556954, 43.3732285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002fc091d2afd51c0b3b794f3c5af454038cd4c7a29fd51c0908bc5cac3af454045251a4927fd51c06cddbc27c5af45400f54d7eb27fd51c08e098c50c7af454002fc091d2afd51c0b3b794f3c5af4540",-71.9556091,43.37321635)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: documented 36.5x32ft (11.13x9.75m) main block restored; footprint depth 7.9m is ML-shrunk, identity still held
    s.walls(-5.56,5.56,-4.88,4.88,0,EAVE)
    s.roof_gable(-5.56,5.56,-4.88,4.88,EAVE,TOTAL-0.35,axis='u',over=0.35)
    s.walls(-2.59,2.59,4.88,10.06,0,4.6); s.roof_gable(-2.59,2.59,4.88,10.06,4.6,6.2,axis='v',over=0.25)  # 17ft-square 1.5-story north wing (shed beyond is separate footprint, omitted)
    F=((-5.56,-4.88),(5.56,-4.88)); Bk=((5.56,4.88),(-5.56,4.88)); Lf=((-5.56,4.88),(-5.56,-4.88)); Rt=((5.56,-4.88),(5.56,4.88))
    s.win(F,0.5,1.7,0.25,3.0,'door')
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.05,1.05,3.15); s.win(F,t,1.05,3.95,5.85)
    s.win(F,0.5,1.05,3.95,5.85)
    s.win(Rt,0.72,1.25,0.25,2.9,'door'); s.win(Rt,0.45,1.0,1.05,3.15)
    for t in (0.28,0.72): s.win(Rt,t,1.0,3.95,5.85); s.win(Lf,t,1.0,1.05,3.15); s.win(Lf,t,1.0,3.95,5.85)
    s.win(Rt,0.5,0.85,6.9,7.9); s.win(Lf,0.5,0.85,6.9,7.9)
    s.win(Bk,0.5,1.2,0.25,2.9,'door')
    for t in (0.18,0.82): s.win(Bk,t,1.0,1.05,3.15); s.win(Bk,t,1.0,3.95,5.85)
    s.win(Bk,0.5,1.0,3.95,5.85)
    s.band(-5.56,5.56,-4.88,4.88,6.0,6.4,mat='trim',off=0.13)  # double eaves cornice
    s.band(-5.56,5.56,-4.88,4.88,0,0.55,mat='roof',off=0.07)  # granite underpinning
    s.chimney(0,0,7.6,TOTAL,1.0,mat='roof')  # large central brick chimney, brown-grey not near-black (stage-5)
    s.box(-1.35,1.35,-5.09,-4.88,3.05,3.45,mat='trim')  # Tuscan entablature
    for u in (-1.2,1.2): s.box(u-0.16,u+0.16,-5.07,-4.88,0.2,3.05,mat='trim')
    for u in (-1.02,1.02): s.win(((-5.56,-4.88),(5.56,-4.88)),0.5+u/11.13,0.38,0.6,2.9)  # doorway sidelights
    s.win(((2.59,7.5),(2.59,10.06)),0.5,0.95,1.2,3.2); s.win(((-2.59,10.06),(-2.59,7.5)),0.5,0.95,1.2,3.2); s.win(((2.59,10.06),(-2.59,10.06)),0.5,1.1,0.3,2.7,'door')  # wing openings
    for u in (-4.48,-2.24,2.24,4.48):
        for z in (1.05,3.95):
            s.box(u-0.82,u-0.58,-5.01,-4.9,z,z+1.9,mat='accent'); s.box(u+0.58,u+0.82,-5.01,-4.9,z,z+1.9,mat='accent')
    s.steps(((-5.56,-4.88),(5.56,-4.88)),0.5,w=2.2,top=0.3,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/ridge 8.65m/chimney total 9.0m: 2.5 stories, photo proportion vs documented 11.1m facade.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
