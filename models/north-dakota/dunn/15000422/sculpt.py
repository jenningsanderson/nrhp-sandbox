#!/usr/bin/env python3
"""Independence Congregational Church (15000422), Mandaree, Dunn County, ND.
Evidence: 21x24ft gable-roofed wood-frame church 1910-12, articulated vestibule and corner bell tower, Craftsman/Mission, steel lap siding (orig. cedar), asphalt shingles.
Evidence: Front SW gabled end flanked by projecting gabled entrance and corner bell tower with broadly overhanging low-pitched hipped roof on exposed brackets; bell visible in open timber framework; square window in upper gable; two small 3-panel windows in stair infill.
Evidence: Each side three equally spaced windows; dark-green 30in exposed concrete foundation, basement windows; rear blank gable, brick chimney 8ft above roofline, low-slope rear basement extension 16x21ft.
Evidence: Photos: white siding, dark foundation, green handrail, six concrete entry steps.
Match: Reassigned to 10f65ce7 'Independence Church' (only building within 566m in local search; NRHP point at cemetery/UTM west of building). Nearest-is-wrong rejected: no nearer candidate exists; name+isolation convergence. Footprint 16.8x7.1m oversize vs documented plan, flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 64.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="15000422"; NAME="Independence Congregational Church"; GERS="10f65ce7-b298-443a-820a-dd824c3da2d8"
ANG=64.8; EAVE=4.6; TOTAL=9.75
WALL=[0.92, 0.92, 0.88]; ROOF=[0.35, 0.32, 0.3]; ACCENT=[0.08, 0.25, 0.16]; TEXTURE="clapboard"
ANCHOR=(-102.376335075, 47.69451935)
FOOTPRINTS=[
 {'gersId': '10f65ce7-b298-443a-820a-dd824c3da2d8', 'version': 1, 'outline': [[-102.3762443, 47.6945744], [-102.3763306, 47.6946015], [-102.3764259, 47.6944643], [-102.3763395, 47.6944372], [-102.3762443, 47.6945744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009cf3f862149859c0c5515ed0e7d84740fbdef0cc159859c05320b3b3e8d847408377a85c179859c0a95ec834e4d847405a2c45f2159859c01b907351e3d847409cf3f862149859c0c5515ed0e7d84740",-102.376335075,47.69451935)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: documented 21x24 ft church (6.4x7.3 m) at photo scale inside
    # the oversize footprint; green only on the foundation.
    s.box(-3.9,2.7,-3.0,3.0,0,0.9,mat="accent")              # dark-green foundation
    s.walls(-3.7,2.5,-2.85,2.85,0.9,4.4); s.roof_gable(-3.7,2.5,-2.85,2.85,4.4,6.9,axis="u",over=0.55)
    s.walls(-6.9,-3.7,-2.85,0.1,0.9,3.7); s.roof_gable(-6.9,-3.7,-2.85,0.1,3.7,5.5,axis="u",over=0.45)
    s.walls(-6.9,-4.1,0.6,3.2,0.9,7.2)                       # corner bell tower
    s.box(-6.9,-4.1,0.6,3.2,0,0.9,mat="accent")
    s.walls(2.5,6.4,-2.3,2.3,0,1.2); s.roof_shed_u(2.5,6.4,-2.3,2.3,1.65,1.2,over=0.3)
    s.box(2.5,6.4,-2.3,2.3,0,0.45,mat="accent")              # rear basement extension, connected
    for u in (-2.5,-0.4,1.7):
        s.win(((-3.7,-2.85),(2.5,-2.85)),(u+3.7)/6.2,1.0,1.95,3.75,"rect","roof")
        s.win(((2.5,2.85),(-3.7,2.85)),(2.5-u)/6.2,1.0,1.95,3.75,"rect","roof")
    s.win(((-3.7,-2.85),(-3.7,2.85)),0.42,0.9,4.8,5.75,"rect","roof")  # gable square window
    s.win(((-6.9,-2.85),(-6.9,0.1)),0.5,1.1,0.95,3.1,"door")
    for v in (-2.0,-0.75):
        s.win(((-6.9,-2.85),(-6.9,0.1)),(v+2.85)/2.95,0.8,2.4,3.2,"rect","roof")
    for u in (-2.1,1.2):
        s.win(((-3.7,-2.85),(2.5,-2.85)),(u+3.7)/6.2,0.85,0.25,0.75,"rect","roof")
    s.win(((6.4,-2.3),(6.4,2.3)),0.5,0.9,0.35,1.0,"rect","roof")
    for u,v in ((-6.7,0.85),(-6.7,2.95),(-4.3,0.85),(-4.3,2.95)):
        s.column(u,v,7.2,8.85,r=0.11)                        # open bell framework
    s.pyramid(-5.5,1.9,2.15,1.9,8.85,9.75)                   # overhanging hipped cap
    s.box(-5.82,-5.18,1.58,2.22,7.5,8.35,mat="roof")         # bell (dark, not green)
    s.brackets(((-3.7,-3.35),(2.5,-3.35)),4.35,n=9); s.brackets(((2.5,3.35),(-3.7,3.35)),4.35,n=9)
    s.chimney(2.25,0,6.3,9.7,w=0.7,mat="roof")                # brick chimney (dark, not green)
    s.steps(((-6.9,-2.85),(-6.9,0.1)),0.5,w=1.9,top=0.95,n=6)
    s.rail(((-8.0,-2.2),(-6.9,-2.2)),0.95,1.95,n=4)
    s.band(-6.9,-4.1,0.6,3.2,6.85,7.2,mat="trim",off=0.1)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.4m/belfry roof 10.2m from Section 7 (tower 12ft above eave) + photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
