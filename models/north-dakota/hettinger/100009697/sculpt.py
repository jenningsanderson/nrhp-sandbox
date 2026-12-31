#!/usr/bin/env python3
"""Andrew Erickson Barn (1952), 1104 7th St NE, Hettinger. Nomination Text+Photos NOT digitized (placeholder); substitute evidence SHSND release: common dairy/beef barn, low concrete sidewall, Gothic-arched roof, 30x100ft, cedar siding painted (red in press photo description), original windows. Modelled from those stated facts only; openings inferred rhythm, flagged. Match: assumptive by dimensions: nomination not digitized; 31.1x10.5m footprint 151m from point matches reported 30x100ft Gothic-arch barn, nearest candidates rejected as too small/square; held. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="100009697"; NAME='Erickson, Andrew, Barn'; GERS="82043096-8313-43bd-bead-0786ca7d6ab8"
ANG=0; EAVE=2.2; TOTAL=8.2
WALL=[0.56, 0.17, 0.13, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-102.51494619999998,46.152623)
FOOTPRINTS=[
 {"gersId": "82043096-8313-43bd-bead-0786ca7d6ab8", "version": 4, "outline": [[-102.515109, 46.152661], [-102.515109, 46.152566], [-102.514702, 46.152566], [-102.514702, 46.152661], [-102.515109, 46.152661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000438bd8bf7a059c0f52f49658a1347400438bd8bf7a059c0a33d5e4887134740e44ba8e0f0a059c0a33d5e4887134740e44ba8e0f0a059c0f52f49658a1347400438bd8bf7a059c0f52f49658a134740",-102.51494619999998,46.152623)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(3.0),v+(-1.0)),_th)  # stage-5: centred on footprint extent


def massing(s):
    s.walls(-15,15,-4.6,4.6,0,2.2,mat="roof")    # low concrete sidewall (grey)
    s.walls(-15,15,-4.6,4.6,2.2,3.4)             # red cedar siding springing
    for v0,v1,h0,h1 in ((-4.6,-3.4,3.4,5.6),(-3.4,-2.2,5.6,7.0),(-2.2,-1.0,7.0,7.9),(-1.0,1.0,7.9,8.2),
                        (1.0,2.2,7.9,7.0),(2.2,3.4,7.0,5.6),(3.4,4.6,5.6,3.4)):
        s.roof_shed_v(-15,15,v0,v1,h0,h1)         # Gothic-arched roof, 7 segments/side (stage-5 smoother)
    for x in (-15,15):                            # stepped gable infill following the arch
        for v0,v1,h in ((-4.6,4.6,5.4),(-3.4,3.4,6.9),(-2.2,2.2,7.85),(-1.0,1.0,8.15)):
            s.walls(x-0.12,x+0.12,v0,v1,3.4,h)
def identity(s):
    s.win(((15,-4.6),(15,4.6)),0.5,3.6,0.15,3.6,"door")
    s.win(((-15,4.6),(-15,-4.6)),0.5,3.0,0.15,3.2,"door")
    for u in (-11,-7,-3,1,5,9,12.5):             # original windows, regular rhythm (inferred, flagged)
        s.win(((-15,-4.6),(15,-4.6)),(u+15)/30,0.85,2.45,3.25)
        s.win(((15,4.6),(-15,4.6)),(15-u)/30,0.85,2.45,3.25)
def finish(s):
    s.band(-15,15,-4.6,4.6,2.05,2.32,mat="trim",off=0.07)
    s.box(-15,15,-0.35,0.35,8.15,8.32,mat="trim")  # ridge cap; inferred roof vents removed (stage-5)
    for x in (15.05,-15.05):                       # end-door framing
        s.box(x-0.08,x+0.08,-1.95,1.95,3.55,3.8,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Concrete sidewall 2.2m/arch top 8.2m estimated for 30ft-wide Gothic barn; no nomination heights digitized.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
