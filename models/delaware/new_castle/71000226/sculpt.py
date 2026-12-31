#!/usr/bin/env python3
"""Fort Delaware on Pea Patch Island (71000226).
Evidence: NPS Text Sec.7 + Photos (aerial p.1, sally port, parade ground, officers quarters). Pentagon-shaped fort, solid granite walls 32ft (9.75m) high, 7-30ft thick, 30ft moat (not modelled), three gun tiers, two casemate tiers, two barracks facing parade ground (officers north, mess/kitchen west). MATCH: top candidate, name Fort Delaware, score 44.1, polygon-overlap 1.00, area 8356m2, dist 292.7m from NRHP point (island point, not anchor). Footprint outer ring is pentagon curtain; inner hole ring in WKB is partial/merged with barracks, so courtyard is hand-inset scaled pentagon and barracks blocks are approximate, flagged. Anchor = outer ring vertex-mean, unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000226"; NAME="Fort Delaware on Pea Patch Island"; GERS="955b60bd-3546-4beb-a670-18adb8fdb56f"
ANG=0; EAVE=9.8; TOTAL=10.6
WALL=[0.62, 0.6, 0.55, 1]; ROOF=[0.42, 0.4, 0.36, 1]; ACCENT=[0.14, 0.13, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-75.56731143448275, 39.58945444137931)
FOOTPRINTS=[{'gersId': '955b60bd-3546-4beb-a670-18adb8fdb56f', 'version': 2, 'outline': [[-75.5671272, 39.589972], [-75.5671681, 39.5900189], [-75.5672138, 39.5900325], [-75.5672675, 39.5900296], [-75.5672993, 39.5899908], [-75.5680532, 39.5899557], [-75.5681012, 39.5899899], [-75.5682037, 39.5899834], [-75.5682344, 39.589933], [-75.568205, 39.5898693], [-75.5681203, 39.5898466], [-75.5677111, 39.5889626], [-75.5677575, 39.5889262], [-75.5677336, 39.5888744], [-75.5676868, 39.5888443], [-75.5675755, 39.5888974], [-75.5670489, 39.5889214], [-75.5670098, 39.588896], [-75.5668954, 39.5888887], [-75.566859, 39.5889397], [-75.5669156, 39.5889966], [-75.5668449, 39.58906], [-75.5666628, 39.5893354], [-75.5666072, 39.589339], [-75.5665819, 39.5893917], [-75.5666146, 39.5894318], [-75.5666578, 39.5894595], [-75.566718, 39.5894604], [-75.5671575, 39.589932], [-75.5671272, 39.589972]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
OUTER=[(15.8, 57.21), (12.3, 62.4), (8.38, 63.9), (3.77, 63.58), (1.04, 59.29), (-63.63, 55.41), (-67.75, 59.19), (-76.54, 58.47), (-79.18, 52.9), (-76.66, 45.86), (-69.39, 43.35), (-34.29, -54.37), (-38.27, -58.39), (-36.22, -64.12), (-32.2, -67.45), (-22.65, -61.58), (22.52, -58.92), (25.88, -61.73), (35.69, -62.54), (38.81, -56.9), (33.96, -50.61), (40.02, -43.6), (55.64, -13.16), (60.41, -12.76), (62.58, -6.94), (59.78, -2.5), (56.07, 0.56), (50.91, 0.66), (13.21, 52.79)]
INNER=[(8.18, 38.26), (5.8, 41.79), (3.14, 42.81), (0.0, 42.59), (-1.85, 39.68), (-45.83, 37.04), (-48.63, 39.61), (-54.61, 39.12), (-56.4, 35.33), (-54.69, 30.54), (-49.75, 28.84), (-25.88, -37.61), (-28.58, -40.35), (-27.19, -44.24), (-24.46, -46.51), (-17.96, -42.51), (12.75, -40.71), (15.04, -42.62), (21.71, -43.17), (23.83, -39.33), (20.53, -35.05), (24.65, -30.29), (35.28, -9.59), (38.52, -9.32), (39.99, -5.36), (38.09, -2.34), (35.57, -0.26), (32.06, -0.19), (6.42, 35.26)]
PTS=OUTER
T,_th=uv_transform(ANG)

def massing(s):
    s.prism(OUTER,0,10.5,mat='wall')  # granite curtain, 32ft wall + parapet
    s.prism(list(reversed(INNER)),0,10.2,mat='wall')  # courtyard face of casemates
    for i in range(len(OUTER)):
        a=OUTER[i]; b=OUTER[(i+1)%len(OUTER)]; c=INNER[(i+1)%len(INNER)]; e=INNER[i]
        s.B.g.quad('roof',P(s.T(*a),10.5),P(s.T(*b),10.5),P(s.T(*c),10.2),P(s.T(*e),10.2),u=3,v=2,normal=[0,1,0])  # near-flat terreplein ring
    # Stage 5: barracks inset clear of the curtain (were overlapping it and
    # merging into the terreplein), lower and shallower-roofed so they read
    # as distinct buildings facing the parade ground (aerial photo).
    s.walls(-48,-2,26,36,0,6.2)  # north officers barracks facing parade ground
    s.roof_gable(-48,-2,26,36,6.2,7.9,axis='u',over=0.4)
    s.walls(-47,-37,-30,24,0,6.2)  # west mess/kitchen barracks
    s.roof_gable(-47,-37,-30,24,6.2,7.9,axis='v',over=0.4)

def openings(s):
    for a,b in [((13,53),(51,1)),((51,1),(40,-44)),((40,-44),(-23,-62)),((-69,43),(-34,-54)),((-64,55),(1,59))]:
        for t in (0.14,0.26,0.38,0.5,0.62,0.74,0.86):
            s.win((a,b),t,1.7,2.2,4.4,'arch'); s.win((a,b),t,1.7,5.6,7.8,'arch')  # two casemate tiers / embrasures, legible size
    # inner casemate arcades facing parade ground (two tiers, regular rhythm)
    for a,b in [((6,35),(32,0)),((32,0),(21,-40)),((21,-40),(-18,-42)),((-50,29),(-26,-38)),((-46,37),(-2,40))]:
        for t in (0.16,0.32,0.48,0.64,0.8):
            s.win((b,a),t,2.0,0.3,3.6,'arch'); s.win((b,a),t,1.6,4.6,7.4,'arch')
    s.win(((56,1),(55,-13)),0.5,3.2,0.1,4.6,'arch')  # sally port, Delaware (east) side
    for u in range(-44,-4,7): s.win(((u,26),(u+3,26)),0.5,1.1,1.2,3.4); s.win(((u,26),(u+3,26)),0.5,1.1,3.9,5.8)
    for v in range(-26,22,7): s.win(((-37,v),(-37,v+3)),0.5,1.1,1.2,3.4); s.win(((-37,v),(-37,v+3)),0.5,1.1,3.9,5.8)

def refine(s):
    s.prism(OUTER,10.5,10.65,mat='trim')  # parapet coping
    for u in (-40,-25,-10): s.chimney(u,31,7.2,9.0,w=0.9)
    for v in (-20,-3,14): s.chimney(-42,v,7.2,9.0,w=0.9)
    for u,v in ((-10,-38),(8,-34),(22,-22)): s.box(u-4,u+4,v-3,v+3,0,1.1,mat='roof')  # 1896 disappearing-gun emplacements, south parade (approx.)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wall 32ft=9.75m per nomination, parapet to 10.5m, coping 10.65m; eave/total recorded 9.8/10.6m. No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
