#!/usr/bin/env python3
"""Hotel Brown (14000335), 202 Main St. N., Flasher.
Evidence: Two-story Craftsman hotel 32x120ft with 8x24ft shed, hipped roof with four hipped dormers north and four south (1/1 each, west dormer paired), two-story front porch 9x32ft with knee wall and four 18in square pillars, beadboard porch ceilings, double doors with transom, 1968 one-story concrete-block north addition with metal roof. Section 7 read 2026-12-30; Photos PDF not digitized, form from text.
Match: certain: point-in-footprint score 90.0, 549.4m2 incl porch/additions; 35.0m length vs 120ft nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='14000335'; NAME='Hotel Brown'; GERS='11c2b01d-55f0-4d64-aff9-41832ecdc40a'
ANG=0; EAVE=6.8; TOTAL=9.6
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-101.2325495353, 46.4545610765)
FOOTPRINTS=[
 {"gersId": '11c2b01d-55f0-4d64-aff9-41832ecdc40a', "version": 3, "outline": [[-101.2325759, 46.4545593], [-101.2326665, 46.454559], [-101.2326666, 46.454566], [-101.2327051, 46.4545659], [-101.232705, 46.4545589], [-101.2327528, 46.4545587], [-101.232752, 46.4544505], [-101.2322951, 46.454452], [-101.2322959, 46.4545623], [-101.232357, 46.4545621], [-101.2323578, 46.4546663], [-101.2324916, 46.4546659], [-101.2324909, 46.4545597], [-101.232539, 46.4545595], [-101.232539, 46.4545665], [-101.232576, 46.4545664], [-101.2325759, 46.4545593]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000009e150786e24e59c0dccbc7ff2e3a4740fc170802e44e59c01e8d43fd2e3a4740c7777302e44e59c0d0effb372f3a47403287eea3e44e59c03b3025372f3a4740672783a3e44e59c089cd6cfc2e3a47405b03006ce54e59c05f4ebffa2e3a47400805a568e54e59c04f93196f2b3a4740596144ecdd4e59c008cdae7b2b3a4740ac5f9fefdd4e59c04d3ff2182f3a4740c9ffe4efde4e59c023c044172f3a47401dfe3ff3de4e59c0f28b5c81323a474010a67224e14e59c09f8d017e323a474087078321e14e59c02fca22032f3a4740da0242ebe14e59c0064b75012f3a4740da0242ebe14e59c0b8ad2d3c2f3a474068757286e24e59c023ee563b2f3a47409e150786e24e59c0dccbc7ff2e3a4740',-101.2325495353,46.4545610765)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0+2.8,U1,V0+6.5,V1-6.5,0,EAVE)
    s.roof_hip(U0+2.8,U1,V0+6.5,V1-6.5,EAVE,TOTAL,5.0)
    s.walls(U0+8,U1-4,V1-6.5,V1-1,0,3.2,mat="accent")
    s.box(U0+8,U1-4,V1-6.5,V1-1,3.2,3.55,mat="roof")

def identity(s):
    for h0,h1 in ((1.1,2.9),(4.2,6.0)):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92):
            s.win(((U0+2.8,V0+6.5),(U1,V0+6.5)),t,1.05,h0,h1)
            s.win(((U0+2.8,V1-6.5),(U1,V1-6.5)),t,1.05,h0,h1)
    s.win(((U0+2.8,V0+6.5),(U0+2.8,V1-6.5)),0.5,1.8,0.4,2.9,"door")
    s.win(((U0+2.8,V0+6.5),(U0+2.8,V1-6.5)),0.5,1.8,3.7,6.1,"door")

def finish(s):
    for i in range(4):
        u=U0+8.5+i*7.4
        s.dormer(u,V0+8.3,"S",5.0,w=1.55,h=1.65,depth=1.9)
        s.dormer(u,V1-8.3,"N",5.0,w=1.55,h=1.65,depth=1.9)
    for deck in (0.25,3.55):
        s.box(U0,U0+2.85,V0+6.3,V1-6.3,deck,deck+0.28,mat="trim")
    s.box(U0-0.1,U0+3.0,V0+6.1,V1-6.1,6.55,6.9,mat="roof")
    for dv in (-4.6,-1.6,1.6,4.6): s.box(U0+0.05,U0+0.55,CV+dv-0.25,CV+dv+0.25,0,6.55,mat="trim")
    s.steps(((U0,V0+6.5),(U0,V1-6.5)),0.5,w=2.4,top=0.3,n=2)
    # stage-5 fix (text-only): hipped dormer caps x8, porch knee wall/pillars, block addition, end windows
    for i in range(4):
        u=U0+8.5+i*7.4
        s.pyramid(u,V0+9.2,1.05,1.15,6.55,7.55); s.pyramid(u,V1-9.2,1.05,1.15,6.55,7.55)
    s.box(U0+0.02,U0+0.5,V0+6.35,V1-6.35,0.28,1.15,mat="trim")  # porch knee wall, ground
    s.box(U0+0.02,U0+0.5,V0+6.35,V1-6.35,3.83,4.55,mat="trim")  # porch knee wall, upper
    for dv in (-4.6,-1.6,1.6,4.6):
        s.box(U0-0.08,U0+0.68,CV+dv-0.42,CV+dv+0.42,6.15,6.6,mat="trim")  # pillar capitals
        s.box(U0-0.08,U0+0.68,CV+dv-0.42,CV+dv+0.42,3.3,3.75,mat="trim")
    for t in (0.25,0.5,0.75):
        s.win(((U1,V0+6.5),(U1,V1-6.5)),t,1.05,1.1,2.9); s.win(((U1,V0+6.5),(U1,V1-6.5)),t,1.05,4.2,6.0)
    for t in (0.2,0.4,0.6,0.8): s.win(((U0+8,V1-1),(U1-4,V1-1)),t,1.15,0.85,2.45)  # concrete-block addition
    for i in range(9): s.box(U0+9+i*2.6,U0+9.18+i*2.6,V1-6.5,V1-1,3.55,3.72,mat="trim")  # metal roof ribs
    s.band(U0+8,U1-4,V1-6.5,V1-1,0,0.45,mat="trim",off=0.06)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.8m two stories; hipped ridge total 9.6m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
