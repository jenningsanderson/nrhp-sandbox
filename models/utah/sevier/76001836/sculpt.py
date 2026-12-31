#!/usr/bin/env python3
"""Redmond Town Hall (18 W. Main St., Redmond).
Evidence: Adobe 1881 one-room 24x36ft one-story gabled block adjoining south two-story 1890s light limestone ashlar town hall; regular segmental-arch 2/2 windows both floors, hipped roof, lowered belfry on E-W ridge, corbeled brick chimneys, boxed cornice; adobe stucco scored as stone, east doors flanking window, north chimney. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 14.5m (score 25.5), 264.5m2 13.3x21.0m N-S rectangle north-west of NRHP point on Main St; combined adobe+rock length and Main St address converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="76001836"; NAME='Redmond Town Hall'; GERS="3db5cfdd-1110-40de-b861-9fb4cca65d2d"
ANG=0; EAVE=6.4; TOTAL=10.6
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.25, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-111.864824575, 39.00620275)
FOOTPRINTS=[
 {'gersId': '3db5cfdd-1110-40de-b861-9fb4cca65d2d', 'version': 2, 'outline': [[-111.8648954, 39.0061076], [-111.8647479, 39.0061104], [-111.8647538, 39.0062979], [-111.8649012, 39.0062951], [-111.8648954, 39.0061076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])
PTS=footprint_from_wkb("010300000001000000050000007e5d3c725af75bc0e7204322c88043403872930758f75bc02e15c039c8804340df85522058f75bc049449d5ece8043405b11908a5af75bc002502047ce8043407e5d3c725af75bc0e7204322c8804340",-111.864824575,39.00620275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.6,6.6,-10.5,10.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        # openings with depth: trim frame box + dark inset box (regular, aligned; arch = stepped head)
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

    s.box(a,b,c,c+11,0,0.5,mat='trim'); s.walls(a,b,c,c+11,0.5,6.4)  # south rock town hall
    s.roof_hip(a,b,c,c+11,6.4,8.2,3.2,over=0.5)
    s.walls(a+1.5,b-1.5,c+11,d,0,3.6,mat='trim')  # north adobe stucco block, distinct from ashlar hall
    s.roof_gable(a+1.5,b-1.5,c+11,d,3.6,5.7,axis='v',over=0.4)
    # identity: openings/features

    for seg in [((b,c),(b,c+11)),((a,c+11),(a,c)),((a,c),(b,c))]:
        W(seg,[.22,.5,.78],1.15,1.1,3.5,'arch'); W(seg,[.22,.5,.78],1.15,4.0,6.05,'arch')
    W(((b,c+11),(b,d)),[.25,.75],1.0,0,2.6,'door'); W(((b,c+11),(b,d)),[.5],0.9,1.1,2.7,'arch')
    W(((a+1.5,d),(b-1.5,d)),[.5],0.9,1.1,2.7,'arch')
    # materials/refinement

    s.band(a,b,c,c+11,6.05,6.4,off=0.18); s.band(a+1.5,b-1.5,c+11,d,3.35,3.6,off=0.12)
    # square belfry tower on the ridge (photo 3): seated base, open arched stage, pyramidal cap
    s.box(-1.35,1.35,c+4.15,c+6.85,7.4,8.55,mat='trim')
    s.walls(-1.05,1.05,c+4.45,c+6.55,8.55,9.65,mat='trim')
    for seg in [((-1.05,c+4.45),(1.05,c+4.45)),((1.05,c+6.55),(-1.05,c+6.55)),((1.05,c+4.45),(1.05,c+6.55)),((-1.05,c+6.55),(-1.05,c+4.45))]:
        W(seg,[.5],1.05,8.75,9.6,'arch')
    s.box(-1.4,1.4,c+4.1,c+6.9,9.65,9.85,mat='trim'); s.pyramid(0,c+5.5,1.5,1.5,9.85,10.6)
    s.chimney(a+2,c+2,6.2,9.0,0.8,mat='accent'); s.chimney(b-2,c+9,6.2,9.0,0.8,mat='accent')
    s.chimney(0,d-0.6,3.4,6.2,0.9,mat='accent')  # adobe north chimney, seated on gable
    s.steps(((b,c),(b,c+11)),0.5,w=1.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m two-story rock block, hip ridge 8.2, belfry to 10.2 from photo proportion; Overture ML height 5.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
