#!/usr/bin/env python3
"""Okemah Armory (98000734), 405 North 6th St., Okemah.
Evidence: Section 7 + 6 photos viewed: WPA 1935-37 one-story native stone armory 109x130ft, west barrel-roof drill hall + east flat-roof office/garage section, east facade 3 bays with parapeted centered arched recessed entry between massive pilasters, flanking bays pairs of 15-light + 10-light windows, gun-slit recessed lines, corner pilasters rising as 'towers', stone coping, fortress/Art Deco vertical emphasis. Barrel roof approximated as low gable (no barrel primitive).
MATCH: score 90 point-in-footprint; L footprint west drill 26.4x38.1m + east admin 16.4x28.8m (E-W total 42.8m vs nomination 33.2m - footprint larger, flagged). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -24.1..18.7m, v -20.6..17.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000734"; NAME='Okemah Armory'; GERS="c2a3f6da-f031-4920-a337-4e10b5f8fc72"
ANG=0; EAVE=6.0; TOTAL=8.8
U0=-24.11; U1=18.74; V0=-20.56; V1=17.64
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-96.30770376,35.43583412)
FOOTPRINTS=[{'gersId': 'c2a3f6da-f031-4920-a337-4e10b5f8fc72', 'version': 4, 'outline': [[-96.307681, 35.4359488], [-96.3076809, 35.4359934], [-96.3079691, 35.4359937], [-96.3079696, 35.4356484], [-96.3076788, 35.4356481], [-96.3076788, 35.4356887], [-96.3074975, 35.4356886], [-96.3074971, 35.4359486], [-96.307681, 35.4359488]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007026a60bb11358c07f5d972bcdb74140a5c63a0bb11358c0cc22b9a1ceb741406d2b07c4b51358c08a613da4ceb74140620a20c6b51358c00147a753c3b741400beb6b02b11358c043082351c3b741400beb6b02b11358c04edeb6a5c4b741408386fe09ae1358c0b91ee0a4c4b741405a075108ae1358c056dee929cdb741407026a60bb11358c07f5d972bcdb74140",-96.30770376,35.43583412)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,2.3,V0,V1,0,6.4)
    for i in range(10):  # segmented barrel roof, drill hall (axis v)
        fa,fb=i/10,(i+1)/10; ua,ub=U0+(2.3-U0)*fa,U0+(2.3-U0)*fb
        ha=6.4+(TOTAL-6.4)*(math.sin(math.pi*fa)**0.75); hb=6.4+(TOTAL-6.4)*(math.sin(math.pi*fb)**0.75)
        s.B.roof_quad('roof',(T(ua,V0-0.25),ha),(T(ub,V0-0.25),hb),(T(ub,V1+0.25),hb),(T(ua,V1+0.25),ha))
        for vv in (V0,V1): s.B.roof_quad('wall',(T(ua,vv),ha),(T(ub,vv),hb),(T((U0+2.3)/2,vv),6.4),(T((U0+2.3)/2,vv),6.4))
    s.walls(2.3,U1,-16.1,12.7,0,5.2); s.box(2.3,U1,-16.1,12.7,5.05,5.3,mat='roof')
    s.win(((U1,-16.1),(U1,12.7)),0.5,2.6,0.15,3.9,'arch')
    for t in (0.16,0.3,0.7,0.84): s.win(((U1,-16.1),(U1,12.7)),t,1.5,1.6,4.2)
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(F,t,1.1,2.0,5.2); s.win(Bk,t,1.1,2.0,5.2)
    for t in (0.25,0.5,0.75): s.win(Lf,t,1.1,2.0,5.2)
    s.win(((2.3,-16.1),(U1,-16.1)),0.35,3.2,0.15,3.4,'door'); s.win(((2.3,-16.1),(U1,-16.1)),0.75,3.2,0.15,3.4,'door')
    for u,v in ((U0,V0),(U0,V1),(2.3,V1),(U1,12.7),(U1,-16.1),(2.3,V0)): s.box(u-0.7,u+0.7,v-0.7,v+0.7,0,7.0,mat='wall')  # corner pilaster towers
    s.box(U1-0.4,U1+0.55,-4.6,1.0,0,6.6,mat='wall')  # entry parapet/pilaster bay
    s.win(((U1+0.55,-4.6),(U1+0.55,1.0)),0.5,2.4,0.15,3.9,'arch')
    s.band(2.3,U1,-16.1,12.7,4.85,5.2,mat='trim',off=0.1)
    #STAGE5 fix: gun-slit lines, entry pilasters, coping
    for t in (0.16,0.3,0.7,0.84): s.win(((U1,-16.1),(U1,12.7)),t,0.42,2.0,4.6)  # gun-slit recesses
    for v in (-5.6,2.0): s.box(U1-0.3,U1+0.85,v-0.65,v+0.65,0,6.9,mat='wall')  # massive entry pilasters
    s.box(U1-0.5,U1+0.95,-5.0,1.4,6.6,7.0,mat='trim')  # entry parapet coping
    for u,v in ((U0,V0),(U0,V1),(U1,12.7),(U1,-16.1)): s.box(u-0.9,u+0.9,v-0.9,v+0.9,6.9,7.25,mat='trim')  # corner tower caps
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(F,t,0.4,2.4,5.6); s.win(Bk,t,0.4,2.4,5.6)  # slit lines, drill hall ends

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
