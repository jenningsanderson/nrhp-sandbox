#!/usr/bin/env python3
"""Oscar-Zero Missile Alert Facility (1966 Minuteman), Hwy 45 Cooperstown.
Section 7 + Text-PDF Photo 1 viewed: Launch Control Support Building one-story
asymmetrical L, 150x75ft, wings west and north from slightly taller central
section, SE corner projects ~5ft, wood frame concrete slab, horizontally lapped
steel siding (ex-Transite), gabled asphalt-shingle roof with vents/stack/antennae;
main door south near SE corner, doors E/N/S none W, windows around (none W end,
most boarded), wrap-around security-office windows SE corner E+S bands; recreation/
generator/weight rooms north wing, bedrooms/kitchen west wing. Underground LCC
capsule and Vehicle Storage Building south not modelled.
Match: certain: polygon-overlap 1.00, L footprint 46.9x23.1m vs nomination 150x75ft; Vehicle Storage Building S and underground LCC/LCEB flagged not modelled. Chosen 26a01b3b-541d-453b-934e-cd6d4c96937c v1 score 66.4 3.6m 645.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: steel-siding colour + wall factor, continuous wrap-around SE security-office bands, boarded-window pattern, capped roof vents + antenna crossbars/second mast."""
import sys
from pathlib import Path
REF="08000994"; NAME='Oscar-Zero Missile Alert Facility'; GERS="26a01b3b-541d-453b-934e-cd6d4c96937c"
ANG=0; EAVE=4.2; TOTAL=6.4
WALL=[0.66, 0.71, 0.66, 1]; ROOF=[0.32, 0.31, 0.29, 1]; ACCENT=[0.28, 0.34, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-98.1269538,47.497677575)
FOOTPRINTS=[
 {"gersId": "26a01b3b-541d-453b-934e-cd6d4c96937c", "version": 1, "outline": [[-98.1268868, 47.4976918], [-98.127387, 47.4976965], [-98.1273892, 47.4975897], [-98.1267664, 47.4975838], [-98.1267653, 47.4976367], [-98.1267771, 47.4976368], [-98.1267739, 47.4977921], [-98.1268847, 47.4977932], [-98.1268868, 47.4976918]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d212d0e91e8858c0623e6a5db4bf4740e0bbcd1b278858c0b66ad784b4bf474045f70725278858c0c929f004b1bf4740d38ed1f01c8858c07c0272d3b0bf4740217134ec1c8858c00ae5338fb2bf47406e98b21d1d8858c09fa40a90b2bf4740219f46101d8858c084dacaa6b7bf4740383701e11e8858c0e91505b0b7bf4740d212d0e91e8858c0623e6a5db4bf4740",-98.1269538,47.497677575)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-32.7,5.0,-9.7,2.1,0,4.0)                   # west wing (bedrooms/kitchen)
    s.roof_gable(-32.7,5.0,-9.7,2.1,4.0,6.0,axis="u",over=0.4)
    s.walls(5.0,13.5,-10.4,12.7,0,4.2)                  # north wing + central section
    s.roof_gable(5.0,13.5,-10.4,12.7,4.2,6.4,axis="v",over=0.4)
    s.walls(12.0,14.6,-10.4,-6.8,0,4.2)                 # projecting SE security corner
    s.roof_hip(12.0,14.6,-10.4,-6.8,4.2,5.4,1.0,over=0.3)

def identity(s):
    s.win(((5.0,-10.4),(-32.7,-10.4)),0.16,1.2,0.2,2.6,"door") # main S door near SE
    for _i,u in enumerate((-28,-22,-16,-10,-4,2)):      # S windows, most boarded
        s.win(((5.0,-9.7),(-32.7,-9.7)),(5.0-u)/37.7,1.5,1.5,3.1,mat="trim" if _i%3 else "accent")
    for u in (-26,-18,-10,-2):                         # N windows west wing
        s.win(((-32.7,2.1),(5.0,2.1)),(u+32.7)/37.7,1.5,1.5,3.1)
    for _i,v in enumerate((-4,2,8,11)):                 # E windows, boarded pattern
        s.win(((13.5,-10.4),(13.5,12.7)),(v+10.4)/23.1,1.5,1.5,3.1,mat="trim" if _i%2 else "accent")
    s.win(((13.5,-10.4),(13.5,12.7)),0.32,1.2,0.2,2.6,"door") # E door
    s.win(((5.0,12.7),(13.5,12.7)),0.5,1.2,0.2,2.6,"door")   # N door
    s.win(((14.6,-10.4),(12.0,-10.4)),0.5,2.45,1.35,3.25)  # SE wrap-around office band S
    s.win(((14.6,-10.4),(14.6,-6.8)),0.5,3.3,1.35,3.25)    # ...and E, continuous corner
    s.box(14.55,14.75,-10.55,-10.35,1.3,3.3,mat="trim")     # corner mullion

def finish(s):
    s.band(-32.7,13.5,-10.4,12.7,3.85,4.15,mat="trim",off=0.06)
    s.chimney(8.0,-2.0,5.4,7.2,0.55,mat="accent")       # boiler stack
    for u,v in ((-26,-3.8),(-20,-3.8),(-12,-3.8),(0,-3.8),(9.2,6.0),(9.2,-4.0)):  # roof vents
        s.cyl(u,v,0.32,5.5,6.55,mat="accent",seg=8)
        s.cone(u,v,0.45,6.55,6.95,mat="accent",seg=8)
    s.column(12.5,10.0,6.0,9.6,r=0.06,mat="accent")     # communications antenna mast
    for _h in (8.2,8.9,9.5):                            # antenna crossbars
        s.box(11.9,13.1,9.94,10.06,_h,_h+0.07,mat="accent")
    s.column(-30.0,-3.8,5.8,8.6,r=0.05,mat="accent")    # second mast, west wing
    s.steps(((5.0,-10.4),(-32.7,-10.4)),0.16,w=2.0,top=0.25,n=1)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story eave 4.2m/ridge 6.4m, central section taller, from HAER photo in Text PDF. Photos PDF not digitized.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
