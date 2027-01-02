#!/usr/bin/env python3
"""Doughton, Robert L., House (79001656), NC 18, Laurel Springs.
Evidence: 1899 two-story frame late Queen Anne farmhouse, plain white weatherboard, cinderblock foundation; large frame box under steeply pitched hip roof with two-story one-bay gable-roof projection from left side of each elevation (pinwheel plan), shingled gable tympana, wide frieze board, curvilinear sawn/turned eave brackets returning on projection gables; hip-roof porch across front (east) and halfway along south, plain square posts, shallow gable over entrance bay with V-pattern sawn boards, flagstone porch floor; 2/2 sash plain surrounds except large picture windows flanking front entrance, four-panel front door with sidelights, small 6/1 window in front gable, diamond louvred vents other gables, gable dormer double 6/1 centered on front roof; one-story kitchen NW rear + narrow two-story hip-roof rear addition. NPS PDFs not digitized; NARA nomination PDF Section 7 read.
MATCH: score 45.0, dist 8.0 m, name 'Doughton Hall Bed & Breakfast' (name-sim 0.52), area 334.2 m2 irregular pinwheel outline; margin 45 over neighbour 85 m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -65.3deg, W=17.0m D=14.0m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="79001656"; NAME='Doughton, Robert L., House'; GERS="f9f227c9-7210-444e-afdf-1900dd9bf603"
ANG=-65.3; EAVE=6.3; TOTAL=10.2; W=17.0; D=14.0
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.62, 0.58, 0.52, 1]; TEXTURE="wood"
ANCHOR=(-81.26526895,36.41062921)
FOOTPRINTS=[
 {'gersId': 'f9f227c9-7210-444e-afdf-1900dd9bf603', 'version': 3, 'outline': [[-81.265162, 36.4106669], [-81.2651975, 36.4107293], [-81.2653316, 36.41068], [-81.2653641, 36.4107373], [-81.2654262, 36.4107144], [-81.2653481, 36.4105767], [-81.2653042, 36.4105929], [-81.2652616, 36.4105177], [-81.2652102, 36.4105366], [-81.265227, 36.4105662], [-81.265126, 36.4106033], [-81.265162, 36.4106669]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c0000001689096af85054c05d86a4bb90344240c85eeffef85054c0268117c7923442401a266431fb5054c0868f88299134424014c2b4b9fb5054c0a95f330a9334424019202cbefc5054c086ff194a9234424091e39876fb5054c0f37ffdc68d344240749f77befa5054c022bce24e8e3442409e38ca0bfa5054c0eef60fd88b34424033e43334f95054c0d0679b768c34424009c1aa7af95054c0e7ebe86e8d3442406fd40ad3f75054c0999020a68e3442401689096af85054c05d86a4bb90344240",-81.26526895,36.41062921)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s = UVSculptor(PTS, T, _th)
    # Massing contained in the footprint plan (u[-14.4,11.5] x v[-8.9,10.4];
    # front east at +v, south at +u): main box inset from the front/south
    # edges by the wrap porch, gabled projections front and south, narrow
    # two-story rear addition and one-story NW kitchen behind. No chimneys:
    # none is cited in the nomination extract (stage-3 pair removed).
    s.walls(-7.4, 5.4, -2.8, 7.6, 0, 6.3)
    s.roof_hip(-7.4, 5.4, -2.8, 7.6, 6.3, 10.0, 4.6, over=0.4)
    s.walls(-7.4, -2.8, 7.6, 10.4, 0, 6.3)          # front one-bay projection
    s.roof_gable(-7.4, -2.8, 7.6, 10.4, 6.3, 8.4, axis='v', over=0.35)
    s.walls(5.4, 11.5, -4.6, 0.5, 0, 6.3)           # south one-bay projection
    s.roof_gable(5.4, 11.5, -4.6, 0.5, 6.3, 8.4, axis='u', over=0.35)
    s.walls(-7.4, 0.5, -8.9, -2.8, 0, 5.9)          # narrow 2-story rear addition
    s.roof_hip(-7.4, 0.5, -8.9, -2.8, 5.9, 8.2, 2.6, over=0.35)
    s.walls(-14.4, -7.4, -8.9, -2.8, 0, 3.4)        # one-story NW kitchen
    s.roof_gable(-14.4, -7.4, -8.9, -2.8, 3.4, 5.0, axis='v', over=0.3)
    # Openings: picture windows flanking the front door, 2/2 sash elsewhere
    F = ((-2.8, 7.6), (5.4, 7.6))
    s.win(F, 0.18, 1.7, 1.0, 3.3); s.win(F, 0.82, 1.7, 1.0, 3.3)
    s.win(F, 0.5, 1.5, 0.3, 3.1, 'door')
    for t in (0.18, 0.5, 0.82):
        s.win(F, t, 1.05, 4.2, 6.0)
    PF = ((-7.4, 10.4), (-2.8, 10.4))
    s.win(PF, 0.5, 1.05, 1.1, 3.3); s.win(PF, 0.5, 1.05, 4.2, 6.0)
    s.win(PF, 0.5, 0.7, 6.9, 7.9)                   # front gable 6/1
    for seg, ts in ((((-7.4, 7.6), (-7.4, -2.8)), (0.25, 0.55, 0.85)),
                    (((5.4, 0.5), (5.4, 7.6)), (0.3, 0.7)),
                    (((0.5, -2.8), (5.4, -2.8)), (0.5,)),
                    (((11.5, -4.6), (11.5, 0.5)), (0.5,)),
                    (((5.4, 0.5), (11.5, 0.5)), (0.5,)),
                    (((11.5, -4.6), (5.4, -4.6)), (0.5,)),
                    (((0.5, -8.9), (-7.4, -8.9)), (0.3, 0.7))):
        for t in ts:
            s.win(seg, t, 1.0, 1.1, 3.3); s.win(seg, t, 1.0, 4.2, 6.0)
    s.win(((-14.4, -8.9), (-7.4, -8.9)), 0.5, 1.0, 1.1, 2.9)   # kitchen
    # Diamond louvred vents in the non-front gables (south projection, kitchen)
    s.win(((11.5, -4.6), (11.5, 0.5)), 0.5, 0.55, 7.0, 7.55, 'disc')
    s.win(((-14.4, -8.9), (-7.4, -8.9)), 0.5, 0.5, 3.9, 4.4, 'disc')
    # Hip-roof wrap porch across the front and halfway along the south side
    # (stopping at the south projection), plain square posts, flagstone deck.
    s.box(-2.8, 7.8, 7.6, 10.2, 0.15, 0.4, mat='accent')
    s.box(5.4, 7.8, 0.5, 7.6, 0.15, 0.4, mat='accent')
    s.roof_hip(-2.8, 7.8, 7.6, 10.2, 3.55, 4.35, 1.2, over=0.15)
    s.roof_hip(5.4, 7.8, 0.5, 7.6, 3.55, 4.2, 1.0, over=0.15)
    for u in (-2.4, 0.6, 3.6, 7.4):
        s.column(u, 9.9, 0.4, 3.55, 0.13, mat='trim')
    for v in (1.2, 4.0, 6.8):
        s.column(7.5, v, 0.4, 3.55, 0.13, mat='trim')
    # Shallow gable over the entrance bay (V-pattern boards not modelled)
    s.B.g.triangle('trim', P(T(0.2, 10.2), 3.55), P(T(2.6, 10.2), 3.55),
                   P(T(1.4, 10.2), 4.45))
    s.B.roof_quad('roof', (T(0.2, 10.2), 3.55), (T(1.4, 10.2), 4.45),
                  (T(1.4, 7.8), 4.45), (T(0.2, 7.8), 3.55))
    s.B.roof_quad('roof', (T(1.4, 10.2), 4.45), (T(2.6, 10.2), 3.55),
                  (T(2.6, 7.8), 3.55), (T(1.4, 7.8), 4.45))
    # Gable dormer with double 6/1 centred on the front roof slope
    s.dormer(1.4, 6.6, 'N', 6.9, w=2.4, h=1.5, depth=1.8)
    for t in (0.28, 0.72):
        s.win(((0.2, 6.6), (2.6, 6.6)), t, 0.55, 7.15, 8.25)
    # Wide frieze board + eave brackets on the main box
    s.band(-7.4, 5.4, -2.8, 7.6, 5.85, 6.3, mat='trim', off=0.08)
    s.brackets(F, 5.85, n=8)
    s.steps(((-2.8, 10.2), (7.8, 10.2)), 0.396, w=2.4, top=0.4, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 10.2m inferred from documented storey count and form; Overture height 5.932561874389648 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
