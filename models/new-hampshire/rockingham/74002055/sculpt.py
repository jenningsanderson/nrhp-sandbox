#!/usr/bin/env python3
"""Ladd-Gilman House (74002055), Governors Lane and Water St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1721 dormered 5-bay brick house enlarged 1752 with two additional bays and enclosed portico (7-bay front), brick clapboarded to match addition, longer 9/6 and 9/9 windows right side, 18x36ft rear piazza, caretaker ell SE. Photos: grey/tan clapboard, steep gable roof, 3+ dormers, two large chimneys, two front doors, 2-story front / 3-story rear slope.
MATCH: confident: top e51061b0 named 'Ladd-Gilman House' score90.7 dist4.3 area360.3, margin over next 25.0; long footprint with ell matches enlarged plan.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 30deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74002055"; NAME="Ladd-Gilman House"; GERS="e51061b0-5fce-47b5-b9d6-8cde7d89bbad"
ANG=30; EAVE=6.6; TOTAL=9.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-70.949018564,42.981716773)
FOOTPRINTS=[
 {'gersId': 'e51061b0-5fce-47b5-b9d6-8cde7d89bbad', 'version': 2, 'outline': [[-70.9487928, 42.9818021], [-70.948876, 42.9818601], [-70.9489371, 42.9818133], [-70.9490349, 42.9817383], [-70.9490793, 42.9817693], [-70.9491647, 42.9817039], [-70.9491952, 42.9817252], [-70.9492423, 42.9816891], [-70.9492115, 42.9816676], [-70.9492733, 42.9816203], [-70.9492065, 42.9815737], [-70.9491854, 42.9815899], [-70.9491166, 42.9816426], [-70.9490124, 42.9817225], [-70.9489518, 42.9816802], [-70.9489058, 42.9817155], [-70.9489033, 42.9817174], [-70.9488957, 42.9817232], [-70.9488862, 42.9817305], [-70.9488546, 42.9817547], [-70.9488446, 42.9817624], [-70.9488384, 42.9817672], [-70.9487928, 42.9818021]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000008aab6f05b9bc51c07352f3b0ab7d454065fd6662babc51c0a75f7d97ad7d4540829dac62bbbc51c09023e70eac7d4540cf90e0fcbcbc51c086ddc199a97d4540e0b31ab7bdbc51c0c1dbcd9daa7d454021414c1dbfbc51c0866d3079a87d45404b61399dbfbc51c05cd4dd2ba97d4540b59ec662c0bc51c07aab09fda77d45402d5f97e1bfbc51c07bc5ae48a77d4540d39dcce4c0bc51c07ccbe6bba57d4540a4a99eccbfbc51c08e0efe34a47d4540ceb51e74bfbc51c0be4ae3bca47d4540ce458d53bebc51c022aef776a67d4540e75f819ebcbc51c0a99f3715a97d4540be9e54a0bbbc51c0bc1061b2a77d4540067f64dfbabc51c0f73c7fdaa87d45404124e8d4babc51c003756feaa87d454029b407b5babc51c0bbdc161ba97d45400c282f8dbabc51c02c7e5358a97d454030eaa408babc51c0df985423aa7d45401e7fb3deb9bc51c0a338ec63aa7d4540184cb2c4b9bc51c08b24308caa7d45408aab6f05b9bc51c07352f3b0ab7d4540",-70.949018564,42.981716773)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: shorten main block 32->22m so 7 bays space ~3.1m;
    # remaining length reassigned to caretaker ell (E) and the rear
    # piazza (documented 18x36ft: 11m long here, depth footprint-bound),
    # piazza opened with posts/door instead of a blank shed.
    s.walls(-15,7,-3,6,0,6.6); s.roof_gable(-15,7,-3,6,6.6,9.4,axis='u',over=0.35)
    s.walls(7,20,-2,5,0,5.2); s.roof_gable(7,20,-2,5,5.2,7.4,axis='u',over=0.3)
    s.walls(-13,-2,-6,-3,0,3.0); s.roof_shed_v(-13,-2,-6,-3,2.7,3.9,over=0.25)
    F=((-15,6),(7,6)); Bk=((7,-3),(-15,-3)); Lf=((-15,-3),(-15,6))
    # 7 regular bays; left windows shorter, right (1752 addition) longer
    for t in (0.07,0.21,0.36):
        s.win(F,t,0.95,1.0,3.0); s.win(F,t,0.95,3.9,5.9)
    for t in (0.64,0.93):
        s.win(F,t,0.95,0.7,3.3); s.win(F,t,0.95,3.7,6.1)
    s.win(F,0.5,1.15,0.6,3.0,'door'); s.win(F,0.5,0.95,3.9,5.9)
    s.win(F,0.79,1.1,0.6,3.3,'door'); s.win(F,0.79,0.95,3.7,6.1)  # second door on its own bay
    for t in (0.2,0.5,0.8): s.win(Bk,t,0.9,0.8,2.8); s.win(Bk,t,0.9,3.7,5.7); s.win(Lf,t,0.9,1.0,3.0); s.win(Lf,t,0.9,3.9,5.9)
    for t in (0.25,0.5,0.75): s.win(((7,5),(20,5)),t,0.85,1.0,2.8); s.win(((7,5),(20,5)),t,0.85,3.4,5.0)
    s.win(((20,5),(20,-2)),0.5,0.85,1.0,2.8); s.win(((20,5),(20,-2)),0.5,0.85,3.4,5.0)
    # piazza: posts, rail, door and windows on rear face
    for u in (-12.6,-9.5,-6.4,-3.3): s.column(u,-6.05,0.2,2.7,0.09)
    s.rail(((-12.8,-6.05),(-2.2,-6.05)),0.2,1.0,n=14)
    s.win(((-2,-6),(-13,-6)),0.5,1.05,0.2,2.6,'door')
    for t in (0.18,0.82): s.win(((-2,-6),(-13,-6)),t,0.85,0.9,2.5)
    s.band(-15,7,-3,6,6.25,6.6,mat='trim',off=0.1); s.band(-15,7,-3,6,0,0.6,mat='accent',off=0.06)
    s.chimney(-10,1.5,7.8,10.6,w=1.2,mat='accent'); s.chimney(2,1.5,7.8,10.6,w=1.2,mat='accent')
    for u in (-11,-4,3): s.dormer(u,4.6,'N',6.9,w=1.1,h=1.4,depth=1.7)
    for u in (-8,0): s.dormer(u,-1.6,'S',6.9,w=1.1,h=1.4,depth=1.7)
    s.box(-5.5,-2.5,6,7.3,3.25,3.5,mat='trim'); s.column(-5.2,7.0,0.6,3.25,0.1); s.column(-2.8,7.0,0.6,3.25,0.1)
    s.steps(F,0.5,w=1.8,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.4m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
