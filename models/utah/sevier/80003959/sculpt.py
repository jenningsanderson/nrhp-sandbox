#!/usr/bin/env python3
"""Elsinore Sugar Factory (E of Elsinore, Elsinore).
Evidence: Utah-Idaho Sugar warehouse (1910): large brick symmetrical rectangular gabled building, piers divide elevations into bays, brick corbelling cornice, segmental-arch openings, big gable-end doors. Office/rooming house is the separate extant building east, NOT modelled. NPS Text Sec.7 + Photos 1-4 viewed.
MATCH: Nearest 25.5m (score 14.5), 579.2m2 irregular outline whose main N-S bar is the long warehouse; smaller rectangular candidate east converges as office/rooming house, corroborating complex layout; large SE candidate rejected as later industrial mass. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003959"; NAME='Elsinore Sugar Factory'; GERS="4ece5e70-6c3f-4753-b383-70038301a72b"
ANG=0; EAVE=7.2; TOTAL=10.8
WALL=[0.58, 0.33, 0.25, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.4, 0.24, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.12396057142857, 38.681669549999995)
FOOTPRINTS=[
 {'gersId': '4ece5e70-6c3f-4753-b383-70038301a72b', 'version': 2, 'outline': [[-112.123923, 38.6815375], [-112.1239282, 38.6817229], [-112.1237968, 38.6817251], [-112.1237985, 38.6817846], [-112.1239352, 38.6817823], [-112.1239382, 38.681889], [-112.1240508, 38.6818871], [-112.1240462, 38.6817238], [-112.1240475, 38.6817238], [-112.1240426, 38.6815501], [-112.1240815, 38.6815495], [-112.1240795, 38.6814783], [-112.1238892, 38.6814816], [-112.1238908, 38.6815381], [-112.123923, 38.6815375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("0103000000010000000f000000390ebc5aee075cc0b1bfec9e3c57434056838b70ee075cc096372cb2425743405dd66949ec075cc061aea0c442574340cf328b50ec075cc04ef5bfb744574340b0b4e78dee075cc0efbe74a44457434068ee7c9aee075cc04640852348574340bb42c472f0075cc03a089513485743405b0c795ff0075cc0d2f3b8b942574340a3e9ec64f0075cc0d2f3b8b942574340e4935f50f0075cc0f30a9f083d574340792288f3f0075cc0768d96033d574340a8a624ebf0075cc083b751ae3a574340f794f7cced075cc0b26900ca3a5743409e91add3ed075cc02e3df5a33c574340390ebc5aee075cc0b1bfec9e3c574340",-112.12396057142857,38.681669549999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-10.5,14.2,-21.1,24.3  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        # openings with depth: dark inset box + trim sill/lintel (regular, aligned; arch = stepped head)
        (ax,ay),(bx,by)=seg; n,_L=s.B.outward(s.T(ax,ay),s.T(bx,by)); horiz=abs(bx-ax)>abs(by-ay)
        def bx_(cx,cy,ww,dep,hh0,hh1,mat):
            if horiz: s.box(cx-ww/2,cx+ww/2,cy-n[1]*0.03,cy+n[1]*dep,hh0,hh1,mat=mat)
            else: s.box(cx-n[0]*0.03,cx+n[0]*dep,cy-ww/2,cy+ww/2,hh0,hh1,mat=mat)
        for t in ts:
            cx,cy=ax+(bx-ax)*t,ay+(by-ay)*t
            bx_(cx,cy,w+0.26,0.2,h0-0.12,h0-0.02,'trim'); bx_(cx,cy,w+0.26,0.2,h1+0.02,h1+0.14,'trim')
            bx_(cx,cy,w,0.17,h0,h1,'accent' if kind=='door' else 'roof')
            if kind in ('arch','gothic'):
                bx_(cx,cy,w*0.62,0.17,h1-0.05,h1+w*0.3,'roof'); bx_(cx,cy,0.2,0.2,h1+w*0.18,h1+w*0.42,'trim')
            elif kind=='disc':
                bx_(cx,cy,w*0.66,0.19,h0+(h1-h0)*0.18,h1-(h1-h0)*0.18,'roof')
            else:
                bx_(cx,cy,w,0.19,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim')

    # symmetrical warehouse volume only: irregular 579m2 trace merges later mass, so the
    # modelled bar is trimmed to photo proportion (~30x12.5m, tall steep gable), centred in trace
    s.walls(a+2.5,a+15,c+7,d-8,0,7.2); s.roof_gable(a+2.5,a+15,c+7,d-8,7.2,10.8,axis='v',over=0.45)
    # identity: openings/features

    for seg in [((a+15,c+7),(a+15,d-8)),((a+2.5,d-8),(a+2.5,c+7))]:
        W(seg,[.085,.255,.42,.58,.745,.915],1.25,2.6,5.4,'arch')  # one arch opening per bay, between piers
    W(((a+2.5,c+7),(a+15,c+7)),[.5],3.6,0,4.8,'arch'); W(((a+2.5,c+7),(a+15,c+7)),[.5],1.3,8.0,9.3,'arch')  # big segmental-arch gable doors
    W(((a+15,d-8),(a+2.5,d-8)),[.5],3.0,0,4.4,'arch'); W(((a+15,d-8),(a+2.5,d-8)),[.5],1.3,8.0,9.3,'arch')
    # materials/refinement

    s.band(a+2.5,a+15,c+7,d-8,6.7,7.2,mat='accent',off=0.2)  # corbelled brick cornice
    for t in [0,.17,.34,.5,.66,.83,1.0]:  # piers dividing elevations into regular bays
        v=c+7+(d-15-c)*t; s.box(a+14.8,a+15.35,v-0.4,v+0.4,0,7.2,mat='accent'); s.box(a+2.15,a+2.7,v-0.4,v+0.4,0,7.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5m, ridge 9.6 from warehouse photo proportion; Overture ML 4.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
