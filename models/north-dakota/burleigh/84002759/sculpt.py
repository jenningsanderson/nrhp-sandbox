#!/usr/bin/env python3
"""Van Horn Hotel (84002759), 114 N. 3rd St., Bismarck.
Evidence read/viewed 2026-12-30: Van Horn (Prince) Hotel: 4-story steel/concrete, tapestry Hebron brick, facade (east) + south pilasters with terra-cotta capitals as cornice supports, 1/1 double-hung brick-header openings, brick string course 1st/2nd, large fixed street panes ribbed transoms, dentil cornice, 1926 north wing matching. Photo viewed (facade+south 1919). Footprint 1702m2 oversize/merged; east portion modelled.
Match: oversize/merged footprint dist 2.8m score 37.2; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='84002759'; NAME='Van Horn Hotel'; GERS='656156d5-33b6-41ee-89ca-f3d43f07f40f'
ANG=0; EAVE=14.6; TOTAL=15.6
WALL=[0.6, 0.4, 0.3, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE='brick'
ANCHOR=(-100.7882294, 46.806171)
FOOTPRINTS=[
 {"gersId": '656156d5-33b6-41ee-89ca-f3d43f07f40f', "version": 2, "outline": [[-100.788419, 46.805994], [-100.787854, 46.805987], [-100.787844, 46.806397], [-100.788407, 46.806403], [-100.788411, 46.806247], [-100.788311, 46.806246], [-100.788313, 46.806194], [-100.78841, 46.806196], [-100.788412, 46.806128], [-100.787976, 46.806123], [-100.787978, 46.806066], [-100.788418, 46.806071], [-100.788419, 46.805994]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e222f774753259c0d862b7cf2a67474075012f336c3259c02600ff942a67474064963d096c3259c0d74b530438674740003ca242753259c0ba32a83638674740a0336953753259c0c2bf081a33674740ee04fbaf733259c0f243a51133674740bf805eb8733259c09f1d705d31674740b875374f753259c04015376e3167474088f19a57753259c0e831ca332f6747401b82e3326e3259c0d6c6d8092f674740ebfd463b6e3259c07235b22b2d674740f964c570753259c084a0a3552d674740e222f774753259c0d862b7cf2a674740',-100.7882294,46.806171)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.48),X(0.96),Y(0.12),Y(0.88),0,14.6)
    s.box(X(0.48),X(0.96),Y(0.12),Y(0.88),14.6,15.5,mat='roof')

def identity(s):
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.083,1.3,0.7,3.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.250,1.3,0.7,3.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.750,1.3,0.7,3.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.917,1.3,0.7,3.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.083,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.250,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.417,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.583,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.750,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.917,1.3,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.083,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.250,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.417,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.583,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.750,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.917,1.3,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.083,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.250,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.417,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.583,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.750,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),0.917,1.3,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.100,1.2,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.300,1.2,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.500,1.2,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.700,1.2,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.900,1.2,4.6,7.2,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.100,1.2,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.300,1.2,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.500,1.2,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.700,1.2,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.900,1.2,7.9,10.5,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.100,1.2,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.300,1.2,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.500,1.2,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.700,1.2,11.2,13.8,"rect")
    s.win(((X(0.96),Y(0.12)),(X(0.48),Y(0.12))),0.900,1.2,11.2,13.8,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.100,1.2,4.6,7.2,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.300,1.2,4.6,7.2,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.500,1.2,4.6,7.2,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.700,1.2,4.6,7.2,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.900,1.2,4.6,7.2,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.100,1.2,7.9,10.5,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.300,1.2,7.9,10.5,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.500,1.2,7.9,10.5,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.700,1.2,7.9,10.5,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.900,1.2,7.9,10.5,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.100,1.2,11.2,13.8,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.300,1.2,11.2,13.8,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.500,1.2,11.2,13.8,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.700,1.2,11.2,13.8,"rect")
    s.win(((X(0.48),Y(0.88)),(X(0.96),Y(0.88))),0.900,1.2,11.2,13.8,"rect")
    s.box(X(0.94),X(0.99),Y(0.42),Y(0.58),9.0,14.8,mat='accent')

def finish(s):
    s.band(X(0.48),X(0.96),Y(0.12),Y(0.88),14.0,14.7,mat='trim',off=0.12)
    s.band(X(0.48),X(0.96),Y(0.12),Y(0.88),4.05,4.4,mat='accent',off=0.08)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.18,0.32,0.46,0.60,0.74,0.86): s.box(X(0.950),X(0.975),Y(f)-0.34,Y(f)+0.34,4.4,14.0,mat='accent')  # east pilasters
    for f in (0.56,0.68,0.80,0.92): s.box(X(f)-0.34,X(f)+0.34,Y(0.105),Y(0.132),4.4,14.0,mat='accent')  # south pilasters
    for f in (0.18,0.32,0.46,0.60,0.74,0.86): s.box(X(0.945),X(0.985),Y(f)-0.5,Y(f)+0.5,13.5,14.15,mat='trim')  # terra-cotta capitals
    s.brackets(((X(0.99),Y(0.12)),(X(0.99),Y(0.88))),14.1,n=18); s.brackets(((X(0.48),Y(0.09)),(X(0.96),Y(0.09))),14.1,n=14)  # dentil cornice
    s.box(X(0.963),X(0.99),Y(0.40),Y(0.60),10.5,14.9,mat='accent')  # vertical hotel sign board, east
    for f in (0.25,0.50,0.75): s.win(((X(0.96),Y(0.12)),(X(0.96),Y(0.88))),f,3.4,0.7,3.9)  # large fixed street panes
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 14.6m, total 15.6m from Section 7/photo proportions; Overture height 8.497349739074707.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
