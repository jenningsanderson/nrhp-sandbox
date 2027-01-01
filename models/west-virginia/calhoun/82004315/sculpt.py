#!/usr/bin/env python3
"""Alberts Chapel (U.S. 119/33, Sand Ridge).
Evidence: 1903 Alberts Chapel: octagonal frame church, vertical board-and-batten walls, tall narrow triangular-headed double-hung window centred on each octagon plane except rear pulpit segment, Latin-cross muntins, shallow bracketed eaves, each octagonal roof plane rising at medium pitch to an octagonal louvered belfry with battered base, diminutive octagonal belfry roof and soaring wooden finial, double-door entrance with transom, double-pedimented overdoor and small shed porch. Photo 1 viewed: white octagon, pointed windows, shingled octagonal roof, open belfry, cemetery around.
MATCH: Top candidate score 57.5, Overture name exactly 'Alberts Chapel', 112 m2 octagonal footprint (8 vertices, 12.5x12.4 m) matching the octagonal plan - identity verified by name and form. No merge.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004315"; NAME='Alberts Chapel'; GERS="579004a2-9ab9-484e-a7e4-5b345ad8eb1c"
ANG=0; EAVE=4.4; TOTAL=9.8  # wall raised toward photo proportion
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="board-and-batten"  # vertical battens modelled; plain texture (no horizontal clapboard)
ANCHOR=(-81.0613258875, 38.806120525)
FOOTPRINTS=[
 {'gersId': '579004a2-9ab9-484e-a7e4-5b345ad8eb1c', 'version': 1, 'outline': [[-81.0613976, 38.8061177], [-81.0613755, 38.80608], [-81.0613232, 38.8060649], [-81.0612709, 38.8060806], [-81.0612535, 38.8061234], [-81.0612763, 38.8061615], [-81.0613299, 38.8061777], [-81.0613802, 38.8061584], [-81.0613976, 38.8061177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000630333f0ed4354c0061d63dd2e674340a4518193ed4354c0d7fa22a12d6743401c9f24b8ec4354c00dfa77222d67434093ecc7dceb4354c054782ba62d674340ffd0cc93eb4354c029c5330d2f67434046216ef3eb4354c0ace5ce4c3067434016b13ed4ec4354c0db21b4d430674340cee737a7ed4354c0a6b2cd3230674340630333f0ed4354c0061d63dd2e674340",-81.0613258875,38.806120525)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    OCT=[(-6.2,-0.3),(-4.3,-4.5),(0.2,-6.1),(4.8,-4.4),(6.3,0.3),(4.3,4.5),(-0.3,6.3),(-4.7,4.2)]
    s.prism(OCT,0,4.4,mat='wall')  # octagonal board-and-batten walls (raised), footprint vertices
    s.cone(0,0,6.55,4.4,6.7,mat='roof',seg=8)  # octagonal roof, REDUCED overhang
    s.cyl(0,0,1.6,6.7,7.05,mat='trim',seg=8); s.cyl(0,0,1.38,7.05,8.3,mat='trim',seg=8)  # battered belfry base + belfry drum (louver openings below)
    s.cone(0,0,1.65,8.3,9.15,mat='roof',seg=8)  # diminutive belfry roof
    s.box(-0.06,0.06,-0.06,0.06,9.15,9.8,mat='trim'); s.cyl(0,0,0.16,9.35,9.55,mat='trim',seg=8)  # slim soaring finial + ball
    # openings/features

    def triwin(a,b,t=0.5,w=0.9,h0=1.0,h1=3.85):
        # dark triangular-headed sash (custom outline, not pale gothic fan) + casing + Latin-cross muntins + triangular hood
        aa,bb=s.T(*a),s.T(*b)
        s.B.poly(aa,bb,t,w+0.3,[(-.5,h0-0.06),(.5,h0-0.06),(.5,h1-0.55),(0,h1+0.14),(-.5,h1-0.55)],'trim',0.06)
        s.B.poly(aa,bb,t,w,[(-.5,h0),(.5,h0),(.5,h1-0.5),(0,h1),(-.5,h1-0.5)],'accent',0.10)
        s.B.poly(aa,bb,t,0.07,[(-.5,h0),(.5,h0),(.5,h1-0.35),(-.5,h1-0.35)],'trim',0.13)  # Latin-cross vertical
        s.B.poly(aa,bb,t,w*0.82,[(-.5,h1-0.95),(.5,h1-0.95),(.5,h1-0.86),(-.5,h1-0.86)],'trim',0.13)  # Latin-cross horizontal (upper sash)
        s.B.poly(aa,bb,t,w+0.45,[(-.5,h1-0.42),(.5,h1-0.42),(0,h1+0.28)],'roof',0.14)  # triangular hood
    for i in range(8):
        a,b=OCT[i],OCT[(i+1)%8]
        if i==5: continue  # rear pulpit segment ONLY: seven windows total
        if i==1: triwin(a,b,t=0.82,w=0.62,h0=1.1,h1=3.7)  # seventh window beside entrance doors (inferred placement)
        else: triwin(a,b)
        for f in (0.18,0.38,0.62,0.82):  # vertical board-and-batten strips
            p=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f); q=(a[0]+(b[0]-a[0])*(f+0.025),a[1]+(b[1]-a[1])*(f+0.025))
            s.seg(p,q,0,4.4,mat='trim',off=0.025)
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; s.box(mx-0.11,mx+0.11,my-0.11,my+0.11,3.95,4.4,mat='trim')  # eave bracket, each plane
    for i in range(8):  # dark LOUVRED openings, every belfry face + slats
        import math as _m; ang=_m.radians(i*45+22.5); cx,cy=1.42*_m.cos(ang),1.42*_m.sin(ang); tx,ty=-_m.sin(ang),_m.cos(ang)
        seg=((cx-tx*0.45,cy-ty*0.45),(cx+tx*0.45,cy+ty*0.45)); W(seg,[0.5],0.68,7.2,8.15)
        for h in (7.45,7.7,7.95): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.62,[(-.5,h),(.5,h),(.5,h+0.06),(-.5,h+0.06)],'trim',0.12)
    W((OCT[1],OCT[2]),[0.38],1.5,0,2.7,'door')  # double-door entrance with transom
    s.box(-3.1,-0.9,-6.85,-5.85,2.8,2.98,mat='roof')  # small shed porch over entrance
    for u in (-2.95,-1.05): s.column(u,-6.65,0,2.8,r=0.09)
    s.roof_gable(-3.0,-2.05,-6.35,-5.95,3.05,3.45,axis='v',over=0.05,mat='trim',gable='trim'); s.roof_gable(-1.95,-1.0,-6.35,-5.95,3.05,3.45,axis='v',over=0.05,mat='trim',gable='trim')  # double-pedimented overdoor (gouge-work omitted)
    s.box(-0.75,-0.25,-6.28,-6.12,1.7,2.3,mat='trim')  # plaque beside door (lettering excepted)
    # materials/refinement

    s.steps((OCT[1],OCT[2]),0.38,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9 m / total 9.8 m (finial) from single-story octagon + roof + belfry in Section 7/photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
