#!/usr/bin/env python3
"""Wabek Consolidated School (1917), 3825 64th Ave NW, Plaza. Section 7 + Text-PDF
photos viewed: ~2000sqft one-story frame, two front-gabled one-room schoolhouses
side by side ~8ft apart on poured concrete basement, connected, large cricket/
saddle roof diverting N/S, short square belfry with pyramidal wood-shingle roof
+ flag pole; wood lap siding 6in, corner trim, frieze/rake boards; N/S eight
large double-hung windows 3-2-3 pattern; E front half-hip entry addition two
doors (south main, north janitor) three windows; W half-hip bathroom additions
paired windows + centre library shed, fixed window above; two brick chimneys at
west peak of N/S sections; weathered grey, boarded windows in photos.
Match: assumptive nearest: 204m2 footprint W of point, twin front-gabled schoolhouses + E entry shed + W bathroom/library additions match nomination; Lutheran Church footprint E across 64th Ave rejected. Chosen 3f0c5c8a-e87f-4f22-9518-dda7cedb38f5 v1 score 24.1 15.9m 203.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: weathered-grey siding + wall factor, true cricket valley between twin gables, full N/S eight-window 3-2-3 (some boarded), enlarged belfry with arch openings + pyramidal roof/flagpole, E entry windows."""
import sys
from pathlib import Path
REF="100004541"; NAME='Wabek Consolidated School'; GERS="3f0c5c8a-e87f-4f22-9518-dda7cedb38f5"
ANG=0; EAVE=4.6; TOTAL=9.4
WALL=[0.57, 0.57, 0.53, 1]; ROOF=[0.44, 0.41, 0.38, 1]; ACCENT=[0.36, 0.34, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-101.95829189285713,47.96687999285714)
FOOTPRINTS=[
 {"gersId": "3f0c5c8a-e87f-4f22-9518-dda7cedb38f5", "version": 1, "outline": [[-101.9582239, 47.9669323], [-101.9582452, 47.9669321], [-101.9582454, 47.9669458], [-101.9583714, 47.9669447], [-101.9583711, 47.966931], [-101.9583962, 47.9669308], [-101.958394, 47.9668187], [-101.9583689, 47.9668189], [-101.9583686, 47.9668039], [-101.9582427, 47.966805], [-101.9582434, 47.9668412], [-101.9582221, 47.9668414], [-101.9581962, 47.9668555], [-101.9581974, 47.9669186], [-101.9582239, 47.9669323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000b72f568a537d59c019f90670c4fb474022e3ace3537d59c0ef79596ec4fb4740b7a283e4537d59c0950046e1c4fb4740fe1afff4557d59c030c50bd8c4fb47409efbbcf3557d59c08a3e1f65c4fb474015e7035d567d59c060bf7163c4fb4740b0abc953567d59c0a3d414b7c0fb474039c082ea557d59c0cd53c2b8c0fb4740daa040e9557d59c09812ee3ac0fb47405e8830d9537d59c0fd4d2844c0fb4740e72620dc537d59c07336d373c1fb47407c73c982537d59c09db58075c1fb4740b2892716537d59c0973ac8ebc1fb47402f07301b537d59c072721afdc3fb4740b72f568a537d59c019f90670c4fb4740",-101.95829189285713,47.96687999285714)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-5.9,3.7,0.2,7.3,0,4.6)                     # north schoolhouse
    s.roof_gable(-5.9,3.7,0.2,7.3,4.6,7.4,axis="u",over=0.45)
    s.walls(-5.7,3.7,-8.4,-0.2,0,4.6)                   # south schoolhouse
    s.roof_gable(-5.7,3.7,-8.4,-0.2,4.6,7.4,axis="u",over=0.45)
    s.walls(-5.9,3.7,-0.2,0.2,0,4.6)                    # filled gap / cricket base
    s.roof_shed_v(-5.9,3.7,-2.4,0.0,7.15,6.55,over=0.15) # cricket: S slope to centre valley
    s.roof_shed_v(-5.9,3.7,0.0,2.4,6.55,7.15,over=0.15)  # cricket: N slope
    s.walls(3.7,7.1,-4.3,5.8,0,3.6)                     # E entry addition
    s.roof_hip(3.7,7.1,-4.3,5.8,3.6,4.9,1.4,over=0.35)
    s.walls(-7.8,-5.8,2.6,5.6,0,3.2)                    # W bathroom additions
    s.walls(-7.6,-5.7,-6.8,-3.8,0,3.2)
    s.roof_hip(-7.8,-5.8,2.6,5.6,3.2,4.2,0.9,over=0.3)
    s.roof_hip(-7.6,-5.7,-6.8,-3.8,3.2,4.2,0.9,over=0.3)
    s.walls(-7.4,-5.8,-1.6,1.6,0,3.0)                   # W library shed
    s.roof_shed_u(-7.4,-5.8,-1.6,1.6,3.0,3.7,over=0.25)

def identity(s):
    for _i,u in enumerate((-4.9,-3.9,-2.9,-1.2,-0.2,1.2,2.2,3.1)):  # N/S eight, 3-2-3
        _m="trim" if _i in (1,6) else "accent"           # some boarded in photos
        s.win(((-5.9,7.3),(3.7,7.3)),(u+5.9)/9.6,0.85,1.6,4.05,mat=_m)
        s.win(((3.7,-8.4),(-5.7,-8.4)),(3.7-u)/9.4,0.85,1.6,4.05,mat=_m)
    s.win(((7.1,-4.3),(7.1,5.8)),0.28,1.1,0.2,2.7,"door")   # south main door E
    s.win(((7.1,-4.3),(7.1,5.8)),0.72,1.1,0.2,2.7,"door")   # north janitor door
    s.win(((7.1,-4.3),(7.1,5.8)),0.5,1.0,1.6,3.2)
    for _t in (0.14,0.86):                              # E entry addition side windows
        s.win(((7.1,-4.3),(7.1,5.8)),_t,1.0,1.6,3.2)
    for v in (3.4,4.8,-4.6,-6.0):                       # W bathroom paired windows
        s.win(((-7.8,5.6),(-7.8,2.6)),0.5,0.9,1.5,2.8) if v>0 else s.win(((-7.6,-3.8),(-7.6,-6.8)),0.5,0.9,1.5,2.8)
    s.win(((-5.9,0.2),(-5.9,7.3)),0.5,1.0,4.9,6.2)      # W gable fixed window

def finish(s):
    s.walls(-2.0,0.2,-1.1,1.1,6.55,8.15,sides="NESW")  # square belfry on cricket, enlarged
    for _seg in (((-2.0,-1.1),(-2.0,1.1)),((0.2,1.1),(0.2,-1.1)),
                 ((-2.0,1.1),(0.2,1.1)),((0.2,-1.1),(-2.0,-1.1))):
        s.win(_seg,0.5,1.15,6.9,7.95,"arch")            # belfry arch openings, 4 sides
    s.pyramid(-0.9,0.0,1.35,1.35,8.15,9.4,mat="roof")  # pyramidal wood-shingle belfry roof
    s.column(-0.9,0.0,9.4,10.7,r=0.04,mat="accent")     # flag pole
    s.chimney(-5.2,3.7,6.6,8.2,0.6,mat="accent")        # W peak chimneys
    s.chimney(-5.0,-4.3,6.6,8.2,0.6,mat="accent")
    s.band(-5.9,3.7,-8.4,7.3,0,0.9,mat="accent",off=0.05)    # concrete basement
    s.band(-5.9,3.7,-8.4,7.3,4.35,4.62,mat="trim",off=0.07)  # frieze board

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story eave 4.6m/gable 7.4m/belfry 8.6m from 2019 photos in Text PDF. Photos PDF not digitized.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
