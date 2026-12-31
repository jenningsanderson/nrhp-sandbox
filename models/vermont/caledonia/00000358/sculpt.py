#!/usr/bin/env python3
"""Building at 143 Highland Avenue (00000358), Hardwick, Caledonia County, VT.
Evidence: 2.5-story 5x4-bay clapboard tenement (c.1889), eaves-front, asphalt gable roof, granite foundation, two brick ridge chimneys (Section 7).
Evidence: South front: centred entry flanked by 2-story three-sided bay windows in bays 2 and 4, each capped by a single-light shed dormer; 2/2 sash (1/1 in bay side panels).
Evidence: Rear (north): 2-story 5-bay shed-roofed porch over two-thirds of wall, centred two-light shed dormer, full-height basement wall. Photos 1-2 show front/rear and gable ends.
Match: confident (nearest footprint 1.7m, 5x4-bay plan and bay-window bumps match). Chosen af04fbd6-28a2-43c4-a9fe-04d020b661dc score 38.3 dist 1.7m.
Footprint problem: none: footprint bumps are the front bay windows / rear porch zone; model rooted in main rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -28.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="00000358"; NAME='Building at 143 Highland Avenue'; GERS="af04fbd6-28a2-43c4-a9fe-04d020b661dc"
ANG=-28.9; EAVE=7.2; TOTAL=10.6
WALL=[0.94, 0.92, 0.87]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.2, 0.28, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.36821745833333, 44.50609440833333)
FOOTPRINTS=[
 {'gersId': 'af04fbd6-28a2-43c4-a9fe-04d020b661dc', 'version': 2, 'outline': [[-72.3683389, 44.5060482], [-72.3682037, 44.5059946], [-72.3681775, 44.5060283], [-72.3681662, 44.5060282], [-72.3681213, 44.5060885], [-72.3681244, 44.5060964], [-72.3681015, 44.5061258], [-72.3682373, 44.5061796], [-72.3682412, 44.5061747], [-72.3682617, 44.5061828], [-72.3683285, 44.5060971], [-72.3683073, 44.5060887], [-72.3683389, 44.5060482]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000e5652dd921752c08f99fa2fc6404640097140a6901752c0ef79596ec4404640e0675c38901752c0dcac0b89c5404640871ff708901752c048ed3488c5404640811da44c8f1752c0db300a82c740464004b7a4598f1752c0c94f4fc4c7404640f20698f98e1752c0b754efbac8404640b62a2e33911752c081f33d7eca4046408cc28943911752c004482355ca404640a4778599911752c01be61599ca404640d36bb3b1921752c0db8c2ecac74046403218c858921752c005b0b783c74046400e5652dd921752c08f99fa2fc6404640",-72.36821745833333,44.50609440833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: 5x4-bay proportions (was too deep), three-sided bays, shed dormers, real rear porch
    s.walls(-6.2,6.2,-6.5,3.5,0,7.2); s.roof_gable(-6.2,6.2,-6.5,3.5,7.2,10.6,axis='u')
    s.box(-6.35,6.35,-6.65,3.65,0,0.55,mat='roof')  # granite foundation
    front=((-6.2,-6.5),(6.2,-6.5)); rear=((6.2,3.5),(-6.2,3.5))
    W(front,[0.1,0.9],1.0,1.0,2.9); W(front,[0.1,0.5,0.9],1.0,4.2,6.1)  # bays 1,3,5 (2,4 are bay windows)
    s.win(front,0.5,1.2,0.25,2.85,'door'); s.steps(front,0.5,w=1.9,top=0.5,n=3)
    s.box(-1.7,1.7,-7.5,-6.5,2.95,3.2,mat='roof')  # entry hood
    for u in (-1.45,1.45): s.column(u,-7.3,0,2.95,r=0.1)
    for seg in [((-6.2,3.5),(-6.2,-6.5)),((6.2,-6.5),(6.2,3.5))]:
        W(seg,[0.125,0.375,0.625,0.875],1.0,1.0,2.9); W(seg,[0.125,0.375,0.625,0.875],1.0,4.2,6.1)
        s.win(seg,0.5,0.8,7.6,9.0)
    W(rear,[0.1,0.3,0.5,0.7,0.9],1.0,4.2,6.1)
    for u in (-3.72,3.72):  # 2-story three-sided bay windows, bays 2 and 4
        pts=[(u-1.35,-6.5),(u-0.9,-7.65),(u+0.9,-7.65),(u+1.35,-6.5)]
        s.prism(pts,0,7.0,mat='wall',cap='roof')
        for h0,h1 in [(1.0,2.9),(4.2,6.1)]:
            W(((u-0.9,-7.65),(u+0.9,-7.65)),[0.27,0.73],0.66,h0,h1)          # paired centre sash
            s.win(((u-1.35,-6.5),(u-0.9,-7.65)),0.5,0.52,h0,h1)               # 1/1 side panels
            s.win(((u+0.9,-7.65),(u+1.35,-6.5)),0.5,0.52,h0,h1)
        P(((u-0.9,-7.65),(u+0.9,-7.65)),0.5,1.7,3.25,4.05,mat='trim')        # panelled apron
        s.prism([(u-1.5,-6.4),(u-1.05,-7.85),(u+1.05,-7.85),(u+1.5,-6.4)],7.0,7.28,mat='roof',cap='roof')
    def shed_dormer(u,vfront,sgn,w,nwin):
        vb=vfront+sgn*1.9
        s.walls(u-w/2,u+w/2,min(vfront,vb),max(vfront,vb),7.35,8.65,sides='EW'+('S' if sgn>0 else 'N'))
        QUAD([(u-w/2-0.15,vfront-sgn*0.2,8.75),(u+w/2+0.15,vfront-sgn*0.2,8.75),
              (u+w/2+0.15,vb,9.45),(u-w/2-0.15,vb,9.45)],mat='roof')
        seg=((u-w/2,vfront),(u+w/2,vfront))
        W(seg,[0.5] if nwin==1 else [0.28,0.72],0.62,7.55,8.5)
    for u in (-3.72,3.72): shed_dormer(u,-6.15,1,1.7,1)   # single-light shed dormers over bays
    shed_dormer(0.0,3.15,-1,2.1,2)                        # two-light rear shed dormer
    # rear 2-story porch over two-thirds of wall + full-height basement
    s.box(-6.2,2.1,3.5,5.35,0,0.4,mat='roof')             # stone basement/deck base
    P(((2.1,3.5),(-6.2,3.5)),0.5,8.0,0.4,3.2,mat='roof',off=0.06)  # basement wall face
    W(((2.1,3.5),(-6.2,3.5)),[0.18,0.42,0.82],0.85,0.9,2.5)
    s.win(((2.1,3.5),(-6.2,3.5)),0.63,1.05,0.4,2.6,'door')
    for deck in (3.25,):
        s.box(-6.2,2.1,3.5,5.35,deck,deck+0.22,mat='trim')
    s.roof_shed_v(-6.2,2.1,3.5,5.45,7.15,6.65)
    for u in (-5.9,-4.25,-2.6,-0.95,0.7,1.95):
        s.column(u,5.15,0.4,3.25,r=0.11); s.column(u,5.15,3.47,6.7,r=0.11)
    s.rail(((-6.2,5.25),(2.1,5.25)),0.45,1.35,n=16); s.rail(((-6.2,5.25),(2.1,5.25)),3.5,4.4,n=16)
    s.rail(((2.1,3.6),(2.1,5.25)),3.5,4.4,n=4)
    W(rear,[0.18,0.42,0.66],1.0,1.0,2.9)  # rear wall windows behind porch (upper row above)
    for u in (-3.4,3.6): s.chimney(u,-1.5,9.7,11.5,w=0.85,mat='roof')
    s.band(-6.2,6.2,-6.5,3.5,6.8,7.2,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.6m from 2.5 stories in photos; Overture height 12.6m is above ridge (ML), not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
