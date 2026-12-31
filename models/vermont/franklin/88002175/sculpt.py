#!/usr/bin/env python3
"""Richwood Estate (88002175), St. Albans, Franklin County, VT.
Evidence: 1871 French Second Empire house, two stories, Isle La Motte redstone foundation/first floor, limestone quoins/surrounds, purple slate mansard/hip roof (Section 7).
Evidence: Central 3x3-bay block, two-story entrance pavilion, shed dormers, fishscale/diamond slate, brick chimneys.
Evidence: Porte-cochere SW, south pavilion, NE kitchen wing; carriage barn separate NE. Photos confirm stone/mansard house.
Match: confident: footprint 3.0m, complex house plan. Chosen 7a7c566b-2cb5-4139-9fa7-81cca4642e25 score 37.0 dist 3.0m.
Footprint problem: merged house/pavilions/kitchen wing; carriage barn not in footprint/not modelled, mansard approximated by steep hip + dormers
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -87.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="88002175"; NAME='Richwood Estate'; GERS="7a7c566b-2cb5-4139-9fa7-81cca4642e25"
ANG=-87.6; EAVE=6.4; TOTAL=12.05
WALL=[0.56, 0.34, 0.28]; ROOF=[0.4, 0.32, 0.47]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="ashlar"
ANCHOR=(-73.09634787058823, 44.863271747058825)
FOOTPRINTS=[
 {'gersId': '7a7c566b-2cb5-4139-9fa7-81cca4642e25', 'version': 1, 'outline': [[-73.096353, 44.8632097], [-73.0962645, 44.8632147], [-73.0962707, 44.8632358], [-73.0962314, 44.8632371], [-73.0962384, 44.8633561], [-73.0962114, 44.8633571], [-73.0962154, 44.8634091], [-73.0963574, 44.8634041], [-73.0963554, 44.8633801], [-73.0964594, 44.8633761], [-73.0964548, 44.8633008], [-73.0964521, 44.863257], [-73.0964504, 44.8632301], [-73.0964415, 44.8632303], [-73.0964218, 44.8631373], [-73.0963965, 44.8631375], [-73.0963397, 44.8631468], [-73.096353, 44.8632097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000200000012000000c6f7c5a52a4652c0848bcba77d6e464003d19332294652c096f6bcd17d6e46400904954c294652c042debc827e6e46404af6bea7284652c0d198a48d7e6e4640a4271bc5284652c0ab26e373826e46402720dc53284652c07ca2467c826e4640c817a364284652c0cec87b30846e4640916e3ab82a4652c0bc5d8a06846e4640c0f2d6af2a4652c034c2363d836e464013190c642c4652c0f3d2a81b836e4640b4e2c0502c4652c0294effa3806e46405ac86d452c4652c0838593347f6e4640e96b4c3e2c4652c01f36ec527e6e46408a1ef8182c4652c048b599547e6e4640c66757c62b4652c097ba75487b6e4640babc395c2b4652c0c139234a7b6e46409d33fd6d2a4652c0d3d226987b6e4640c6f7c5a52a4652c0848bcba77d6e464004000000eafe56572a4652c0e9ac60657e6e4640c0aa1f402b4652c02b6edc627e6e4640eafe56572a4652c0a2e6f5717e6e4640eafe56572a4652c0e9ac60657e6e4640",-73.09634787058823,44.863271747058825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def QUOINS(u,v,h1):
        h=0.35
        while h<h1:
            s.box(u-0.28,u+0.28,v-0.28,v+0.28,h,min(h+0.42,h1),mat="trim"); h+=0.84
    # stage-5: flared mansard + hip above, entrance pavilion centred, porte-cochere
    s.walls(-14.7,4.3,-8.3,11.2,0,6.4,mat="wall")
    s.roof_hip(-14.85,4.45,-8.45,11.35,6.4,8.75,1.65)  # flared purple-slate mansard
    s.roof_hip(-13.35,2.95,-6.95,9.85,8.75,10.75,3.1)  # hip roof above the mansard
    s.walls(4.3,14.7,-6.5,0.1,0,5.8,mat="wall")
    s.roof_hip(4.15,14.85,-6.65,0.25,5.8,7.85,1.5); s.roof_hip(5.65,13.35,-5.15,-1.25,7.85,9.35,2.2)
    front=((-14.7,-8.3),(4.3,-8.3)); rear=((4.3,11.2),(-14.7,11.2))
    for seg in [front,rear]:
        W(seg,[0.16,0.84],1.2,1.0,3.7,kind="arch"); W(seg,[0.16,0.5,0.84],1.15,4.55,6.15,kind="arch")
    for seg in [((-14.7,11.2),(-14.7,-8.3)),((4.3,-8.3),(4.3,11.2))]:
        W(seg,[0.16,0.5,0.84],1.2,1.0,3.7,kind="arch"); W(seg,[0.16,0.5,0.84],1.15,4.55,6.15,kind="arch")
    for u,v in [(-14.7,-8.3),(4.3,-8.3),(-14.7,11.2),(4.3,11.2)]: QUOINS(u,v,6.4)  # limestone quoins
    s.band(-14.7,4.3,-8.3,11.2,3.85,4.25,mat="trim",off=0.12)  # limestone band
    # two-story entrance pavilion centred on the facade
    s.walls(-7.35,-3.05,-10.35,-8.2,0,7.35,mat="wall"); s.roof_hip(-7.5,-2.9,-10.5,-8.05,7.35,8.95,1.15)
    pav=((-7.35,-10.35),(-3.05,-10.35))
    s.win(pav,0.5,1.85,0.25,3.65,"door"); W(pav,[0.5],1.35,4.5,6.9,kind="arch")
    s.steps(pav,0.5,w=3.4,top=0.55,n=3)
    # shed dormers: pavilion face + outer bays, front and rear
    for u in (-11.7,1.3): s.dormer(u,-7.85,"S",6.75,w=1.45,h=1.75,depth=1.55)
    for u in (-11.7,-5.2,1.3): s.dormer(u,10.75,"N",6.75,w=1.45,h=1.75,depth=1.55)
    s.dormer(-5.2,-9.9,"S",7.55,w=1.35,h=1.55,depth=1.35)
    # porte-cochere on the south wing
    s.box(5.2,13.8,-9.9,-6.4,3.55,3.9,mat="roof"); s.box(5.2,13.8,-9.95,-9.65,3.3,3.92,mat="trim")
    for u in (5.7,8.5,11.3,13.3): s.column(u,-9.55,0,3.55,r=0.17)
    W(((4.3,-6.5),(14.7,-6.5)),[0.22,0.78],1.15,1.0,3.4,kind="arch")
    W(((14.7,0.1),(4.3,0.1)),[0.25,0.75],1.15,1.0,3.4,kind="arch")
    W(((14.7,-6.5),(14.7,0.1)),[0.5],1.15,1.0,3.4,kind="arch")
    for u in (-10.5,0.0): s.chimney(u,1.45,10.15,12.05,w=0.95,mat="roof")  # brick chimneys, corbelled caps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 10.6m; Overture height 11.2m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
