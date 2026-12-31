#!/usr/bin/env python3
"""West Berkshire School (93001174), Berkshire, Franklin County, VT.
Evidence: c.1820 two-story post-and-beam clapboard school, stone foundation, sheet-metal gable roof, open bell tower, stove pipe chimney (Section 7).
Evidence: Main block 25x35ft, front gable north, central door/sidelights in enclosed entry, two 2/2 windows above, attic vent.
Evidence: East banks of seven/eight sash, west enclosed stair, south banks of four; photos confirm school/bell tower/window banks.
Match: confident: point-in footprint. Chosen b91741af-aa04-4f73-9843-c9587ff9998f score 90.0 dist 0.0m.
Footprint problem: rectangle excludes entry/stair projections; modelled at edges
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 47.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="93001174"; NAME='West Berkshire School'; GERS="b91741af-aa04-4f73-9843-c9587ff9998f"
ANG=47.0; EAVE=6.2; TOTAL=12.85
WALL=[0.84, 0.8, 0.72]; ROOF=[0.58, 0.6, 0.62]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.80958712500001, 44.986335525)
FOOTPRINTS=[
 {'gersId': 'b91741af-aa04-4f73-9843-c9587ff9998f', 'version': 1, 'outline': [[-72.8096021, 44.9862659], [-72.8094904, 44.9863512], [-72.8095721, 44.9864051], [-72.8096839, 44.9863199], [-72.8096021, 44.9862659]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078915385d03352c07bd404f63d7e4640439bd2b0ce3352c0682f91c1407e464042507f07d03352c0c68db685427e464041a66bdcd13352c06ef200bb3f7e464078915385d03352c07bd404f63d7e4640",-72.80958712500001,44.986335525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage-5: open bell tower, regular 7/8-sash banks, enclosed entry/stair
    s.walls(-6.5,6.5,-4.4,4.4,0,6.2,mat="wall"); s.roof_gable(-6.5,6.5,-4.4,4.4,6.2,9.4,axis="v",over=0.45)
    s.box(-6.7,6.7,-4.6,4.6,0,0.55,mat="roof")  # stone foundation
    east=((-6.5,-4.4),(6.5,-4.4)); west=((6.5,4.4),(-6.5,4.4))
    W(east,[0.09,0.23,0.37,0.5,0.63,0.77,0.91],0.88,1.05,3.25)  # bank of seven sash
    W(east,[0.09,0.23,0.37,0.5,0.63,0.77,0.91],0.88,3.95,6.0)
    W(west,[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],0.82,1.05,3.25)  # bank of eight sash
    W(west,[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],0.82,3.95,6.0)
    front=((-6.5,-4.4),(-6.5,4.4))
    W(front,[0.28,0.72],1.05,3.95,6.0); s.win(front,0.5,0.95,6.9,8.15,"disc")  # attic vent
    W(((6.5,-4.4),(6.5,4.4)),[0.25,0.5,0.75],1.0,1.05,3.25); W(((6.5,-4.4),(6.5,4.4)),[0.25,0.5,0.75],1.0,3.95,6.0)
    # enclosed entry with sidelights
    s.walls(-8.15,-6.4,-1.55,1.55,0,3.45,mat="trim"); s.roof_gable(-8.15,-6.4,-1.55,1.55,3.45,4.65,axis="u",over=0.15)
    efront=((-8.15,-1.55),(-8.15,1.55))
    s.win(efront,0.5,1.2,0.25,3.0,"door"); W(efront,[0.14,0.86],0.4,0.8,2.8)
    # west enclosed stair
    s.walls(2.2,5.6,4.4,5.9,0,4.6,mat="trim"); s.roof_shed_v(2.2,5.6,4.4,5.9,5.35,4.6)
    W(((2.2,5.9),(5.6,5.9)),[0.3,0.7],0.85,1.2,3.1)
    # open bell tower on the ridge near the front gable
    for u,v in [(-5.55,-0.95),(-5.55,0.95),(-3.85,-0.95),(-3.85,0.95)]:
        s.column(u,v,8.05,10.75,r=0.1)
    s.box(-5.05,-4.35,-0.35,0.35,9.55,10.25,mat="accent")  # bell
    s.rail(((-5.55,-0.95),(-3.85,-0.95)),8.35,9.15,n=6); s.rail(((-5.55,0.95),(-3.85,0.95)),8.35,9.15,n=6)
    s.box(-5.85,-3.55,-1.25,1.25,10.65,10.95,mat="trim")
    s.pyramid(-4.7,0,1.45,1.45,10.95,12.35); s.cyl(-4.7,0,0.07,12.25,12.85,mat="trim",seg=8)
    s.band(-6.5,6.5,-4.4,4.4,5.85,6.2,mat="trim",off=0.1)
    s.cyl(4.6,0,0.2,8.55,10.25,mat="roof",seg=8)  # stove pipe
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.4m/bell tower 11.8m; Overture height 8.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
