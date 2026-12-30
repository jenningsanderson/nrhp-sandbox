#!/usr/bin/env python3
"""Jacobs Stand (80000332), Canaan, Essex County, VT; Alice M. Ward Memorial
Library. Evidence (nomination description + Photos 1979/1895): 1.5-story,
6x5-bay timber-framed prostyle temple-form house (1846), clapboard siding,
asphalt-shingle gable roof, brick-on-rubble foundation; Ionic portico with
three-part Palladian composition (central elliptical arch, recessed upper
porch with urn-splat railing, broken-bed pediment), four fluted Ionic
columns, central entrance with sidelights; 2/2 sash with louvered shutters;
four pedimented dormers; L-plan wing to the SE and 1889 two-level
hip-roofed barn with two-stage cupola. Match: 9413264a score 90,
point-in-footprint, named 'Alice M. Ward Memorial Library'. Frame u at
-22.2 deg (to SE along wing/barn), v to front (NE). Anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions. Stage-5 fix (judge mean 3.10): open Ionic portico -- front wall
recessed 1.83m (6ft portico; main 36ft wide x 30ft5 deep) behind four
free-standing columns, elliptical-arch recessed upper porch in the pediment,
shuttered side-elevation sash, wing narrowed to 16ft2 and barn to 32ft square
per nomination (remaining merged-footprint area as low lean-to/ell volumes)."""
import math, sys
from pathlib import Path
REF="80000332"; NAME="Jacobs Stand"; GERS="9413264a-a9a0-4cd7-ab6c-77076f1c627e"
ANG=-22.2; EAVE=5.6; TOTAL=10.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.53948815714286, 44.99583259285714)
FOOTPRINTS=[{'gersId': '9413264a-a9a0-4cd7-ab6c-77076f1c627e', 'version': 1, 'outline': [[-71.5395007, 44.9959289], [-71.5396367, 44.9959682], [-71.5396903, 44.9958754], [-71.5395564, 44.9958368], [-71.5395615, 44.995828], [-71.5395056, 44.9958119], [-71.5395286, 44.9957721], [-71.5395042, 44.9957651], [-71.5395121, 44.9957515], [-71.5393222, 44.9956967], [-71.5392618, 44.9958013], [-71.5393823, 44.9958361], [-71.5393622, 44.9958709], [-71.5395096, 44.9959134], [-71.5395007, 44.9959289]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000d3aaf12d87e251c0155223997a7f46402b8e5e6889e251c0916dcfe27b7f4640fb1d2f498ae251c00af258d8787f46403d16911788e251c09f138c94777f4640912bf52c88e251c07638ba4a777f464091007f4287e251c0dbbbabc3767f46406d10f7a287e251c077e2cd75757f46407fc39f3c87e251c0c47f153b757f4640f652c25d87e251c0b2b8ffc8747f46406fc0424184e251c0199e4dfd727f4640dbbeec4383e251c03a68c06a767f4640a4a2563d85e251c08dd6ac8e777f4640b66c08e984e251c0e04499b2787f464032f8455387e251c0f7521d177a7f4640d3aaf12d87e251c0155223997a7f4640",-71.53948815714286,44.99583259285714)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    um=-10.755                                          # main-block centreline
    def panel_v(u,v,sgn,w=1.15,h0=1.25,h1=3.65,shutters=True):
        # regular shuttered sash as solid panels on a v=const wall (sgn=outward)
        s.box(u-w/2-0.09,u+w/2+0.09,v,v+sgn*0.10,h0-0.07,h1+0.07,mat="trim")
        s.box(u-w/2,u+w/2,v+sgn*0.06,v+sgn*0.14,h0,h1,mat="accent")
        s.box(u-0.035,u+0.035,v+sgn*0.12,v+sgn*0.17,h0,h1,mat="trim")
        s.box(u-w/2,u+w/2,v+sgn*0.12,v+sgn*0.17,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat="trim")
        if shutters:
            for du in (-w/2-0.33,w/2+0.33):
                s.box(u+du-0.24,u+du+0.24,v,v+sgn*0.09,h0,h1,mat="accent")
    def panel_u(v,u,sgn,w=1.15,h0=1.25,h1=3.65,shutters=True):
        s.box(u,u+sgn*0.10,v-w/2-0.09,v+w/2+0.09,h0-0.07,h1+0.07,mat="trim")
        s.box(u+sgn*0.06,u+sgn*0.14,v-w/2,v+w/2,h0,h1,mat="accent")
        s.box(u+sgn*0.12,u+sgn*0.17,v-0.035,v+0.035,h0,h1,mat="trim")
        s.box(u+sgn*0.12,u+sgn*0.17,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat="trim")
        if shutters:
            for dv in (-w/2-0.33,w/2+0.33):
                s.box(u,u+sgn*0.09,v+dv-0.24,v+dv+0.24,h0,h1,mat="accent")
    # main block: 36ft wide, 30ft5 deep; front wall recessed behind 6ft portico
    s.walls(-16.54,-4.97,-1.61,7.72,0,5.6)
    for v in (-1.61,7.72):                              # rear gable + recessed upper-porch back wall
        s.B.g.triangle("wall",P(T(-16.54,v),5.6),P(T(-4.97,v),5.6),P(T(um,v),9.3))
    s.B.roof_quad("roof",(T(-16.84,-1.91),5.6),(T(-16.84,9.85),5.6),(T(um,9.85),9.3),(T(um,-1.91),9.3))
    s.B.roof_quad("roof",(T(-4.67,9.85),5.6),(T(-4.67,-1.91),5.6),(T(um,-1.91),9.3),(T(um,9.85),9.3))
    # open prostyle portico: deck, four free-standing Ionic columns, entablature
    s.box(-16.54,-4.97,7.60,9.72,0,0.35,mat="trim")     # porch deck
    for u in (-15.9,-12.9,-8.6,-5.7):
        s.column(u,9.25,0.35,5.35,r=0.19,mat="trim")
        s.box(u-0.28,u+0.28,8.97,9.53,5.02,5.35,mat="trim")  # Ionic capital block
    s.box(-16.70,-4.81,9.02,9.72,5.35,5.95,mat="trim")  # portico entablature
    for u in (-16.54,-4.97):                            # entablature returns to recessed wall
        s.box(u-0.18,u+0.18,7.72,9.72,5.35,5.95,mat="trim")
    # pediment tympanum with real elliptical-arch opening (stepped wall strips)
    for k in range(24):
        u0=-16.54+k*11.57/24; uc=u0+11.57/48; du=uc-um
        slope=9.3-abs(du)*3.7/5.785
        arch=6.05+2.1*math.sqrt(max(0.0,1-(du/2.8)**2)) if abs(du)<2.8 else 5.95
        if slope-max(5.95,arch)>0.12:
            s.box(u0,u0+11.57/24,9.43,9.67,max(5.95,arch),slope,mat="wall")
    for k in range(13):                                 # elliptical arch band + keystone
        ang=math.pi*k/12; u=um+2.8*math.cos(ang); h=6.05+2.1*math.sin(ang)
        s.box(u-0.34,u+0.34,9.50,9.80,h-0.16,h+0.16,mat="trim")
    s.box(um-0.16,um+0.16,9.48,9.82,8.05,8.55,mat="trim")
    s.B.roof_quad("trim",(T(-16.85,9.82),5.75),(T(um,9.82),9.45),(T(um,9.45),9.45),(T(-16.85,9.45),5.75))
    s.B.roof_quad("trim",(T(um,9.82),9.45),(T(-4.66,9.82),5.75),(T(-4.66,9.45),5.75),(T(um,9.45),9.45))
    # recessed upper porch: floor, urn-splat railing, door + sash on back wall
    s.box(-16.54,-4.97,7.72,9.55,5.45,5.65,mat="trim")
    s.rail(((-13.55,9.38),(-7.96,9.38)),5.65,6.5,n=17)
    panel_v(um,7.72,1,w=1.05,h0=5.9,h1=7.85,shutters=False)   # upper hall door
    for u in (-13.2,-8.3):
        panel_v(u,7.72,1,w=1.1,h0=5.95,h1=7.85,shutters=False)
    for u in (um-0.75,um+0.75):                         # fluted pilasters flanking upper door
        s.box(u-0.11,u+0.11,7.72,7.90,5.8,8.0,mat="trim")
    # ground front on recessed wall: central entrance + sidelights, shuttered sash
    front=((-16.54,7.72),(-4.97,7.72))
    s.win(front,0.5,1.6,0.4,3.3,"door")
    for u in (-14.9,-12.9,-8.6,-6.6):
        panel_v(u,7.72,1)
    s.steps(((-16.54,9.72),(-4.97,9.72)),0.5,w=2.4,top=0.35,n=2)
    # long side elevations: regular shuttered sash (west full, east clear of wing)
    for v in (-0.4,2.1,4.6,6.6):
        panel_u(v,-16.54,-1)
    panel_u(0.3,-4.97,1)
    for u in (-14.5,um,-7.0):                           # rear sash
        panel_v(u,-1.61,-1,h1=3.6)
    for v in (1.8,5.2):                                 # pedimented dormers, both main slopes
        s.dormer(-5.05,v,"E",5.7,w=1.3,h=1.7,depth=1.6)
        s.dormer(-16.46,v,"W",5.7,w=1.3,h=1.7,depth=1.6)
    s.chimney(um,0.5,8.6,10.0,w=0.8,mat="accent")
    s.band(-16.54,-4.97,-1.61,7.72,5.28,5.6,mat="trim",off=0.12)  # wall entablature
    s.band(-16.54,-4.97,-1.61,7.72,0,0.55,mat="accent",off=0.06)  # rubble foundation
    # SE wing: 16ft2 wide x ~42ft long (nomination), gable roof axis u
    s.walls(-5.16,7.58,2.74,7.70,0,4.0)
    s.roof_gable(-5.16,7.58,2.74,7.70,4.0,5.7,axis="u",gable="wall")
    for u in (-3.8,-1.4,1.0,3.4,5.8):                   # wing side sash rhythm, both long sides
        panel_v(u,7.70,1,w=1.1,h0=1.1,h1=3.3)
        panel_v(u,2.74,-1,w=1.1,h0=1.1,h1=3.3)
    panel_u(5.22,7.58,1,w=1.1,h0=1.1,h1=3.3)            # wing east gable-end sash
    s.band(-5.16,7.58,2.74,7.70,3.74,4.0,mat="trim",off=0.1)
    # low ell / lean-to volumes filling the merged footprint south of the wing
    s.walls(-0.41,7.58,-2.65,2.74,0,2.7)                # ell on south wall of wing
    s.roof_shed_v(-0.41,7.58,-2.65,2.74,2.7,3.3)
    for u in (1.2,3.6,6.0):
        panel_v(u,-2.65,-1,w=1.0,h0=0.9,h1=2.35,shutters=False)
    s.walls(-0.41,8.03,-6.24,-2.65,0,2.5)               # low connector to barn
    s.roof_shed_v(-0.41,8.03,-6.24,-2.65,2.5,2.9)
    s.walls(1.66,17.83,-9.07,-6.24,0,2.3)               # south lean-to strip
    s.roof_shed_v(1.66,17.83,-9.07,-6.24,2.3,2.8)
    for u in (4.0,9.0,14.0):
        panel_v(u,-9.07,-1,w=1.0,h0=0.8,h1=2.0,shutters=False)
    # 1889 barn: 32ft square (nomination), hip roof, two-stage cupola
    s.walls(8.03,17.83,-6.24,3.51,0,5.0)
    s.roof_hip(8.03,17.83,-6.24,3.51,5.0,7.5,3.4)
    s.box(11.98,14.88,3.51,3.65,0.12,3.6,mat="accent")  # solid barn doors
    s.box(12.89,12.97,3.60,3.70,0.12,3.6,mat="trim")
    s.box(11.98,14.88,3.60,3.70,1.8,1.88,mat="trim")
    panel_v(12.93,3.51,1,w=1.2,h0=3.9,h1=4.85,shutters=False)  # loft window
    for v in (-4.2,-1.4,1.4):
        panel_u(v,17.83,1,w=1.1,h0=1.3,h1=3.3,shutters=False)
    panel_u(-1.4,8.03,-1,w=1.1,h0=3.2,h1=4.6,shutters=False)
    for u in (10.5,15.4):
        panel_v(u,-6.24,-1,w=1.1,h0=3.2,h1=4.6,shutters=False)
    s.band(8.03,17.83,-6.24,3.51,4.74,5.0,mat="trim",off=0.1)
    s.band(8.03,17.83,-6.24,3.51,0,0.5,mat="accent",off=0.06)
    s.box(11.98,13.88,-2.31,-0.41,7.2,8.5,mat="wall")   # cupola stage 1
    panel_v(12.93,-0.41,1,w=0.8,h0=7.55,h1=8.3,shutters=False)
    s.pyramid(12.93,-1.36,1.25,1.25,8.5,9.1)
    s.box(12.28,13.58,-2.01,-0.71,8.9,9.7,mat="wall")   # cupola stage 2
    panel_v(12.93,-0.71,1,w=0.6,h0=9.05,h1=9.6,shutters=False)
    s.pyramid(12.93,-1.36,0.95,0.95,9.7,10.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.6m, pediment ridge 9.3m, chimney 10.0m; barn hip 7.5m, two-stage cupola to 10.3m (Overture height 8.5m); 1.5-story temple-form main (36ft x 30ft5 + 6ft portico) + 16ft2 wing + 32ft-square 1889 barn per nomination, low lean-to/ell volumes fill merged footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
