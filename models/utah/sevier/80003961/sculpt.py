#!/usr/bin/env python3
"""Wall, Joseph, Gristmill (355 S. 250 East, Glenwood).
Evidence: Fieldstone gristmill in two stages: west older 1.5-story gable-roofed mill (adobe west gable, rough ashlar quoins, massive wood lintels), east c.1900 2.5-story addition perpendicular in plan with Mansard roof, regular coursed fieldstone. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint, score 90, 251.2m2 21.8x12.2m; two-stage E-W massing fits trace. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003961"; NAME='Wall, Joseph, Gristmill'; GERS="3718e0b7-ddb9-4bdf-b30f-04d46cb62484"
ANG=0; EAVE=6.8; TOTAL=9.5
WALL=[0.63, 0.57, 0.49, 1]; ROOF=[0.36, 0.32, 0.27, 1]; ACCENT=[0.4, 0.28, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.98556099999999, 38.758302549999996)
FOOTPRINTS=[
 {'gersId': '3718e0b7-ddb9-4bdf-b30f-04d46cb62484', 'version': 5, 'outline': [[-111.9856835, 38.7582478], [-111.9854355, 38.7582518], [-111.9854385, 38.7583578], [-111.9856865, 38.7583528], [-111.9856835, 38.7582478]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("010300000001000000050000003c2d3f7015ff5bc0c9a18f430e61434050340f6011ff5bc00a911d650e614340096ea46c11ff5bc050d54ede11614340f566d47c15ff5bc03e6a5db4116143403c2d3f7015ff5bc0c9a18f430e614340",-111.98556099999999,38.758302549999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-10.9,10.9,-6.1,6.1  # footprint bbox in u/v metres about anchor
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

    s.walls(a,0,c+1,d-1,0,4.2); s.roof_gable(a,0,c+1,d-1,4.2,6.4,axis='u',over=0.4,gable='trim')  # west mill, adobe gable, lower ridge
    # east Mansard: steep lower slope with clear break to shallow upper slope
    s.walls(0,b,c,d,0,6.8); s.roof_hip(0,b,c,d,6.8,8.7,1.15,over=0.45)
    s.roof_hip(1.15,b-1.15,c+1.15,d-1.15,8.62,9.35,2.6,over=0.12)
    # identity: openings/features

    for seg in [((0,d),(b,d)),((0,c),(b,c))]:  # east block: small square windows, massive wood lintels
        W(seg,[.28,.72],0.9,1.8,2.75); W(seg,[.28,.72],0.9,4.5,5.45)
    W(((a,c+1),(0,c+1)),[.3,.75],0.9,1.8,2.75); W(((a,d-1),(a,c+1)),[.5],0.8,4.5,5.4)
    W(((a,c+1),(0,c+1)),[.55],2.3,0,3.1,'door'); W(((0,c),(b,c)),[.5],2.0,0,3.0,'door')  # large mill openings, south
    W(((b,c),(b,d)),[.35,.7],0.9,1.8,2.75); W(((b,c),(b,d)),[.35,.7],0.9,4.5,5.45)
    for u in (3.0,7.8):  # wood lintels over south windows
        s.box(u-0.75,u+0.75,c-0.22,c+0.05,2.78,3.05,mat='accent'); s.box(u-0.75,u+0.75,c-0.22,c+0.05,5.48,5.75,mat='accent')
    # materials/refinement

    s.band(0,b,c,d,6.45,6.8,off=0.15)
    for u,v in [(a+0.3,c+1.3),(a+0.3,d-1.3),(b-0.3,c+0.3),(b-0.3,d-0.3)]:
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,4.2,mat='trim')  # quoins
    s.chimney(b-2.5,0,8.3,9.5,0.75,mat='accent')  # seated through Mansard break
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m east addition, Mansard top 9.0; west ridge 6.6 from photos; Overture ML 4.7 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
