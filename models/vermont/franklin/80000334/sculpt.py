#!/usr/bin/env python3
"""L'Ecole Saintes-Anges (80000334), St. Albans, Franklin County, VT.
Evidence: 1899 Holy Angels Convent, imposing brick Romanesque Revival, three-story rectangular main block, polygonal corner towers, two-story rear ell T-plan (old-form Section 7).
Evidence: Five-bay Lake Street facade, east belltower with iron crest/louvres, recessed round-arch entrance, granite keystones/sills.
Evidence: Segmental lower windows, round-arch third story, hipped wall dormers; photos confirm large brick convent/towers.
Match: reassigned within candidates: 471f4528 height/plan chosen; small e89 and merged dc1 complex rejected. Chosen 471f4528-7a2b-46d3-b591-15fbf60f05ac score 29.3 dist 10.7m.
Footprint problem: duplicate/undersize: chosen footprint is main block only, rear ell and full T-plan not captured
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 85.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="80000334"; NAME="L'Ecole Saintes-Anges"; GERS="471f4528-7a2b-46d3-b591-15fbf60f05ac"
ANG=85.0; EAVE=10.2; TOTAL=16.35
WALL=[0.52, 0.27, 0.2]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.09419846818182, 44.81145296818182)
FOOTPRINTS=[
 {'gersId': '471f4528-7a2b-46d3-b591-15fbf60f05ac', 'version': 1, 'outline': [[-73.0941223, 44.8115161], [-73.0941191, 44.8115424], [-73.0941184, 44.8115481], [-73.0941192, 44.8115481], [-73.0942074, 44.8115531], [-73.09421, 44.8115304], [-73.0942114, 44.8115181], [-73.0942478, 44.8115202], [-73.0942954, 44.8115231], [-73.0943075, 44.8114236], [-73.0943108, 44.8113963], [-73.0943134, 44.8113751], [-73.0943076, 44.8113747], [-73.0942691, 44.8113725], [-73.0942219, 44.8113698], [-73.094178, 44.8113672], [-73.0941404, 44.8113651], [-73.0941401, 44.811368], [-73.0941372, 44.8113918], [-73.0941331, 44.8114261], [-73.0941301, 44.8114512], [-73.0941261, 44.8114843], [-73.0941223, 44.8115161]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000c1148a19064652c0b7d672c2df674640741b1e0c064652c09fa8119fe0674640eb7c2e09064652c0c350e2cee06746403e7b890c064652c0c350e2cee0674640a382797e074652c0d4bbd3f8e0674640323d6189074652c0dbda673ae0674640447a408f074652c058ce39d3df67464014aeec27084652c08d85d7e4df67464072ca92ef084652c06a392bfddf6746401f115322094652c0ee9980badc674640376a2a30094652c0364c7ed5db674640c624123b094652c0f5a4a723db674640e970be22094652c0a2a64c20db6746407f614381084652c0d72fd80ddb67464049c44abb074652c025fb31f7da6746402c802903074652c0078662e1da674640dfce7465064652c0d2cec4cfda67464080af3264064652c0ae8218e8da67464092d50858064652c00d9fbeafdb674640267ed646064652c0774f79cfdc6746406e44413a064652c0652607a2dd674640cd4c7a29064652c0d5dbb0b7de674640c1148a19064652c0b7d672c2df674640",-73.09419846818182,44.81145296818182)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def LOUVER(seg,t,w,h0,h1):
        P(seg,t,w,h0,h1,mat="accent",off=0.1)
        for i in range(5):
            hh=h0+(h1-h0)*(i+0.5)/5; P(seg,t,w*0.92,hh-0.045,hh+0.045,mat="trim",off=0.13)
    # stage-5: fat corner towers, belltower crest, five-bay Romanesque facade, rear ell
    s.walls(-9.4,11.0,-5.4,8.3,0,10.2,mat="wall"); s.roof_hip(-9.4,11.0,-5.4,8.3,10.2,13.3,4.4)
    s.box(-9.6,11.2,-5.6,8.5,0,0.6,mat="trim")  # granite foundation
    front=((-9.4,-5.4),(11.0,-5.4)); rear=((11.0,8.3),(-9.4,8.3))
    for seg in [front,rear]:
        W(seg,[0.1,0.3,0.7,0.9],1.25,1.05,3.55,kind="arch")
        W(seg,[0.1,0.3,0.5,0.7,0.9],1.25,4.5,7.0,kind="arch")
        W(seg,[0.1,0.3,0.5,0.7,0.9],1.25,7.95,9.95,kind="arch")
    for seg in [((-9.4,8.3),(-9.4,-5.4)),((11.0,-5.4),(11.0,8.3))]:
        W(seg,[0.22,0.5,0.78],1.2,1.05,3.55,kind="arch"); W(seg,[0.22,0.5,0.78],1.2,4.5,7.0,kind="arch")
        W(seg,[0.22,0.5,0.78],1.2,7.95,9.95,kind="arch")
    for h in (3.85,7.3,9.7): s.band(-9.4,11.0,-5.4,8.3,h,h+0.34,mat="trim",off=0.1)
    P(front,0.5,3.2,0.1,4.5,mat="accent",off=0.07)  # recessed round-arch entrance
    s.win(front,0.5,2.15,0.25,4.15,"arch"); s.steps(front,0.5,w=3.4,top=0.6,n=3)
    for u in (-8.55,10.15):  # polygonal corner towers, full height
        s.cyl(u,-4.55,2.05,0,11.75,mat="wall",seg=8); s.cone(u,-4.55,2.38,11.75,15.15,seg=8)
        s.band(u-1.95,u+1.95,-6.5,-2.6,10.95,11.35,mat="trim",off=0.1)
        for h0,h1 in [(1.2,3.5),(4.6,6.9),(8.0,10.2)]:
            W(((u-0.85,-6.45),(u+0.85,-6.45)),[0.5],1.05,h0,h1,kind="arch")
    # east belltower crest + louvres on the east tower
    LOUVER(((9.3,-6.45),(11.0,-6.45)),0.5,1.05,8.0,10.2)
    s.cyl(10.15,-4.55,0.1,15.0,16.05,mat="trim",seg=8); s.cone(10.15,-4.55,0.42,15.55,16.35,seg=8)
    for u in (-4.6,0.8,6.2): s.dormer(u,-4.35,"S",10.55,w=1.55,h=1.65,depth=1.55)  # hipped wall dormers
    # two-story rear ell (T-plan), beyond the main-block footprint as documented
    s.walls(-3.2,5.2,8.3,12.6,0,7.4,mat="wall"); s.roof_hip(-3.2,5.2,8.3,12.6,7.4,9.9,2.0)
    W(((-3.2,12.6),(5.2,12.6)),[0.2,0.5,0.8],1.15,1.05,3.4,kind="arch")
    W(((-3.2,12.6),(5.2,12.6)),[0.2,0.5,0.8],1.15,4.4,6.8,kind="arch")
    W(((5.2,8.3),(5.2,12.6)),[0.5],1.15,1.05,3.4,kind="arch"); W(((-3.2,12.6),(-3.2,8.3)),[0.5],1.15,4.4,6.8,kind="arch")
    s.chimney(3.6,3.2,12.1,14.1,w=0.9,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2m/ridge 13.4m/towers 16.0m; Overture height 9.7m eave scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
