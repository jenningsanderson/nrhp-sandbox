#!/usr/bin/env python3
"""Houghton House (72000092), St. Albans, Franklin County, VT.
Evidence: 1800 Federal house, basement + 2 stories, five-bay east front, rectangular main block with west ell, stone foundation (old-form Section 7).
Evidence: Flush wide-board front, clapboard elsewhere, hip main roof/gable ell, three brick chimneys, fanlight entrance and Palladian window above.
Evidence: c.1915 north porch on fluted Greek columns, three belt courses; photo shows white five-bay house with shutters.
Match: defensible weak match: nearest footprint 14.9m, main + ell plan. Chosen 4dcabd88-8396-4328-9890-68009a727f0c score 25.1 dist 14.9m.
Footprint problem: merged main/ell/porch footprint; porch zone simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 77.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="72000092"; NAME='Houghton House'; GERS="4dcabd88-8396-4328-9890-68009a727f0c"
ANG=77.8; EAVE=6.8; TOTAL=10.55
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-73.08451936, 44.807600380000004)
FOOTPRINTS=[
 {'gersId': '4dcabd88-8396-4328-9890-68009a727f0c', 'version': 1, 'outline': [[-73.0844, 44.8075177], [-73.0843427, 44.8077077], [-73.0844636, 44.8077262], [-73.0844744, 44.8076902], [-73.0846252, 44.8077133], [-73.0846672, 44.807574], [-73.0845718, 44.8075595], [-73.0845916, 44.8074937], [-73.0845362, 44.8074853], [-73.0845209, 44.8075362], [-73.0844, 44.8075177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000013f241cf664552c0773870bd5c674640018aecde654552c01b1d46f762674640f5ec03da674552c0a98f7692636746405a565007684552c05d26796462674640b89ad07f6a4552c0aa05402663674640cfc2f92f6b4552c0ca8cb7955e6746407dcad69f694552c07d09151c5e6746400be1e2f2694552c0ef9c1cf45b6746400095850a694552c019c0a5ad5b674640065559ca684552c006aba0585d67464013f241cf664552c0773870bd5c674640",-73.08451936,44.807600380000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="roof"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.26)/L
        for t in ts:
            P(seg,t-d,0.44,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.44,h0,h1,mat=mat,off=0.09)
    # stage-5: shuttered five-bay front, fanlight/Palladian, north porch, seated chimneys
    s.walls(-12.7,10.4,-11.1,3.1,0,6.8,mat="wall"); s.roof_hip(-12.7,10.4,-11.1,3.1,6.8,9.6,4.5)
    s.walls(10.4,14.5,-11.1,-1.4,0,5.2,mat="wall"); s.roof_gable(10.4,14.5,-11.1,-1.4,5.2,8.0,axis="u")
    s.box(-12.9,14.7,-11.3,3.3,0,0.5,mat="roof")  # stone foundation
    front=((-12.7,-11.1),(10.4,-11.1)); rear=((10.4,3.1),(-12.7,3.1))
    W(front,[0.1,0.3,0.7,0.9],1.05,1.0,3.05); SH(front,[0.1,0.3,0.7,0.9],1.05,1.0,3.05)
    W(front,[0.1,0.3,0.7,0.9],1.05,4.15,6.3); SH(front,[0.1,0.3,0.7,0.9],1.05,4.15,6.3)
    W(rear,[0.1,0.3,0.5,0.7,0.9],1.05,1.0,3.05); W(rear,[0.1,0.3,0.5,0.7,0.9],1.05,4.15,6.3)
    for seg in [((-12.7,3.1),(-12.7,-11.1)),((10.4,-11.1),(10.4,3.1))]:
        W(seg,[0.22,0.5,0.78],1.05,1.0,3.05); W(seg,[0.22,0.5,0.78],1.05,4.15,6.3)
    s.win(front,0.5,1.3,0.25,2.95,"door"); s.win(front,0.5,1.5,3.05,3.95,"disc")  # fanlight
    s.win(front,0.5,1.35,4.15,6.45,"arch")  # Palladian centre
    W(front,[0.435,0.565],0.55,4.15,5.9)
    for h in (3.55,6.45): P(front,0.5,22.6,h,h+0.16,mat="trim",off=0.06)  # belt courses, flush
    # north porch on fluted Greek columns
    s.box(-11.5,9.0,3.1,5.3,0,0.35,mat="trim"); s.box(-11.5,9.0,3.1,5.35,3.25,3.6,mat="trim")
    s.roof_shed_v(-11.5,9.0,3.1,5.45,3.95,3.6)
    for u in (-11.0,-6.8,-2.6,1.6,5.8,8.6): s.column(u,5.05,0.35,3.25,r=0.17)
    s.rail(((-11.5,5.2),(9.0,5.2)),0.4,1.25,n=22)
    W(((10.4,-11.1),(14.5,-11.1)),[0.3,0.7],1.0,1.0,2.9); W(((14.5,-1.4),(14.5,-11.1)),[0.3,0.7],1.0,1.0,2.9)
    W(((14.5,-1.4),(14.5,-11.1)),[0.3,0.7],1.0,3.85,5.0)
    for u in (-8.0,2.0): s.chimney(u,-4.0,8.7,10.55,w=0.85,mat="roof")
    s.chimney(12.45,-6.25,7.1,8.95,w=0.8,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.6m; Overture height 8.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
