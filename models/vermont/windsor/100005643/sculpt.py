#!/usr/bin/env python3
"""Stockmayer, Walter and Sylvia, House (100005643), Norwich, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: Wikipedia/Seven Days 2026-12-30.
Evidence: 1961 Usonian Mid-Century Modern house by Allan Gelbin, single story, irregular roughly rectangular footprint, board-and-batten + metal-framed glass, concrete foundation.
Evidence: Flat membrane roof except central low-pitch glass gable skylight; south facade primarily glass with deep overhanging eave; open carport to right.
Match: confident (point-in-footprint, score 90). Chosen 469803a4-c5aa-4d6b-b1cf-710f199ef459 score 90.0 dist 0.0m.
Footprint problem: footprint merges house+carport; modelled as two flat blocks + glass gable, substitute sources, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 1.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100005643"; NAME='Stockmayer, Walter and Sylvia, House'; GERS="469803a4-c5aa-4d6b-b1cf-710f199ef459"
ANG=1.5; EAVE=3.2; TOTAL=3.6
WALL=[0.62, 0.52, 0.42]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.30539175714286, 43.72764878571429)
FOOTPRINTS=[
 {'gersId': '469803a4-c5aa-4d6b-b1cf-710f199ef459', 'version': 1, 'outline': [[-72.3053188, 43.727707], [-72.3055096, 43.7277034], [-72.3055076, 43.7276497], [-72.3055786, 43.7276484], [-72.3055765, 43.7275912], [-72.3055132, 43.7275925], [-72.3055128, 43.7275822], [-72.3053473, 43.7275853], [-72.3053477, 43.7275972], [-72.3052616, 43.7275988], [-72.3052634, 43.7276486], [-72.3052112, 43.7276495], [-72.3052154, 43.7277656], [-72.3053209, 43.7277636], [-72.3053188, 43.727707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000a736dd578a1352c0ff08c38025dd45404c2723788d1352c01118906225dd45407cabbf6f8d1352c0dc3818a023dd4540e1568b998e1352c04d7e309523dd4540467bbc908e1352c0bf6d5cb521dd4540c39f3c878d1352c04e2844c021dd45409a208f858d1352c06c13dd6921dd454000db66cf8a1352c07246de8321dd45402a5a14d18a1352c0a154b1e721dd4540602ef367891352c0ef4d1df521dd45409cea7f6f891352c077fddd9623dd4540de978e94881352c0b2b96a9e23dd4540134f2ca6881352c0b093556c27dd45404212ac608a1352c0109c8e5b27dd4540a736dd578a1352c0ff08c38025dd4540",-72.30539175714286,43.72764878571429)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-15.0,6.0,-7.1,6.3,0,3.2)
    s.box(-15.0,6.0,-7.1,6.3,3.2,3.6,mat='roof')
    s.walls(6.0,14.5,-5.8,4.0,0,3.0)
    s.box(6.0,14.5,-5.8,12.5,3.0,3.4,mat='roof')
    # stage-2 identity/openings
    W(((-15.0,-7.1),(6.0,-7.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.7,2.8)
    W(((6.0,6.3),(-15.0,6.3)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.7,2.8)
    W(((-15.0,6.3),(-15.0,-7.1)),[0.167, 0.5, 0.833],1.05,0.7,2.8)
    W(((6.0,-7.1),(6.0,6.3)),[0.167, 0.5, 0.833],1.05,0.7,2.8)
    W(((6.0,-5.8),(14.5,-5.8)),[0.167, 0.5, 0.833],1.05,0.7,2.7)
    W(((6.0,4.0),(6.0,-5.8)),[0.25, 0.75],1.05,0.7,2.7)
    W(((14.5,-5.8),(14.5,4.0)),[0.25, 0.75],1.05,0.7,2.7)
    s.win(((-15.0,-7.1),(6.0,-7.1)),0.5,1.25,0.25,2.85,'door')
    s.roof_gable(-6,2,-4,4,3.6,5.0,axis='u',over=0.2,mat='accent',gable='accent')
    s.box(-15.8,6.8,-8.3,-7.1,3.0,3.25,mat='roof')
    for u in (-14,-8,-2,4): s.column(u,-8.1,0,3.0,r=0.09)
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(((-15.0,-7.1),(6.0,-7.1)),t,2.6,0.4,2.9)
    # stage-3 materials/refinement
    s.band(-15.0,6.0,-7.1,6.3,2.9,3.2,mat='trim',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: open carport (roof on columns, no walls), glass skylight ribs,
    # board-and-batten front
    s.box(6.0,14.5,4.0,12.5,3.0,3.4,mat='roof')  # carport roof plane
    for u in (6.4,10.2,14.1):
        for v in (4.4,12.1): s.column(u,v,0,3.0,r=0.11,mat='roof')
    s.box(6.0,14.5,12.3,12.5,2.65,3.0,mat='roof')  # carport fascia
    for u in (-5,-3,-1,1):  # skylight glazing ribs over the glass gable
        s.box(u-0.07,u+0.07,-4.1,4.1,4.55,4.72,mat='roof')
    s.box(-6.1,2.1,-0.12,0.12,4.95,5.12,mat='roof')  # ridge rib
    u=-14.4
    while u<5.8:  # board-and-batten battens, south facade
        s.box(u-0.06,u+0.06,-7.2,-7.08,0,3.2,mat='roof'); u+=1.2
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m flat, glass gable 5.0m; Overture height 3.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
