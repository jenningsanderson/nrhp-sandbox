#!/usr/bin/env python3
"""Crook House, 314 E. 21st St., Cheyenne (79002612).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; photos viewed).
Queen Anne, faces south on 21st St: projecting gabled bay, pedimented
hip-roofed veranda, substantial square tower with pyramidal roof and
ornate finial, asymmetrical balanced massing, blue-and-white clapboard,
wood-shingle roofs, stylized fan in front-gable pediment and blind
circular arch on tower, windows bordered with small square lights.
Three outbuildings: large two-story 1885 carriage house (stalls, grain
bin, servants quarters), small one-story coal house, chicken house
reworked as covered patio (no defensible footprint, unmodelled).
Match: top candidate d953b898 v1 named Crook House, 387.4 m2, dist
0.9 m, score 64.1, outline approx 15.6x24.9 m -- oversize for the house
alone, so house + rear wing fill it and footprintProblem is too-big /
one-of-several; carriage e7d7875d v2 114.1 m2 and coal 68fa2c2a v1
32.3 m2 modelled with it (Governor's Mansion candidate excluded).
ANG=25: u NE, v NW; south front at low v.
Anchor is the footprint ring vertex-mean, never NRHP point.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': 'd953b898-8a57-43bf-bb28-0728967cc280', 'version': 1, 'outline': [[-104.8143763, 41.1390512], [-104.8145441, 41.138991], [-104.8144163, 41.1387891], [-104.8142484, 41.1388494], [-104.8143763, 41.1390512]]}, {'gersId': 'e7d7875d-ae69-410c-80f5-d757c7454663', 'version': 2, 'outline': [[-104.814616, 41.139042], [-104.814751, 41.138995], [-104.814705, 41.13892], [-104.81457, 41.138968], [-104.814616, 41.139042]]}, {'gersId': '68fa2c2a-433b-4a7e-886f-fde24b046fc4', 'version': 1, 'outline': [[-104.8146479, 41.1389341], [-104.8146129, 41.138886], [-104.8145468, 41.1389132], [-104.8145706, 41.1389458], [-104.8146036, 41.1389322], [-104.8146149, 41.1389478], [-104.8146479, 41.1389341]]}]
REF="79002612"; NAME='Crook House'
GERS="d953b898-8a57-43bf-bb28-0728967cc280"
WALL=[0.6, 0.7, 0.82, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.16, 0.2, 0.3, 1]
TEXTURE="clapboard"
ANCHOR=(-104.8145588, 41.1389403)
WKB="01030000000100000005000000cdc8c5bd1e345ac01a3c026ecc91444096a9937d21345ac01bb80375ca91444014758b651f345ac048c55ad7c3914440803452a51c345ac0dc0830d1c5914440cdc8c5bd1e345ac01a3c026ecc914440"
ANG=25
NOTE='Stage-5 fix: one-story hip-capped projecting bay, continuous pedimented veranda, squared tower/large finial, low-relief fan/blind arch, square-light borders, legible carriage stalls/loft; PARTIAL one-of-several (chicken house/patio unmodelled, no defensible footprint), held pending re-judge.'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def rect(s,r,h0,h1,mat="wall",cap=None):
    s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],h0,h1,mat=mat,cap=cap)

EAVE=6.8; TOTAL=12.8
MAIN=(5.0,18.0,-20.0,-7.0); BAY=(5.0,10.5,-21.0,-15.5)
TOWER=(12.3,16.0,-21.2,-17.0); REAR=(7.0,17.0,-7.0,4.5)
CARR=(-11.9,0.5,3.1,12.2); COAL=(-6.5,-1.0,-3.2,2.4)
def build(stage=3):
    s=sculptor(11,-8)
    # Stage 1 massing: main block + rear wing, projecting front gabled
    # bay, square tower/pyramid, hip veranda, carriage + coal houses.
    rect(s,MAIN,0,EAVE); s.roof_gable(*MAIN,EAVE,10.0,axis="v")
    rect(s,REAR,0,6.0); s.roof_gable(*REAR,6.0,9.0,axis="v")
    if stage>=5:
        # Photo 1: steep front-gable wing set back at main front plane,
        # one-story canted projecting bay in front with its own hip cap.
        rect(s,(5.0,10.5,-20.0,-15.5),0,7.2)
        s.roof_gable(5.0,10.5,-20.0,-15.5,7.2,10.6,axis="v")
        s.prism([(5.0,-20.0),(5.7,-21.15),(9.8,-21.15),(10.5,-20.0)],0,3.7)
        s.roof_hip(5.25,10.25,-21.35,-19.85,3.7,4.55,1.15)
        s.cone(7.75,-20.0,0.2,10.45,11.7,mat="trim",seg=8)  # gable spire
    else:
        rect(s,BAY,0,7.2); s.roof_gable(*BAY,7.2,10.6,axis="v")
    rect(s,TOWER,0,9.0)
    if stage>=5:  # square tower cap + enlarged ornate finial
        s.pyramid(14.15,-19.1,1.95,2.2,9.0,12.05)
        s.cyl(14.15,-19.1,0.3,11.95,12.3,mat="trim",seg=8)
        s.cone(14.15,-19.1,0.34,12.25,TOTAL,mat="trim",seg=8)
    else:
        s.pyramid(14.15,-19.1,2.2,2.35,9.0,12.2)
        s.cone(14.15,-19.1,0.16,12.2,TOTAL,mat="trim",seg=6)  # finial
    s.box(10.5,19.0,-21.6,-18.4,0,0.5,"trim")         # veranda deck
    if stage>=5:  # one continuous pedimented hip veranda
        s.roof_hip(10.4,19.1,-21.7,-18.3,3.4,4.75,0.85)
        s.roof_gable(12.7,15.6,-21.75,-20.5,4.05,5.0,axis="v",over=0.12)
    else:
        s.roof_hip(10.5,19.0,-21.6,-18.4,3.4,4.6,1.4)
    rect(s,CARR,0,5.2); s.roof_gable(*CARR,5.2,7.8,axis="u")
    rect(s,COAL,0,2.8); s.roof_shed_v(*COAL,2.8,3.5)
    if stage<2: return s
    # Stage 2 openings: bay windows, tower/veranda, side windows,
    # carriage stall doors and loft windows, coal door.
    for u in (6.2,7.75,9.3):
        win(s,u,-21.15 if stage>=5 else -21.0,1.05,1.1,3.4,face="S")
    for u in (6.6,8.9):
        win(s,u,-20.0 if stage>=5 else -21.0,1.0,4.4,6.6,face="S")
    win(s,7.75,-20.0 if stage>=5 else -21.0,0.9,7.6,9.2,"arch",face="S")
    win(s,5.0,-18.2,1.0,1.2,3.4,face="W"); win(s,5.0,-18.2,1.0,4.4,6.6,face="W")
    win(s,14.15,-21.2,1.1,0.4,2.9,"door",face="S")    # entrance under tower
    win(s,14.15,-21.2,1.0,4.4,6.6,face="S"); win(s,14.15,-21.2,0.9,7.4,8.7,"arch",face="S")
    for u in (11.2,17.2):
        win(s,u,-20.0,1.0,1.2,3.4,face="S"); win(s,u,-20.0,1.0,4.4,6.6,face="S")
    for u in (11.0,13.0,15.0,17.0,18.7):
        s.column(u,-21.3,0.5,3.4,r=0.1)
    s.rail(((10.7,-21.35),(18.8,-21.35)),0.5,1.35,n=14)
    for v in (-14.0,-10.0,-4.0,0.0):
        win(s,18.0 if v<-7 else 17.0,v,1.0,1.3,3.4,face="E")
        win(s,18.0 if v<-7 else 17.0,v,1.0,4.3,6.2,face="E")
    for v in (-12.0,-6.0,0.0):
        win(s,5.0 if v<-7 else 7.0,v,1.0,1.3,3.4,face="W")
        win(s,5.0 if v<-7 else 7.0,v,1.0,4.3,6.2,face="W")
    for u in (9.0,12.0,15.0):
        win(s,u,4.5,1.0,1.3,3.4,face="N"); win(s,u,4.5,1.0,4.2,5.7,face="N")
    s.chimney(9.0,-10.0,8.0,10.6); s.chimney(15.0,-2.0,7.5,9.8)
    for u in (-9.5,-5.5,-1.5):
        win(s,u,3.1,2.4,0.1,3.1,"door",face="S")      # carriage stalls
        win(s,u,3.1,0.9,3.9,5.0,face="S")
    for v in (5.5,9.5):
        win(s,0.5,v,0.9,1.4,3.2,face="E"); win(s,-11.9,v,0.9,1.4,3.2,face="W")
    win(s,-3.7,-3.2,1.1,0.1,2.3,"door",face="S")
    if stage<3: return s
    # Stage 3 materials: white trim bands, fan/blind-arch discs,
    # shingle gable panels, veranda pediment + brackets.
    for r,h in ((MAIN,EAVE),(BAY,7.2),(TOWER,9.0),(REAR,6.0),(CARR,5.2)):
        s.band(*r,h-0.42,h,mat="trim",off=0.09)
        s.band(*r,0,0.55,mat="trim",off=0.07)
    if stage<5:
        win(s,7.75,-21.08,0.85,8.15,9.0,"disc",mat="trim",face="S")   # fan
        win(s,14.15,-21.28,0.8,7.7,8.5,"disc",mat="trim",face="S")    # blind arch
    s.box(5.6,9.9,-21.12,-20.95,6.75,7.2,"accent")    # shingle gable band
    s.box(12.7,15.6,-21.32,-21.15,6.85,7.3,"accent")
    s.box(13.2,16.2,-21.75,-21.45,3.4,4.15,"trim")    # veranda pediment
    s.brackets(((10.7,-21.45),(18.8,-21.45)),3.4,n=10)
    s.brackets(((5.2,-21.15),(10.3,-21.15)),7.2,n=7)
    if stage<5: return s
    # Stage 5: low-relief fan/blind arch (trim surround, recessed field),
    # small-square-light borders, veranda frieze/columns/rail returns,
    # carriage stall frames + loft door. Chicken house/patio remains
    # unmodelled: no defensible footprint (explicit partial).
    win(s,7.75,-20.06,0.78,8.05,8.95,"arch",mat="trim",face="S")
    win(s,7.75,-20.1,0.5,8.2,8.8,"arch",mat="accent",face="S")
    win(s,14.15,-21.26,0.75,7.6,8.55,"arch",mat="trim",face="S")
    win(s,14.15,-21.3,0.48,7.75,8.4,"arch",mat="wall",face="S")
    for u,v,h0,h1 in [(6.2,-21.22,1.1,3.4),(7.75,-21.22,1.1,3.4),(9.3,-21.22,1.1,3.4),
                      (6.6,-20.07,4.4,6.6),(8.9,-20.07,4.4,6.6),(14.15,-21.27,4.4,6.6)]:
        for du in (-0.62,0.62):
            for h in (h0+0.25,h0+0.85,h0+1.45,h1-0.25):
                s.box(u+du-0.09,u+du+0.09,v-0.05,v+0.05,h-0.09,h+0.09,"trim")
        for du in (-0.35,0.0,0.35):
            s.box(u+du-0.09,u+du+0.09,v-0.05,v+0.05,h1+0.02,h1+0.2,"trim")
    s.box(10.45,19.05,-21.68,-21.5,3.02,3.42,"trim")   # veranda frieze
    s.brackets(((10.6,-21.6),(18.9,-21.6)),3.05,n=14)
    for u in (10.8,12.4,14.15,15.9,17.5,18.8):
        s.column(u,-21.45,0.5,3.4,r=0.13)
        s.cyl(u,-21.45,0.19,2.75,3.0,mat="trim",seg=8)  # turned collar
    s.rail(((10.65,-21.45),(10.65,-18.6)),0.5,1.35,n=5)
    s.rail(((18.85,-21.45),(18.85,-18.6)),0.5,1.35,n=5)
    for u in (-9.5,-5.5,-1.5):  # carriage stalls: frames, rails, loft
        s.box(u-1.32,u+1.32,2.98,3.14,3.08,3.32,"trim")
        s.box(u-1.32,u-1.12,2.98,3.14,0.05,3.15,"trim")
        s.box(u+1.12,u+1.32,2.98,3.14,0.05,3.15,"trim")
        s.box(u-1.15,u+1.15,2.96,3.1,1.45,1.62,"trim")
        win(s,u,3.02,0.95,3.85,5.05,"arch",mat="trim",face="S")
        win(s,u,3.0,0.7,3.95,4.95,"arch",face="S")
    win(s,-5.5,3.0,1.2,3.35,4.9,"door",face="S")       # hayloft door
    s.brackets(((-11.7,2.95),(0.3,2.95)),5.2,n=12)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
