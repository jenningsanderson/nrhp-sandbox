#!/usr/bin/env python3
"""District Number Four School (01000825), Craftsbury, Orleans County, VT.
Evidence: 1.5-story Greek Revival clapboard two-room schoolhouse, gable roof, centre chimney, concrete foundation, open belfry with bell on west end, hipped belfry roof.
Evidence: Paneled corner pilasters, full entablature on eaves facades, cornice returns, triangular louvered fan and Standard sign in west gable.
Evidence: c.1927 banks of four large 12/12 sash in both gable ends; centre south entrance with four-panel door, sidelights and later porch. Photos 2-3 show belfry, window banks, south porch.
Match: Chosen 8e2a5448 score41.2 name-sim 1.00 dist23.8m; all other candidates >237m away.
Footprint problem: oversize: 17.3x10.3m ML rectangle exceeds documented two-room plan (rooms c.27x23.5ft and 21x15ft); model rooted inside footprint at documented scale
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 43 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="01000825"; NAME='District Number Four School'; GERS="8e2a5448-e7d4-433b-aafc-a04dc57c30f8"
ANG=43; EAVE=4.4; TOTAL=10.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.15, 0.19, 0.23]; TEXTURE="clapboard"
ANCHOR=(-72.3747143, 44.6375191)
FOOTPRINTS=[
 {'gersId': '8e2a5448-e7d4-433b-aafc-a04dc57c30f8', 'version': 1, 'outline': [[-72.3746794, 44.637606], [-72.3748384, 44.6375], [-72.3747492, 44.6374322], [-72.3745902, 44.6375382], [-72.3746794, 44.637606]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000095f4ebffa1752c0dfddca129d5146403d52335afd1752c09a99999999514640f08c11e4fb1752c06b35da6097514640bc992c49f91752c0b1790bda9a514640095f4ebffa1752c0dfddca129d514640",-72.3747143,44.6375191)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    # documented width: 23.5 ft classroom = 7.2 m (length ~15 m kept)
    s.walls(-7.5,7.5,-3.6,3.6,0,4.4); s.roof_gable(-7.5,7.5,-3.6,3.6,4.4,6.95,axis="u")
    s.box(-6.95,-5.65,-0.65,0.65,6.35,6.75,mat="trim")  # belfry base, west end
    for du in (-6.8,-5.8):
        for dv in (-0.5,0.5): s.column(du,dv,6.75,8.75,r=0.11)
    s.box(-6.85,-5.75,-0.55,0.55,7.55,7.95,mat="accent")  # bell
    s.pyramid(-6.3,0,0.82,0.82,8.75,10.0)  # 1.64 m hipped belfry cap
    # identity / openings
    for u in (-7.5,7.5):  # banks of four 12/12 sash, both gable ends
        for t in (0.18,0.39,0.61,0.82): W(((u,-3.6),(u,3.6)),(t,),1.0,1.05,3.55)
    # triangular louvered fan in west gable (not a disc) + Standard sign band
    s.B.g.triangle("accent",P(s.T(-7.56,-1.05),4.85),P(s.T(-7.56,1.05),4.85),P(s.T(-7.56,0),6.15))
    s.box(-7.62,-7.5,-1.15,1.15,4.35,4.72,mat="trim")  # sign band, no lettering
    W(((7.5,-3.6),(7.5,3.6)),(0.5,),0.85,4.95,6.05)  # east gable 9/6 sash
    W(((-7.5,-3.6),(7.5,-3.6)),(0.16,0.84),1.05,1.2,3.2)
    W(((-7.5,-3.6),(7.5,-3.6)),(0.42,0.58),0.42,0.55,2.75)  # sidelights
    s.win(((-7.5,-3.6),(7.5,-3.6)),0.5,1.15,0.25,2.9,"door")
    # pedimented south porch
    s.box(-1.6,1.6,-5.15,-3.6,0,0.4,mat="trim")
    s.box(-1.7,1.7,-5.25,-3.5,3.02,3.28,mat="trim")  # entablature
    s.roof_gable(-1.7,1.7,-5.25,-3.5,3.28,4.05,axis="v",over=0.1)
    for u in (-1.45,1.45): s.column(u,-4.95,0.4,3.02,r=0.11)
    # north eaves facade: windows only (no invented door) + basement lights
    W(((-7.5,3.6),(7.5,3.6)),(0.2,0.5,0.8),1.05,1.2,3.2)
    W(((-7.5,3.6),(7.5,3.6)),(0.35,0.65),0.8,0.25,0.85)
    # materials / refinement
    s.chimney(0.8,0,6.2,8.1,w=0.8,mat="accent")  # centre chimney
    s.band(-7.5,7.5,-3.6,3.6,4.0,4.4,mat="trim",off=0.1)  # entablature
    for u in (-7.5,7.5):
        for v in (-3.6,3.6): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,4.4,mat="trim")
    s.steps(((-7.5,-5.15),(7.5,-5.15)),0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 6.95m at documented 7.2m width, belfry to 10.0m from 1.5-story schoolhouse photos; Overture height 11.4m is belfry-scale, not eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
