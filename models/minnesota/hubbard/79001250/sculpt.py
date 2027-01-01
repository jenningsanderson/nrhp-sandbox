#!/usr/bin/env python3
"""Moser, Louis J., House (79001250), Off CR 90, Nevis.
Evidence: ca.1907 one-story vertical-log homestead 16x24ft (conifer logs 7-10in, cement chinking), wood-frame addition 12x18ft butted to north wall with asphalt composition siding, porch attached, asphalt shingle roof (orig. cedar), south facade long elevation, west gable elevation with door+window, deteriorated east/south logs. Section 7 + Photos viewed (south facade, SW/SE/NE perspectives, west elevation).
MATCH: score 36.9, dist 3.1m, margin 8.2 over complex 235.7m2 candidate; chosen 11.8x8.5m/100.8m2, Overture height 4.19m fits one-story gable, E-W long axis converges, but footprint larger than documented log+addition (~55m2) - ML footprint likely merged porch/addition. identity_held: assumptive nearest, several similar resort cabins nearby. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, U (-5.9, 5.9), V (-4.25, 4.25) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001250"; NAME="Moser, Louis J., House"; GERS="9b6f2422-3bd3-4888-aba8-db2b845a8697"
ANG=0.0; EAVE=2.7; TOTAL=4.3; U0,U1=(-5.9, 5.9); V0,V1=(-4.25, 4.25); W=U1-U0; D=V1-V0
WALL=[0.36, 0.27, 0.2, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.18, 0.15, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-94.90099649999999, 47.0686075)
FOOTPRINTS=[{'gersId': '9b6f2422-3bd3-4888-aba8-db2b845a8697', 'version': 4, 'outline': [[-94.901074, 47.068569], [-94.900919, 47.068569], [-94.900919, 47.068646], [-94.901074, 47.068646], [-94.901074, 47.068569]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a8514832abb957c07c4276dec688474015562aa8a8b957c07c4276dec688474015562aa8a8b957c028806264c9884740a8514832abb957c028806264c9884740a8514832abb957c07c4276dec6884740",-94.90099649999999,47.0686075)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # log block (south) + frame addition (north), within merged footprint
    s.walls(-4.6,3.4,V0,0.9,0,EAVE)
    s.roof_gable(-4.6,3.4,V0,0.9,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-2.8,2.8,0.9,V1,0,2.45,mat='trim')
    s.roof_shed_v(-2.8,2.8,0.9,V1,3.15,2.55,over=0.3)
    s.box(3.4,5.7,V0,0.9,0,0.25,mat='trim')  # porch deck, east end
    # Stage 2: openings/features
    # south long facade (Bk): paired small windows west, tall window east
    for t in (0.16,0.30): s.win(Bk,t,0.85,1.15,2.15)
    s.win(Bk,0.68,0.95,0.85,2.25)
    # west gable (Lf): screen door + double window
    s.win(Lf,0.42,0.95,0.15,2.25,'door'); s.win(Lf,0.72,1.15,0.95,2.25)
    # east gable + addition north windows/door
    s.win(Rt,0.45,0.9,0.95,2.1)
    for t in (0.30,0.55,0.80): s.win(F,t,0.85,1.0,2.05)
    s.win(F,0.12,0.9,0.15,2.15,'door')
    # Stage 3: materials/refinement
    # vertical-log read: slim battens on south/west log walls
    for i in range(17):
        u=-4.4+i*0.48; s.box(u,u+0.07,V0-0.05,V0,0.1,EAVE,mat='accent')
    s.box(3.4,5.85,V0-0.15,1.05,2.35,2.52,mat='roof')  # porch roof
    for v in (V0+0.15,0.75): s.column(5.65,v,0,2.35,0.07,mat='accent')
    s.chimney(-3.6,-1.6,3.4,4.75,0.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.7/total 4.3m from photos + Overture height 4.19m.",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
