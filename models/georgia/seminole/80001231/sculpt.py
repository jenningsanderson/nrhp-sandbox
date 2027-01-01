#!/usr/bin/env python3
"""Seminole County Courthouse (80001231), Courthouse Sq., Donalsonville, Georgia.
Evidence: 1922 Beaux Arts/Classical, two-story rectangular central core flanked by wings, rear addition, brick with limestone trim; projecting Ionic tetrastyle entrance, columns two full stories, entablature lettered 'Seminole County Courthouse', balustrade with clock centered over entrance, Latin inscriptions flanking clock, round-arched entrance and double windows beside it with foliate arch decoration and swagged garlands above, other windows flat-arched with emphasized keystones/end voussoirs, circular tablets with sculptured Indian heads beside columns on second story. Photos PDF NOT digitized - text-only model.
MATCH: Chosen name-exact candidate score 76.9, dist 3.1m, area 836.5m2, margin 48.2 over Sheriff's Office neighbour (rejected: different named building). Footprint is irregular core+wings+rear addition, modelled as three sub-blocks approximating outline, not a filled rectangle.
Frame: u at -90.5deg, explicit dimensions/features from evidence; no generator."""
import sys
from pathlib import Path
REF="80001231"; NAME="Seminole County Courthouse"; GERS="1b9c2b19-7706-4153-9eb8-70d62f7a6085"
ANG=-90.5; EAVE=9.0; TOTAL=10.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-84.88488520,31.04188178)
FOOTPRINTS=[{'gersId': '1b9c2b19-7706-4153-9eb8-70d62f7a6085', 'version': 1, 'outline': [[-84.8847491, 31.0420714], [-84.8850676, 31.0420737], [-84.8850685, 31.0419811], [-84.885042, 31.0419809], [-84.8850426, 31.0419195], [-84.8849356, 31.0419187], [-84.884935, 31.0419809], [-84.884896, 31.0419806], [-84.8848977, 31.041813], [-84.8849572, 31.0418134], [-84.8849577, 31.0417659], [-84.8848991, 31.0417655], [-84.8848998, 31.0416987], [-84.8848125, 31.0416981], [-84.8848119, 31.0417535], [-84.8847585, 31.0417531], [-84.8847579, 31.0418151], [-84.8847335, 31.041843], [-84.8847319, 31.0420047], [-84.8847498, 31.0420048], [-84.8847491, 31.0420714]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000966ab0ba9f3855c0d118f730c50a3f40f32f93f2a43855c08f858d57c50a3f40118e59f6a43855c0d48cfb45bf0a3f4088653387a43855c0808ea042bf0a3f4047a4b789a43855c08e90813cbb0a3f403c44edc8a23855c04197152fbb0a3f407d0569c6a23855c0808ea042bf0a3f401e17d522a23855c00311983dbf0a3f408f73f629a23855c0338cbb41b40a3f4006178623a33855c0d9887148b40a3f40faf59e25a33855c08896862bb10a3f40a1b0d52fa23855c0e199d024b10a3f402a4fc532a23855c025c918c4ac0a3f40e3a59bc4a03855c02bce07baac0a3f40256717c2a03855c058fe7c5bb00a3f40ea961de29f3855c0b201c754b00a3f402b5899df9f3855c09efaf664b40a3f403d0b42799f3855c008910c39b60a3f40970e8c729f3855c03ec7ecd1c00a3f401f09a0bd9f3855c068469ad3c00a3f40966ab0ba9f3855c0d118f730c50a3f40",-84.88488520,31.04188178)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-14,20,-1.5,14.5,0,EAVE)            # east main core (front +v)
    s.walls(-21,-11,-17.5,-1.5,0,8.2)          # north-west wing
    s.walls(-11,-4,-15.5,-4.5,0,8.2)           # west wing (courtyard gap kept)
    # stage-5: low hips tucked behind cornice/parapet (judge: roofs overwhelmed core)
    s.roof_hip(-14,20,-1.5,14.5,EAVE,9.55,6.5,over=0.15)
    s.roof_hip(-21,-11,-17.5,-1.5,8.2,8.85,4.5,over=0.2)
    s.roof_hip(-11,-4,-15.5,-4.5,8.2,8.85,3.5,over=0.2)

    F=((-14,14.5),(20,14.5)); Bk=((20,-1.5),(-14,-1.5))
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(F,t,1.7,1.0,3.6,'arch'); s.win(F,t,1.5,5.0,7.8)
    s.win(F,0.5,2.2,0.2,3.8,'arch')            # round-arched entrance
    for t in (0.42,0.58): s.win(F,t,1.8,1.0,3.6,'arch'); s.win(F,t,1.6,5.0,7.8)
    for t in (0.15,0.35,0.65,0.85):
        s.win(Bk,t,1.2,1.2,3.4); s.win(Bk,t,1.2,5.0,7.6)
    for seg in (((-21,-1.5),(-11,-1.5)),((-11,-4.5),(-4,-4.5))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.2,1.2,3.4); s.win(seg,t,1.2,5.0,7.4)

    # stage-5: portico pulled into facade on a floor, integrated not floating
    s.box(-3.4,9.4,14.5,16.8,0,0.45,mat='trim')                # portico floor
    for u in (-1.5,1.0,5.0,7.5): s.column(u,15.9,0.45,8.6,0.5) # Ionic tetrastyle
    s.box(-3.2,9.2,14.2,16.7,8.6,9.5,mat='trim')               # entablature
    s.box(-3.2,9.2,16.3,16.65,9.5,10.4,mat='trim')             # balustrade
    s.win(((-3.2,16.68),(9.2,16.68)),0.5,1.6,9.5,10.4,'disc')  # clock, legible
    s.box(-13.5,-4.5,14.5,14.62,8.15,8.75,mat='trim')          # inscription bands
    s.box(10.5,19.5,14.5,14.62,8.15,8.75,mat='trim')
    for u in (-3.8,9.8): s.win(((u-0.8,14.55),(u+0.8,14.55)),0.5,1.35,5.5,6.85,'disc')  # tablets
    s.band(-14,20,-1.5,14.5,8.5,9.2,mat='trim',off=0.22)       # strong cornice/parapet
    s.band(-21,-11,-17.5,-1.5,7.85,8.25,mat='trim',off=0.16)
    s.band(-11,-4,-15.5,-4.5,7.85,8.25,mat='trim',off=0.16)
    for seg in (((-21,-17.5),(-21,-1.5)),((-4,-15.5),(-4,-4.5))):  # wing-end bays
        for t in (0.3,0.7): s.win(seg,t,1.2,1.2,3.4); s.win(seg,t,1.2,5.0,7.4)
    s.band(-14,20,-1.5,14.5,4.35,4.6,mat='trim',off=0.07)
    s.steps(((-1,16.85),(7,16.85)),0.5,w=5.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.4m (stage-5 low hips behind parapet; clock balustrade top) from nomination/photo proportion; Overture height None.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ga2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
