#!/usr/bin/env python3
"""Mandan High School (100001364), 406 4th St., Mandan.
Evidence: Mandan High School complex: 1917 two-story raised-basement red-brick building, flat roof raised parapet, long facade 3rd Ave NW, projecting stairwell, concrete belt courses/coping/sills, south three-bay primary facade with HIGH SCHOOL limestone relief and bracketed cornice, 1924 building and 1954/1966/1977 brick-concrete additions, ribbon windows, massing 1 to 2.5 stories flat roofs. Section 7 read 2026-12-30; Photos PDF not digitized (placeholder), form from text. Garage excluded.
Match: certain: point-in-footprint score 90.0, name 'Historic Apartments on 4th', 3280.6m2 merged complex footprint; whole complex mass modelled, additions flagged in evidence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='100001364'; NAME='Mandan High School'; GERS='b848b079-d349-4dff-b6dc-c561de14bb6d'
ANG=-78; EAVE=8.0; TOTAL=9.2
WALL=[0.55, 0.26, 0.18, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-100.8960983724, 46.8303764586)
FOOTPRINTS=[
 {"gersId": 'b848b079-d349-4dff-b6dc-c561de14bb6d', "version": 1, "outline": [[-100.8958759, 46.8300833], [-100.8958376, 46.8300887], [-100.8958196, 46.8300291], [-100.8956662, 46.8300509], [-100.8957875, 46.830452], [-100.8958648, 46.830441], [-100.8958727, 46.8304671], [-100.8958212, 46.8304744], [-100.8959106, 46.83077], [-100.8960968, 46.8307437], [-100.8960639, 46.8306348], [-100.8960795, 46.8306326], [-100.8960755, 46.8306191], [-100.8961297, 46.8306114], [-100.8961222, 46.8305866], [-100.8961154, 46.830564], [-100.8960612, 46.8305717], [-100.896035, 46.8304883], [-100.896023, 46.8304458], [-100.8959488, 46.8304563], [-100.8959101, 46.830328], [-100.8965848, 46.8302325], [-100.8966606, 46.8304831], [-100.8969149, 46.8304471], [-100.8967624, 46.8299429], [-100.8965081, 46.8299789], [-100.8965327, 46.8300603], [-100.8958962, 46.8301504], [-100.8958759, 46.8300833]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001d00000092f1de07563959c0563a692b406a4740bca13a67553959c0bba3b558406a47406947bb1b553959c0399dbf643e6a47407c485398523959c0f8c19e1b3f6a4740992a1895543959c0eb724a404c6a4740ce6850d9553959c0f72004e44b6a474045f872fa553959c0b573f5be4c6a474010447122553959c0261532fc4c6a4740f1c86999563959c0bc3fdeab566a4740378364a6593959c0d46d3fcf556a47401468661c593959c0b275ba3d526a47406dc7d45d593959c0e8fe452b526a4740cccf0d4d593959c06bf706ba516a47405b9e62305a3959c0a7576f79516a47400d8eed105a3959c077bf65a9506a4740491c68f4593959c0139ed0eb4f6a4740bb4d1311593959c0d73d682c506a474091442fa3583959c0f61acc704d6a4740af5dda70583959c0df0c480c4c6a4740fdb8a239573959c0eba05c644c6a4740fde95097563959c0ff791a30486a4740ce8536a5613959c0c5c9fd0e456a4740272724e3623959c0bb302d454d6a4740e3b2c00d673959c06ec72f174c6a474014121f8e643959c01186a6913b6a474058868263603959c05eefa3bf3c6a4740da92b0ca603959c09e1a796a3f6a474015e7035d563959c07361495e426a474092f1de07563959c0563a692b406a4740',-100.8960983724,46.8303764586)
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
    s.prism(UV,0,EAVE,cap="roof")
    s.prism(UV,EAVE,TOTAL,mat="wall",cap="roof")

def identity(s):
    for h0,h1 in ((1.5,3.7),(4.9,7.1)):
        for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
            s.win(((-20.5,V0),(36.4,V0)),t,2.2,h0,h1)  # south primary facade (real edge)
            s.win(((42.0,24.7),(-39.6,23.0)),t,2.2,h0,h1)  # north facade (real edge)
        for t in (0.25,0.5,0.75):
            s.win(((36.5,-59.4),(36.5,-39.7)),t,2.0,h0,h1); s.win(((-39.7,8.6),(-39.6,23.0)),t,2.0,h0,h1)
    s.win(SEG_S,0.5,2.4,0.4,3.4,"door")

def finish(s):
    s.box(CU-4,CU+4,V0-0.3,V0-0.02,7.9,8.75,mat="trim")  # HIGH SCHOOL tablet
    s.steps(SEG_S,0.5,w=3.6,top=0.4,n=3)
    # stage-5 fix (text-only): flat roofs/parapets following complex, primary facade, stairwell, chronology
    s.prism(UV,7.5,8.05,mat="trim"); s.prism(UV,4.25,4.6,mat="trim"); s.prism(UV,0,1.0,mat="accent")
    s.box(-39.5,42.0,7.0,24.9,7.95,8.55,mat="roof")  # north wing flat roof + raised parapet
    s.box(8.0,36.5,-59.4,13.0,7.95,8.35,mat="roof")  # east/south addition flat roof, lower parapet
    s.box(-20.5,8.2,-39.5,13.0,7.95,8.15,mat="roof")  # later addition flat roof, lowest parapet
    s.brackets(((-18,V0),(34,V0)),7.5,n=22)  # bracketed cornice, primary facade
    s.box(CU-4.6,CU+4.6,V0-0.42,V0-0.08,6.55,7.45,mat="trim")  # HIGH SCHOOL limestone relief field
    for i in range(7): s.box(CU-3.3+i*1.1-0.3,CU-3.3+i*1.1+0.3,V0-0.52,V0-0.3,6.85,7.18,mat="accent")
    for du in (-3.4,3.4): s.box(CU+du-0.4,CU+du+0.4,V0-0.35,V0+0.05,0.4,6.55,mat="trim")  # entrance surround piers
    s.walls(CU+10.5,CU+14.5,V0-1.35,V0+0.25,0,9.0)  # projecting stairwell
    s.box(CU+10.3,CU+14.7,V0-1.55,V0+0.45,9.0,9.45,mat="trim")
    for h0,h1 in ((1.5,3.7),(4.9,7.1)): s.win(((CU+10.5,V0-1.35),(CU+14.5,V0-1.35)),0.5,1.5,h0,h1)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m two stories over raised basement; parapet total 9.2m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
