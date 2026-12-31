#!/usr/bin/env python3
"""US Post Office Rugby (1940, Louis Simon), 205 SE 2nd St, faces south.
Section 7 + Photos viewed: light tan matte brick American bond, poured concrete
foundation/window wells, triple-hung wood windows 3x2 lights each sash, limestone
moulded sills with tan limestone panels to grade, gray limestone lintel band ~30in
to coping, limestone coping; copper hip roof over lobby/service areas, flat
composition roof workroom, oversize faint-Moderne metal cupola, granite front
steps, original light standards/railings, eagle motif disc above entry (disc
only), foursquare plan L lobby S+E, dock extends north wall long axis N-S,
supermarket south across street. E portion of footprint modelled as low annex.
Match: assumptive: faces S, S of BN tracks, NE corner 2nd Ave/2nd St SE; no alternative footprint, but size exceeds foursquare nomination plan. Chosen f874ae1e-80d9-4f79-8fb3-21c5dd2e22af v2 score 14.0 26.0m 1127.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: tan-brick wall factor, oversize Moderne cupola (base/drum/louvers/cap), lowered E annex, taller triple-hung windows with sash rails, enlarged eagle disc, thicker limestone band; footprint caveat unchanged."""
import sys
from pathlib import Path
REF="89001748"; NAME='US Post Office--Rugby'; GERS="f874ae1e-80d9-4f79-8fb3-21c5dd2e22af"
ANG=0; EAVE=6.2; TOTAL=12.2
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.46, 0.48, 0.46, 1]; ACCENT=[0.34, 0.38, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-99.99411135,48.36953265)
FOOTPRINTS=[
 {"gersId": "f874ae1e-80d9-4f79-8fb3-21c5dd2e22af", "version": 2, "outline": [[-99.9944246, 48.3694234], [-99.9937981, 48.3694234], [-99.9937981, 48.3696419], [-99.9944246, 48.3696419], [-99.9944246, 48.3694234]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a0d513a7a4ff58c046b01644492f4840ed9458639aff58c046b01644492f4840ed9458639aff58c09bddff6c502f4840a0d513a7a4ff58c09bddff6c502f4840a0d513a7a4ff58c046b01644492f4840",-99.99411135,48.36953265)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-20.0,9.0,-12.1,7.0,0,6.2)                  # historic PO core W/centre
    s.roof_hip(-20.0,9.0,-12.1,1.0,6.2,8.4,4.5,over=0.45)    # copper hip over lobby S
    s.box(-19.2,8.2,0.8,6.6,6.2,6.55,mat="roof")        # flat workroom roof N
    s.walls(9.0,23.2,-12.1,12.1,0,4.6)                  # E annex, lowered so PO core dominates
    s.box(8.8,23.4,-12.3,12.3,4.6,4.95,mat="roof")
    s.walls(-8.0,-2.0,7.0,12.1,0,4.2)                   # N loading dock
    s.box(-8.2,-1.8,6.8,12.3,4.2,4.5,mat="roof")
    s.box(-8.3,-2.7,-8.3,-2.7,7.9,8.35,mat="trim")      # cupola base/coping
    s.cyl(-5.5,-5.5,2.9,8.35,10.6,mat="wall",seg=8)   # oversize Moderne cupola
    s.cone(-5.5,-5.5,3.35,10.6,12.2,mat="roof",seg=8)  # cupola cap

def identity(s):
    s.win(((-20.0,-12.1),(9.0,-12.1)),0.5,2.0,0.4,3.8,"door") # front entry S
    s.win(((-20.0,-12.1),(9.0,-12.1)),0.5,2.0,4.15,5.95,"disc",mat="trim") # eagle disc, enlarged
    for u in (-17,-13,-9,1,5):                          # S tall triple-hung windows
        s.win(((-20.0,-12.1),(9.0,-12.1)),(u+20.0)/29.0,1.8,1.35,5.55)
        for _h in (2.75,4.15):                          # triple-hung sash rails
            s.box(u-0.95,u+0.95,-12.28,-12.12,_h,_h+0.12,mat="trim")
    for v in (-9,-5,-1,3):                              # W elevation (one bricked)
        s.win(((-20.0,7.0),(-20.0,-12.1)),(7.0-v)/19.1,1.7,1.35,5.55)
    for u in (-16,-10,2,6):                             # N workroom windows
        s.win(((-20.0,7.0),(9.0,7.0)),(u+20.0)/29.0,1.7,1.8,5.0)
    for u in (13,17,21):                                # annex windows
        s.win(((9.0,-12.1),(23.2,-12.1)),(u-9.0)/14.2,1.8,1.6,4.2)
    s.win(((-8.0,12.1),(-2.0,12.1)),0.5,3.4,0.4,3.4,"door")  # dock door N

def finish(s):
    s.band(-20.0,9.0,-12.1,7.0,5.3,6.2,mat="trim",off=0.12)   # limestone lintel band/coping
    for _seg in (((-7.85,-7.15),(-3.15,-7.15)),((-3.15,-3.85),(-7.85,-3.85))):  # cupola louvers
        s.win(_seg,0.5,1.6,8.8,10.1,mat="accent")
    s.band(-20.0,9.0,-12.1,7.0,0,1.1,mat="accent",off=0.05)   # limestone panels to grade
    s.steps(((-20.0,-12.1),(9.0,-12.1)),0.5,w=3.2,top=0.45,n=3) # granite steps
    for u in (-8.2,-2.8):                               # entry light standards
        s.column(u,-13.2,0,3.4,r=0.08,mat="accent")
        s.cyl(u,-13.2,0.26,3.4,3.9,mat="trim",seg=8)
    s.chimney(5.0,4.0,6.2,8.6,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story+basement eave 6.2m/hip 8.4m/cupola 10.4m from photos; Overture height 5.14m mean of merged rectangle.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
