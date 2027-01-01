#!/usr/bin/env python3
"""Dawson Couty Jail (85002083), HW 53, Dawsonville.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1881 Italianate jail: red brick two-story 33x26ft, 20ft to wall top, hipped roof 8ft rise (asbestos, orig pine shingle), brick pilasters 4 front/back 3 sides, brackets under overhang, flat-arched lintels, 6/6 sash stone sills, iron grates upper (3 front/back,2 sides), front porch rebuilt 1979 (orig 4 Doric columns), transom/sidelight door, 1931 rear frame rooms, 1974 east one-story wing, chimneys removed. Photo 1 viewed.
MATCH: REJECT nearest 0.9m/288.7m2 unnamed long block; chosen exact-name 'Old Dawson County Jail' 19.8m score42 area184.2 (core+porch/wings). Identity by name, identity_held. GERS 36b3c652-c1ea-4757-be59-46c5b80a3113 v2 score 42.0 dist 19.8m area 184.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90.6deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002083"; NAME='Dawson Couty Jail'; GERS="36b3c652-c1ea-4757-be59-46c5b80a3113"
ANG=-90.6; EAVE=6.1; TOTAL=8.6
U0,U1,V0,V1=-5,5,-4,4
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.79, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-84.11994883,34.42159030)
FOOTPRINTS=[{'gersId': '36b3c652-c1ea-4757-be59-46c5b80a3113', 'version': 2, 'outline': [[-84.1199229, 34.4216667], [-84.1200204, 34.4216674], [-84.1200223, 34.4215037], [-84.1199024, 34.4215028], [-84.1199013, 34.4216005], [-84.1199237, 34.4216007], [-84.1199229, 34.4216667]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a86219d1ac0755c0f827a72cf935414095360b6aae0755c009658632f93541409b520372ae0755c04e524fd5f335414090ad1d7bac0755c01296c2cdf3354140dd8f8076ac0755c016bd5301f7354140fb6074d4ac0755c0403c0103f7354140a86219d1ac0755c0f827a72cf9354140",-84.11994883,34.42159030)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: wings shrunk below the 33x26ft core and given openings;
    # pilasters/brackets/lintels on all elevations.
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(U1,U1+2.6,-2.8,2.8,0,3.1); s.walls(-3.5,3.5,V0-2.0,V0,0,3.0)
    s.roof_shed_u(U1,U1+2.6,-2.8,2.8,3.55,3.1,over=0.25)
    s.roof_shed_v(-3.5,3.5,V0-2.0,V0,2.95,3.45,over=0.25)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.65)
    for t in (0.2,0.8): s.win(F,t,1.0,1.2,3.2); s.win(F,t,1.0,4.0,5.7)
    s.win(F,0.5,1.0,4.0,5.7); s.win(F,0.5,1.5,0.2,3.3,'door')
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.0,4.0,5.7)
    for t in (0.3,0.7):
        s.win(Lf,t,1.0,4.0,5.7); s.win(Lf,t,1.0,1.2,3.2); s.win(Rt,t,1.0,4.0,5.7)
    s.box(U0,U1,V1,V1+2.0,3.3,3.55,mat='roof')
    for u in (-4.2,-1.4,1.4,4.2): s.column(u,V1+1.75,0,3.3,0.16)
    for t in (0.3,0.7):
        s.win(((U1+2.6,-2.8),(U1+2.6,2.8)),t,1.0,1.1,2.7)
        s.win(((3.5,V0-2.0),(-3.5,V0-2.0)),t,1.0,1.1,2.6)
    s.win(((U1,2.8),(U1+2.6,2.8)),0.5,1.0,1.1,2.7)
    for u in (-4.6,-1.6,1.6,4.6):
        s.box(u-0.3,u+0.3,V1-0.05,V1+0.24,0,EAVE,mat='wall')
        s.box(u-0.3,u+0.3,V0-0.24,V0+0.05,0,EAVE,mat='wall')
    for v in (-2.7,0,2.7):
        s.box(U0-0.24,U0+0.05,v-0.3,v+0.3,0,EAVE,mat='wall')
        s.box(U1-0.05,U1+0.24,v-0.3,v+0.3,0,EAVE,mat='wall')
    for u in (-3.0,0,3.0):
        s.box(u-0.65,u+0.65,V1,V1+0.18,5.72,5.98,mat='trim')
        s.box(u-0.65,u+0.65,V1,V1+0.18,3.82,4.02,mat='trim')
    s.brackets(F,6.05,n=12); s.brackets(Bk,6.05,n=12)
    s.brackets(Lf,6.05,n=9); s.brackets(Rt,6.05,n=9)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.6m from nomination form, photo proportion and footprint scale; Overture height 4.969867706298828 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
