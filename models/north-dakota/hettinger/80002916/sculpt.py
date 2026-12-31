#!/usr/bin/env python3
"""Dr S W Hill Drug Store (1910), Regent. Section 7 + Photo 1 viewed: 2-story frame false-front facing Main St (south facade), tall display windows on low paneled wall 1st story, recessed slightly off-center main entry, second flush entry extreme east to 2nd-story doctor office, 4 evenly spaced 2nd-story windows in clapboard below flat parapeted roofline, cornice band, west double-sash 2nd-story front bay, rear 4 windows. Lot front 45ft. Match: assumptive+merged: named Hettinger Co Historical Society footprint (museum complex) 12.3m, score 27.7; drugstore block modelled within merged outline, held. Anchor=footprint ring vertex-mean. Frame u at 38deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="80002916"; NAME='Hill, Dr. S. W., Drug Store'; GERS="51252b87-c667-43fe-be33-a21c0e6cf455"
ANG=38; EAVE=7.2; TOTAL=8.7
WALL=[0.9, 0.88, 0.83, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-102.55528788333334,46.422447049999995)
FOOTPRINTS=[
 {"gersId": "51252b87-c667-43fe-be33-a21c0e6cf455", "version": 1, "outline": [[-102.5551676, 46.4223831], [-102.5553272, 46.4225346], [-102.5553448, 46.4225512], [-102.5554486, 46.4224992], [-102.5552715, 46.4223311], [-102.5551676, 46.4223831]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000002073afdd87a359c0097140a61036474012a5187b8aa359c0d736209d153647403c80eac48aa359c05a71602816364740fae648788ca359c0074b2b7414364740a839799189a359c0b74a0bf20e3647402073afdd87a359c0097140a610364740",-102.55528788333334,46.422447049999995)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-1.6),v+(0)),_th)  # stage-5: centred on footprint extent


def massing(s):
    s.walls(-6.8,6.8,-8,8,0,7.2)
    s.walls(-6.9,6.9,-8.55,-8,0,8.55)            # false-front south facade, full height (stage-5)
    s.box(-2.2,2.2,-8.6,-8.0,8.55,8.85,mat="wall")  # stepped false-front crest
    s.roof_shed_v(-6.8,6.8,-7.9,8,6.85,6.25)     # roof behind parapet, lowered/set back
def identity(s):
    for u in (-5.1,-1.7,1.7,5.1):                # four evenly spaced 2nd-story windows
        s.win(((-6.8,-8.55),(6.8,-8.55)),(u+6.8)/13.6,1.3,4.5,6.9)
        s.box(u-0.8,u+0.8,-8.68,-8.5,6.92,7.12,mat="trim")
    for u in (-4.9,-2.2,2.6): s.win(((-6.8,-8.55),(6.8,-8.55)),(u+6.8)/13.6,2.35,0.78,3.75)  # tall display
    s.win(((-6.8,-8.55),(6.8,-8.55)),0.53,1.5,0.15,3.75,"door")   # recessed main entry
    s.win(((-6.8,-8.55),(6.8,-8.55)),0.94,1.1,0.15,3.5,"door")    # east office entry
    for u in (-4.5,-1.5,1.5,4.5): s.win(((6.8,8),(-6.8,8)),(6.8-u)/13.6,1.1,4.5,6.7)
    for v in (-4,0,4):
        s.win(((6.8,-8),(6.8,8)),(v+8)/16,1.1,4.5,6.7)
        s.win(((-6.8,8),(-6.8,-8)),(8-v)/16,1.1,4.5,6.7)
def finish(s):
    s.band(-6.9,6.9,-8.55,-8,8.15,8.55,mat="trim",off=0.1)   # false-front cornice band
    s.band(-6.8,6.8,-8.55,8,3.85,4.18,mat="trim",off=0.08)   # storefront band
    for u in (-4.9,-2.2,2.6): s.box(u-1.18,u+1.18,-8.7,-8.5,0.12,0.75,mat="trim")  # paneled bulkheads
    for u in (-6.55,6.55): s.box(u-0.28,u+0.28,-8.72,-8.45,0,8.55,mat="trim")       # corner pilasters
    s.box(-3.6,3.6,-8.72,-8.52,4.25,4.8,mat="trim")          # sign board only
    s.box(-0.1,1.5,-8.95,-8.55,0.1,3.85,mat="roof")          # recessed-entry shadow box sides

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/false front 8.2m from photo.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
