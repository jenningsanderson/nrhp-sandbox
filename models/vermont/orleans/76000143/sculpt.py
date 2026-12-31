#!/usr/bin/env python3
"""Haskell Free Library and Opera House (76000143), Derby Line, Orleans County, VT.
Evidence: 2.5-story granite/brick library-opera house on international boundary: cut granite first story, yellow brick second, granite foundation, denticulated cornice, hipped main roof.
Evidence: 3-story polygonal SW tower dominates south facade: 12/1 stained-glass windows, round-arch third-story windows with granite keystones, tall octagonal roof with finial.
Evidence: Granite balustraded porches centre (library, entablature lettered Haskell Free Library) and east (opera house, bay above); bay dormer breaks cornice in axis with centre porch; west 7-bay facade with central pavilion and pedimented porch. Photo 1 south facade.
Match: Chosen 5073c16d score105.1 point-in-footprint name Haskell Free Library & Opera House; neighbours >33m rejected.
Footprint problem: complex: footprint includes main block, SW tower, entrance porches and east opera-house wing; modelled as documented complex
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 55 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): west 7-bay facade with projecting
central pavilion, columned second-story porch and pediment, gabled rear
(hipped south only), three-window tower/dormer bands, cut-granite first
story on all elevations, open granite porches."""
import sys
from pathlib import Path
REF="76000143"; NAME='Haskell Free Library and Opera House'; GERS="5073c16d-8364-4bc7-bb3e-ebc28501c64d"
ANG=55; EAVE=9.5; TOTAL=17.5
WALL=[0.76, 0.62, 0.42]; ROOF=[0.3, 0.3, 0.33]; ACCENT=[0.18, 0.22, 0.27]; TEXTURE="brick"
ANCHOR=(-72.09772754583334, 45.005764329166674)
FOOTPRINTS=[
 {'gersId': '5073c16d-8364-4bc7-bb3e-ebc28501c64d', 'version': 4, 'outline': [[-72.097562, 45.0059214], [-72.0976303, 45.0059558], [-72.0977452, 45.0058418], [-72.0977651, 45.0058518], [-72.0978167, 45.0058006], [-72.0978006, 45.0057925], [-72.0978312, 45.0057621], [-72.0978527, 45.0057595], [-72.0978693, 45.0057477], [-72.09787, 45.005726], [-72.0978496, 45.005713], [-72.0978191, 45.0057137], [-72.0977798, 45.00569], [-72.0977783, 45.0056835], [-72.0977661, 45.0056772], [-72.0977538, 45.0056709], [-72.0977421, 45.005672], [-72.0976748, 45.0056387], [-72.0976376, 45.0056204], [-72.0975868, 45.0056717], [-72.0974717, 45.0057882], [-72.097639, 45.0058709], [-72.0976234, 45.0058867], [-72.0975959, 45.0058878], [-72.097562, 45.0059214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001900000045d5af743e0652c05bac4d08c2804640516628933f0652c05b1cdf28c3804640d3551575410652c092f9916cbf8046402ccc8cc8410652c0b6cf74c0bf8046402be0f9a0420652c00aa6f512be804640dea1725d420652c0f20703cfbd804640d221cbdd420652c03487ffcfbc804640d294f837430652c0171230babc80464013b2987d430652c07cc33357bc8046409c508880430652c0535e2ba1bb8046404ffbf72a430652c0be141e34bb80464025db0aab420652c0d051fd39bb80464067cd3406420652c006f52d73ba8046408b30eaff410652c03c50a73cba804640148abecc410652c09b2ace07ba804640d3832799410652c0fa04f5d2b980464050bc1468410652c05f402fdcb98046402ce9cd4d400652c0c50bd8c4b880464009b7c6b13f0652c06018552bb88046405da1b4dc3e0652c0a101abd9b980464046f2f0f93c0652c0f2d9f0aabd8046401bf4a5b73f0652c0c1bfad60c0804640c29437763f0652c09dfd37e5c080464051aedf023f0652c0033972eec080464045d5af743e0652c05bac4d08c2804640",-72.09772754583334,45.005764329166674)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def Pt(u,v,h):
        x,y=s.T(u,v); return [x,h,-y]
    # cut-granite first story (trim) on all elevations, yellow brick above
    s.walls(-9,14,-14.5,5,0,4.4,mat="trim"); s.walls(-9,14,-14.5,5,4.4,9.5)
    # roof hipped on the south facade, gabled at the rear (v=5): ridge along
    # v at u=2.5, south hip fan to the ridge end, rear gable triangle
    s.B.roof_quad("roof",(s.T(-9.3,-14.8),9.5),(s.T(-9.3,5.3),9.5),(s.T(2.5,5.3),13.2),(s.T(2.5,-8),13.2))
    s.B.roof_quad("roof",(s.T(14.3,5.3),9.5),(s.T(14.3,-14.8),9.5),(s.T(2.5,-8),13.2),(s.T(2.5,5.3),13.2))
    s.B.g.triangle("roof",Pt(-9.3,-14.8,9.5),Pt(14.3,-14.8,9.5),Pt(2.5,-8,13.2))
    s.B.g.triangle("wall",Pt(-9,5,9.5),Pt(14,5,9.5),Pt(2.5,5,13.2))
    W(((-9,5),(14,5)),(0.5,),1.3,10.0,12.2,"arch")  # rear gable Palladian centre light
    # SW tower: granite base, brick upper, octagonal cone + finial
    s.cyl(-7.6,-13.2,3.12,0,4.4,mat="trim",seg=8); s.cyl(-7.6,-13.2,3.1,4.4,12.3,mat="wall",seg=8)
    s.cone(-7.6,-13.2,3.5,12.3,17.5,seg=8); s.cyl(-7.6,-13.2,0.14,17.5,18.4,mat="trim",seg=8)
    # east opera-house wing, granite first story likewise
    s.walls(14,20,-6,5,0,4.4,mat="trim"); s.walls(14,20,-6,5,4.4,8.6)
    s.roof_hip(14,20,-6,5,8.6,11.6,inset=3.4)
    # south facade openings (5 bays/floor, as judged correct)
    for u in (-3,1,5,9,12):
        W(((-9,-14.5),(14,-14.5)),((u+9)/23,),1.15,1.2,3.9); W(((-9,-14.5),(14,-14.5)),((u+9)/23,),1.15,5.4,8.6)
    # west facade: seven bays, central three in the projecting pavilion
    s.walls(-11,-9,-7.6,-1.9,0,4.4,mat="trim",sides="NSW")
    s.walls(-11,-9,-7.6,-1.9,4.4,9.5,sides="NSW")
    s.roof_gable(-11.2,-8.8,-7.9,-1.6,9.5,11.9,axis="u",over=0.15)  # pedimented gable
    s.win(((-11.2,-7.9),(-11.2,-1.6)),0.5,1.0,10.0,11.0,"disc")  # pediment round window
    for v in (-12.55,-9.95,0.45,3.05):
        W(((-9,-14.5),(-9,5)),((v+14.5)/19.5,),1.15,1.2,3.9); W(((-9,-14.5),(-9,5)),((v+14.5)/19.5,),1.15,5.4,8.6)
    for v in (-6.7,-4.75,-2.8):
        W(((-11,-7.6),(-11,-1.9)),((v+7.6)/5.7,),1.1,1.2,3.9); W(((-11,-7.6),(-11,-1.9)),((v+7.6)/5.7,),1.1,5.4,8.6)
    # second-story porch on the pavilion: deck, four turned granite columns,
    # balustrade, entablature under the pediment
    s.box(-12.3,-11,-7.6,-1.9,4.65,4.95,mat="trim")
    for v in (-7.1,-5.55,-3.95,-2.4): s.column(-11.95,v,4.95,8.35,r=0.19,mat="trim")
    s.rail(((-12.25,-7.6),(-12.25,-1.9)),4.95,5.85,n=10)
    s.box(-12.45,-10.9,-7.85,-1.65,8.35,8.85,mat="trim")
    # tower: three windows per story (12/1 lower, round-arch third story)
    for h0 in (1.2,5.4,9.4):
        for tt in (0.2,0.5,0.8):
            W(((-10.4,-15.75),(-4.8,-15.75)),(tt,),0.95,h0,h0+2.5,"arch" if h0>9 else "rect")
    # open granite porches: piers + entablature + balustrade, not solid boxes
    for u in (0.25,4.75): s.box(u-0.3,u+0.3,-16.3,-15.7,0,4.2,mat="trim")
    s.box(-0.2,5.2,-16.5,-14.5,4.2,4.65,mat="trim")  # library entablature (lettering band)
    s.win(((0,-14.5),(5,-14.5)),0.5,1.9,0.3,3.8,"arch")
    s.rail(((0,-16.3),(5,-16.3)),4.65,5.55,n=8)
    s.steps(((0,-16.3),(5,-16.3)),0.5,w=3.0,top=0.5,n=3)
    for u in (14.75,17.75): s.box(u-0.28,u+0.28,-8.2,-7.65,0,4.0,mat="trim")
    s.box(14.3,18.2,-8.4,-6,4.0,4.4,mat="trim")  # opera-house entablature
    s.win(((14.5,-6),(18,-6)),0.5,1.8,0.3,3.5,"door")
    s.box(15.2,17.8,-8.0,-6,4.4,7.6,mat="wall")  # bay above opera porch
    for tt in (0.22,0.5,0.78): W(((15.2,-8.0),(17.8,-8.0)),(tt,),0.65,4.9,7.1)
    for u in (16,19): W(((14,-6),(20,-6)),((u-14)/6,),1.1,1.2,3.8)
    # bay dormer in axis with centre porch: three round-arch windows
    s.walls(0.7,4.3,-14.9,-12.7,8.7,11.5,sides="EWS")
    s.roof_gable(0.7,4.3,-14.9,-12.7,11.5,12.7,axis="v",over=0.15)
    for tt in (0.22,0.5,0.78): W(((0.7,-14.9),(4.3,-14.9)),(tt,),0.8,9.2,11.2,"arch")
    s.band(-9,14,-14.5,5,8.95,9.5,mat="trim",off=0.13)  # denticulated cornice band
    s.band(-9,14,-14.5,5,4.4,4.85,mat="trim",off=0.1)
    s.chimney(9,0,11.4,14.0,w=0.9,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m, tower cone to 17.5m from 2.5-story + 3-story tower photos; Overture height 16.5m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
