#!/usr/bin/env python3
"""Monroe City Hall (10 N. Main St., Monroe).
Evidence: Spanish Colonial Revival city hall (1934): one-story square plan, parapeted flat roof, curvilinear gable centered on symmetrical facade, round arches with low-relief carving over facade windows, recessed round-arch front door, white stucco. NPS Text Sec.7 + photo viewed; facade west to Main St.
MATCH: Score 40.0, dist 0.0, 166.1m2 13.8x12.8m square plan at 10N Main. Strong match; facade orientation from address/photo.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="85000814"; NAME='Monroe City Hall'; GERS="076ff7c9-0c2e-48ef-ba16-af1fc48d9947"
ANG=0; EAVE=5.75; TOTAL=7.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.6, 0.58, 0.54, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="stucco"
ANCHOR=(-112.12180075, 38.6327745)
FOOTPRINTS=[
 {'gersId': '076ff7c9-0c2e-48ef-ba16-af1fc48d9947', 'version': 2, 'outline': [[-112.1217257, 38.6328322], [-112.12188, 38.6328287], [-112.1218758, 38.6327168], [-112.1217215, 38.6327203], [-112.1217257, 38.6328322]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("010300000001000000050000004b25975aca075cc0896d41a5005143405682c5e1cc075cc02f3ce5870051434020cb27d0cc075cc09cd035ddfc504340166ef948ca075cc0f60192fafc5043404b25975aca075cc0896d41a500514340",-112.12180075,38.6327745)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.9,6.9,-6.4,6.4  # footprint bbox in u/v metres about anchor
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

    s.box(a,b,c,d,0,0.9,mat='trim'); s.walls(a,b,c,d,0.9,5.2)
    s.walls(a,b,c,d,5.2,5.75)  # parapet
    for i in range(7): s.box(a+0.4+i*1.85,a+2.2+i*1.85,c+0.4,d-0.4,5.32,5.46,mat='roof')  # flat roof plane behind parapet
    s.band(a,b,c,d,5.68,5.88,mat='trim',off=0.2)  # parapet coping
    # identity: openings/features

    W(((a,d),(a,c)),[.5],1.5,0.9,3.8,'arch')
    W(((a,d),(a,c)),[.18,.82],1.4,1.8,4.2,'arch')
    for seg in [((a,c),(b,c)),((b,d),(a,d)),((b,c),(b,d))]:
        W(seg,[.22,.5,.78],1.0,2.1,4.35); W(seg,[.35,.65],0.95,0.22,0.82)  # regular side + basement windows
    # materials/refinement

    # curvilinear gable: raised shaped parapet centred on west facade, stepped curve with coping
    for hw,h0,h1 in [(3.3,5.2,6.15),(2.35,6.15,6.72),(1.35,6.72,7.08),(0.55,7.08,7.38)]:
        s.box(a-0.42,a+0.18,-hw,hw,h0,h1,mat='wall'); s.box(a-0.5,a+0.1,-hw-0.12,hw+0.12,h1-0.14,h1,mat='trim')
    W(((a,d),(a,c)),[.5],0.75,5.9,6.7,'arch')  # gable niche
    s.band(a,b,c,d,4.85,5.2,off=0.16)
    s.steps(((a,d),(a,c)),0.5,w=2.6,top=0.95,n=6)
    s.rail(((a-0.4,-1.35),(a-2.1,-1.35)),0.55,1.45,n=5); s.rail(((a-0.4,1.35),(a-2.1,1.35)),0.55,1.45,n=5)  # entrance stair rails
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 5.2m, curvilinear gable to 6.4 from photo; Overture ML 4.9 close to parapet.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
