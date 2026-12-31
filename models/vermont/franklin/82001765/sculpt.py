#!/usr/bin/env python3
"""Evarts-McWilliams House (82001765), Georgia, Franklin County, VT.
Evidence: c.1799 Federal house, gable-roofed rectangular 2.5-story 5x3-bay wood frame/clapboard, 46.5x26.2ft, two interior chimneys (old-form Section 7).
Evidence: Central eaves-front entrance with Tuscan columns/entablature/sidelights, modillioned cornice/pedimented gables, 12/2 sash.
Evidence: Projecting rear ell c.1835; photos show white five-bay house, shutters, chimneys and ell.
Match: confident: point-in footprint. Chosen bc4a9d1a-fe17-4555-8898-0476ed6d21b2 score 90.0 dist 0.0m.
Footprint problem: merged main + rear ell footprint; modelled as two masses
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 60.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="82001765"; NAME='Evarts-McWilliams House'; GERS="bc4a9d1a-fe17-4555-8898-0476ed6d21b2"
ANG=60.5; EAVE=6.8; TOTAL=11.35
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-73.14235296, 44.78227554666667)
FOOTPRINTS=[
 {'gersId': 'bc4a9d1a-fe17-4555-8898-0476ed6d21b2', 'version': 1, 'outline': [[-73.1423012, 44.782284], [-73.1423447, 44.7823014], [-73.1423184, 44.7823347], [-73.1423599, 44.7823514], [-73.142497, 44.7824065], [-73.1425845, 44.782296], [-73.1424474, 44.7822409], [-73.1424059, 44.7822242], [-73.1423838, 44.7822521], [-73.1423403, 44.7822347], [-73.1423521, 44.7822197], [-73.1422603, 44.7821828], [-73.1422094, 44.7822471], [-73.1421988, 44.7822604], [-73.1422907, 44.7822973], [-73.1423012, 44.782284]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000009f0b7e761b4952c08f17d2e12164464092d0f12c1c4952c0b94ec873226446409e67a2be1b4952c053831f8b23644640c2b0b26c1c4952c06b7d361724644640cdb1bcab1e4952c0c3d66ce525644640a81abd1a204952c054e57b46226446409d19b3db1d4952c0fb8b4578206446407ad0a22d1d4952c0e4912eec1f644640bc1ef1d01c4952c0195d39d620644640c8597d1a1c4952c0ef254344206446401581fb4b1c4952c0bae46ec61f6446403a01f2ca1a4952c032bfe4901e644640c38b74f5194952c007f247ac20644640f3e1fec8194952c05a7ad91b2164464099c1734a1b4952c0e39f6351226446409f0b7e761b4952c08f17d2e121644640",-73.14235296,44.78227554666667)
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
    # stage-5: shuttered five-bay front, Tuscan portico, lowered ell roof, ridge chimneys
    s.walls(-7.0,7.0,0.8,17.0,0,6.8,mat="wall"); s.roof_gable(-7.0,7.0,0.8,17.0,6.8,10.2,axis="u",over=0.45)
    s.walls(-5.3,4.5,-11.4,0.8,0,5.4,mat="wall"); s.roof_gable(-5.3,4.5,-11.4,0.8,5.4,7.55,axis="v",over=0.4)
    front=((-7.0,17.0),(7.0,17.0))
    W(front,[0.1,0.3,0.7,0.9],1.1,1.0,3.15); SH(front,[0.1,0.3,0.7,0.9],1.1,1.0,3.15)
    W(front,[0.1,0.3,0.5,0.7,0.9],1.1,4.2,6.45); SH(front,[0.1,0.3,0.5,0.7,0.9],1.1,4.2,6.45)
    for seg in [((-7.0,0.8),(-7.0,17.0)),((7.0,17.0),(7.0,0.8))]:
        W(seg,[0.14,0.38,0.62,0.86],1.05,1.0,3.15); W(seg,[0.14,0.38,0.62,0.86],1.05,4.2,6.45)
    s.win(front,0.5,1.35,0.25,3.1,"door")
    W(front,[0.415,0.585],0.42,0.7,2.9)  # sidelights
    # Tuscan entrance portico with pediment and entablature
    s.box(-2.25,2.25,16.9,18.75,3.35,3.7,mat="trim")
    s.roof_gable(-2.25,2.25,16.9,18.75,3.7,4.75,axis="v",over=0.15,gable="trim")
    for u in (-1.85,-0.62,0.62,1.85): s.column(u,18.45,0,3.35,r=0.14)
    s.steps(front,0.5,w=3.0,top=0.45,n=3)
    s.brackets(((-7.0,17.05),(7.0,17.05)),6.8,n=16)  # modillion cornice
    s.band(-7.0,7.0,0.8,17.0,6.35,6.8,mat="trim",off=0.12)
    W(((-5.3,-11.4),(4.5,-11.4)),[0.2,0.5,0.8],1.05,1.0,3.0); W(((-5.3,-11.4),(4.5,-11.4)),[0.2,0.5,0.8],1.05,3.95,5.15)
    W(((-5.3,0.8),(-5.3,-11.4)),[0.2,0.5,0.8],1.05,1.0,3.0); W(((4.5,-11.4),(4.5,0.8)),[0.2,0.5,0.8],1.05,1.0,3.0)
    s.win(((-5.3,-11.4),(4.5,-11.4)),0.5,1.15,0.25,2.9,"door")
    for u in (-3.6,3.6): s.chimney(u,8.9,9.55,11.35,w=0.9,mat="roof")  # interior chimneys on the ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.2m; Overture height 9.7m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
