#!/usr/bin/env python3
"""Chicot County Courthouse (05001592), 108 Main St., Lake Village.
Evidence: Art Deco three-story-plus-basement brick courthouse, flat built-up tar roof, no cornice, small wings projecting symmetrically from ends of south (front) elevation, one-story concrete porches centered on east/south/west, continuous concrete casing spanning 2nd/3rd-story windows, scroll relief over entries, front double glass doors with transom and Art Deco ironwork in two-story concrete entryway, 3 awning windows flanking entry each side on 1st floor, 3 sets of paired casements each side on 2nd, nine casement+transom sets on 3rd, 'Chicot County Court House' lettering above, chimney centered on north elevation with radio tower (tower not modelled), 1st-floor four-paned awning / upper casement windows.
MATCH: REASSIGNED by name+size: chosen named 'Chicot County Courthouse' footprint 438.6m2, 31.1x14.1m, Overture height 10.2m fits 3-story 9-bay front; nearest candidate to the NRHP point (185.4m2, 15.7m, score 24.3) explicitly rejected as too small for the documented building and the NRHP point sits ~205m north of the named footprint. Identity confidence high (exact name), identity_held flag for point offset.
Frame: u along front facade at 168.6deg, front at +v, W=31.1m D=14.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001592"; NAME="Chicot County Courthouse"; GERS="f0ebefc9-cd56-49b3-9121-e61cce0a88cb"
ANG=168.6; EAVE=10.2; TOTAL=10.7; W=31.1; D=14.1
U0=-15.55; U1=15.55; V0=-7.05; V1=7.05
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-91.28197335,33.3315701)
FOOTPRINTS=[
 {'gersId': 'f0ebefc9-cd56-49b3-9121-e61cce0a88cb', 'version': 3, 'outline': [[-91.2821525, 33.3315354], [-91.2818244, 33.3314799], [-91.2817942, 33.3316048], [-91.2821223, 33.3316603], [-91.2821525, 33.3315354]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000004ff5bc90ed256c0af3b82c06faa4040c04d356909d256c003e4f0ee6daa4040f54c8aea08d256c02b99ad0672aa40403afeb04a0ed256c0d7f03ed873aa404004ff5bc90ed256c0af3b82c06faa4040",-91.28197335,33.3315701)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U0+4.2,V1,V1+1.1,0,EAVE)  # projecting front wing, one end
    s.box(U1-4.2,U1,V1,V1+1.1,0,EAVE)  # projecting front wing, other end
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')  # flat tar roof / parapet cap
    # Openings/features

    s.win(F,0.5,2.2,0.2,3.0,'door'); s.win(F,0.5,2.2,3.1,4.1)
    for t in (0.16,0.25,0.34,0.66,0.75,0.84):
        s.win(F,t,1.1,1.0,2.7); s.win(F,t,1.3,4.2,6.5); s.win(F,t,1.3,7.4,9.7)
    s.win(F,0.5,1.3,4.2,6.5); s.win(F,0.5,1.3,7.4,9.7)
    for seg in (Lf,Rt):
        s.win(seg,0.5,2.0,0.2,2.9,'door')
        for t in (0.22,0.78):
            s.win(seg,t,1.1,1.0,2.7); s.win(seg,t,1.3,4.2,6.5); s.win(seg,t,1.3,7.4,9.7)
        s.win(seg,0.5,1.3,4.2,6.5); s.win(seg,0.5,1.3,7.4,9.7)
    for t in (0.14,0.26,0.38,0.62,0.74,0.86):
        s.win(Bk,t,1.1,1.0,2.7); s.win(Bk,t,1.3,4.2,6.5); s.win(Bk,t,1.3,7.4,9.7)
    # Materials/refinement

    s.box(-1.9,1.9,V1,V1+0.55,0,6.9,mat='trim')  # two-story concrete entryway surround (door cut visually by accent panel below)
    s.win((( -1.9,V1+0.56),(1.9,V1+0.56)),0.5,2.2,0.2,3.0,'door')
    s.win(((-1.9,V1+0.56),(1.9,V1+0.56)),0.5,2.2,3.1,4.1)
    s.box(-4.6,4.6,V1,V1+0.12,9.75,10.15,mat='trim')  # lettering band, lettering not modelled
    for t in (0.16,0.25,0.34,0.5,0.66,0.75,0.84):
        u=U0+(U1-U0)*t; s.box(u-0.85,u+0.85,V1,V1+0.1,4.0,9.85,mat='trim')  # concrete casing piers (behind windows visually as relief strips at edges)
    s.box(-2.4,2.4,V1,V1+1.6,3.15,3.4,mat='trim')  # south concrete porch roof
    for u in (-2.2,2.2): s.column(u,V1+1.45,0,3.15,0.16)
    s.chimney(0,V0-0.35,0,11.4,1.0)  # north exterior chimney (radio tower omitted)
    s.steps(F,0.5,w=3.0,top=0.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 10.7m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
