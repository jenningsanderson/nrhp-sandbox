#!/usr/bin/env python3
"""Warner Home (88002034), St. Albans, Franklin County, VT.
Evidence: Warner Home west facade in three sections: central three bays with monumental portico/fluted Scamozzi columns, flanking four-bay segments with Colonial Revival porches (Section 7).
Evidence: Recessed entry behind three buttressed brick arches, triple windows, 9/1 sash with segmental brick arches.
Evidence: North/south six-bay elevations, east eleven-bay rear; photo shows large brick institutional block with portico/porches.
Match: confident: footprint 2.2m, long institutional rectangle. Chosen 68b77fea-0425-4964-8d50-7d9bf045b54c score 37.8 dist 2.2m.
Footprint problem: simplified rectangle; portico/porches modelled as projections, roof form from photo
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 84.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="88002034"; NAME='Warner Home'; GERS="68b77fea-0425-4964-8d50-7d9bf045b54c"
ANG=84.7; EAVE=10.0; TOTAL=13.55
WALL=[0.52, 0.27, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.07640883571428, 44.81943367857143)
FOOTPRINTS=[
 {'gersId': '68b77fea-0425-4964-8d50-7d9bf045b54c', 'version': 1, 'outline': [[-73.0763854, 44.8193301], [-73.076385, 44.8193334], [-73.0763829, 44.8193498], [-73.0763793, 44.8193771], [-73.0763765, 44.8193984], [-73.0763723, 44.8194314], [-73.0763702, 44.8194471], [-73.0763652, 44.8194857], [-73.0763646, 44.8194902], [-73.0763544, 44.8195691], [-73.0764824, 44.8195771], [-73.0764832, 44.819571], [-73.0765089, 44.819373], [-73.0765134, 44.8193381], [-73.0763854, 44.8193301]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000015b9967fe34452c0701008cfdf684640eb39e97de34452c09fc2b6eadf684640505e1a75e34452c0f87d4974e0684640d9e50066e34452c0b0cb4b59e1684640b56b425ae34452c08632f90be268464080b4a448e34452c06228cc20e3684640e5d8d53fe34452c0a9a67fa4e36846405c23dd2ae34452c014854ce8e46846409ee45828e34452c03d320c0ee5684640f7b990fde24452c0f5a7e8a3e76846400eae6f16e54452c0778604e7e768464061acca19e54452c001e0d8b3e768464096d69585e54452c0da1ce736e16846402bad7598e54452c0f3ee2312e068464015b9967fe34452c0701008cfdf684640",-73.07640883571428,44.81943367857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage-5: monumental Scamozzi portico, porches, hip roof + dormers + chimneys
    s.walls(-11.3,15.3,-2.9,7.2,0,10.0,mat="wall"); s.roof_hip(-11.3,15.3,-2.9,7.2,10.0,12.85,4.6)
    s.box(-11.5,15.5,-3.1,7.4,0,0.7,mat="trim")  # stone foundation
    front=((-11.3,-2.9),(15.3,-2.9)); rear=((15.3,7.2),(-11.3,7.2))
    bays=[0.045,0.136,0.227,0.318,0.682,0.773,0.864,0.955]
    for seg,ts in [(front,bays),(rear,[0.045,0.136,0.227,0.318,0.409,0.5,0.591,0.682,0.773,0.864,0.955])]:
        W(seg,ts,1.1,1.05,3.45,kind="arch"); W(seg,ts,1.1,4.35,6.8,kind="arch"); W(seg,ts,1.1,7.65,9.7,kind="arch")
    for seg in [((-11.3,7.2),(-11.3,-2.9)),((15.3,-2.9),(15.3,7.2))]:
        W(seg,[0.1,0.27,0.43,0.6,0.77,0.93],1.05,1.05,3.45,kind="arch")
        W(seg,[0.1,0.27,0.43,0.6,0.77,0.93],1.05,4.35,6.8,kind="arch")
        W(seg,[0.1,0.27,0.43,0.6,0.77,0.93],1.05,7.65,9.7,kind="arch")
    # recessed entry behind three buttressed brick arches, under the portico
    for t in (0.409,0.5,0.591): s.win(front,t,1.85,0.25,3.9,"arch")
    W(front,[0.409,0.5,0.591],1.15,4.35,6.8,kind="arch"); W(front,[0.409,0.5,0.591],1.15,7.65,9.7,kind="arch")
    # monumental portico: fluted Scamozzi columns, entablature, pediment
    s.box(-0.4,8.4,-6.9,-2.8,8.55,9.15,mat="trim")
    s.roof_gable(-0.4,8.4,-6.9,-2.8,9.15,11.05,axis="v",over=0.2,gable="trim")
    for u in (0.1,2.1,4.1,6.1,7.9): s.column(u,-6.55,0,8.55,r=0.27)
    s.box(-0.4,8.4,-7.0,-2.8,0,0.4,mat="trim"); s.steps(((-0.4,-6.9),(8.4,-6.9)),0.5,w=6.0,top=0.4,n=3)
    # Colonial Revival porches flanking, with decks, columns, hip roofs, rails
    for a,b in [(-10.6,-1.6),(9.6,14.6)]:
        s.box(a,b,-5.6,-2.8,0,0.35,mat="trim"); s.roof_hip(a,b,-5.6,-2.8,3.55,4.65,1.15)
        s.box(a,b,-5.65,-2.8,3.25,3.58,mat="trim")
        for u in (a+0.45,(a+b)/2,b-0.45): s.column(u,-5.3,0.35,3.25,r=0.14)
        s.rail(((a,-5.45),(b,-5.45)),0.4,1.25,n=12)
    for u in (-7.5,0.5,8.5): s.dormer(u,-2.35,"S",10.35,w=1.45,h=1.7,depth=1.6)  # hip-roofed dormers, west slope
    for u in (-7.5,0.5,8.5): s.dormer(u,6.65,"N",10.35,w=1.45,h=1.7,depth=1.6)
    for u in (-10.2,14.2): s.chimney(u,2.15,11.15,13.55,w=1.15,mat="wall")  # large brick chimneys on the hips
    s.band(-11.3,15.3,-2.9,7.2,9.5,10.0,mat="trim",off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m/flat 10.6m three stories; Overture height 8.2m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
