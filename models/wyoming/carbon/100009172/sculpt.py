#!/usr/bin/env python3
"""Lora Webb Nichols House ('Heap-O-Livin'), 808 Winchell Ave,
Encampment (100009172, listed 2023).
Evidence: NPS nomination Text/Photos PDFs are NOT digitized (pdfhost
returns a placeholder image, checked 2026-12-30), so this sculpt rests
on substitute sources, labelled as such: Wyoming History News Dec 2025
article 'Heap-O-Livin' (courtesy of the nomination application by
Nancy Anderson) with a 1904 photograph of 808 Winchell Ave (Lora Webb
Nichols Collection, Grand Encampment Museum) and a doorway photo;
article facts: built 1901 by James Kyner, Forest Service rangers
Blackhall then Williams resident, Lora Webb Nichols owned 1938-1962.
1904 photo: 1.5-storey light-sided house, steep cross-gable roof,
front-facing gable wing, porch under the main eave between wing and
main block, tall narrow double-hung windows, brick chimney, picket
fence (not modelled). No Mapillary panorama coverage in Encampment;
2017 street imagery (creator toebee, CC BY-SA 4.0) does not resolve
this house. Current colour/opening detail therefore inferred from the
1904 photo and period form -- a stated gap for the judge.
Match: top candidate 7f144510 unnamed, 6.2 m from NRHP point,
10.4 (NW-SE) x 9.2 m (NE-SW), 95.7 m2, ML height 3.22 m (eave-biased),
OSM+ML. Accepted as the house (point-adjacent, house-sized, Winchell
frontage orientation matching the Willis House grid); other candidates
are outbuilding-sized or the long 2251781a structure NE. Listing has
3 contributing buildings; only the house is modelled, so
footprintProblem: one-of-several. Frame u NE along Winchell, v NW
(front v>0); origin = footprint ring vertex-mean, never NRHP point.
Stages 1-3; candidate = stage 3 byte-identical. No generic generator,
no photo textures. Pending-judge, publishable false."""
FOOTPRINTS=[{'gersId': '7f144510-74cc-4238-bcc7-48becfe41a02', 'version': 3, 'outline': [[-106.796281, 41.207034], [-106.79617, 41.206992], [-106.796121, 41.207066], [-106.796232, 41.207108], [-106.796281, 41.207034]]}]
import sys
from pathlib import Path
REF="100009172"; NAME="Lora Webb Nichols House"
GERS="7f144510-74cc-4238-bcc7-48becfe41a02"
ANG=62; EAVE=4.6; TOTAL=7.5
WALL=[0.82,0.78,0.68,1]; ROOF=[0.38,0.34,0.30,1]; ACCENT=[0.18,0.20,0.22,1]
TEXTURE="clapboard"
ANCHOR=(-106.796201, 41.20705)
WKB="01030000000100000005000000465b9544f6b25ac07d941117809a44409b030473f4b25ac04e44bfb67e9a44402aaa7ea5f3b25ac0880e8123819a4440d6011077f5b25ac0b75ed383829a4440465b9544f6b25ac07d941117809a4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
MAIN=(-4.4,4.4,-5.0,3.3)       # u NE-SW, v rear SE .. front NW
WING=(-4.4,-0.7,3.3,5.05)      # front-facing gable wing (SW portion)
PORCH=(-0.7,4.4,3.3,5.05)

def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    s.B.c=s.T(0,0)
    # Stage 1 massing: main block steep gable ridge NE-SW, front
    # cross-gable wing, porch mass with shed/hip roof.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,EAVE,mat="wall")
    s.roof_gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE,TOTAL,axis="u",over=0.45)
    s.prism([(WING[0],WING[2]),(WING[1],WING[2]),(WING[1],WING[3]),(WING[0],WING[3])],0,EAVE,mat="wall")
    s.roof_gable(WING[0],WING[1],WING[2]-1.6,WING[3],EAVE,TOTAL-0.35,axis="v",over=0.4)
    s.box(PORCH[0],PORCH[1],PORCH[2],PORCH[3],0,0.55,"trim")
    s.roof_shed_v(PORCH[0]-0.15,PORCH[1]+0.15,PORCH[2]-0.2,PORCH[3]+0.2,3.55,3.05,over=0.2)
    if stage<2: return s
    # Stage 2 openings (inferred rhythm from 1904 photo): wing front
    # paired windows + gable window; porch door + window; sides/rear.
    for u in (-3.55,-1.55):
        s.win(((u+0.42,WING[3]),(u-0.42,WING[3])),0.5,0.84,1.25,3.1,"rect")
    s.win(((-2.13,WING[3]),(-2.97,WING[3])),0.5,0.8,5.0,6.35,"rect")
    s.win(((1.15,MAIN[3]),(0.05,MAIN[3])),0.5,1.05,0.55,2.95,"door")
    s.win(((3.35,MAIN[3]),(2.25,MAIN[3])),0.5,1.0,1.25,3.1,"rect")
    for u in (1.85,):  # porch posts + rail + steps
        s.column(u-1.15,4.85,0.55,3.1,r=0.11,mat="trim")
        s.column(4.15,4.85,0.55,3.1,r=0.11,mat="trim")
    s.rail(((0.7,4.85),(4.15,4.85)),0.55,1.35,n=8)
    s.steps(((1.7,5.15),( -0.5,5.15)),0.5,w=1.7,top=0.55,n=3)
    # NE end (u=4.4) and SW end (u=-4.4) windows; rear SE windows+door.
    for v in (-3.2,0.6):
        s.win(((MAIN[1],v+0.42),(MAIN[1],v-0.42)),0.5,0.84,1.25,3.1,"rect")
        s.win(((MAIN[1],v+0.42),(MAIN[1],v-0.42)),0.5,0.84,4.9,6.2,"rect")
    for v in (-3.4,-0.4):
        s.win(((MAIN[0],v-0.42),(MAIN[0],v+0.42)),0.5,0.84,1.25,3.1,"rect")
    for u in (-3.0,0.2,3.2):
        s.win(((u-0.45,MAIN[2]),(u+0.45,MAIN[2])),0.5,0.9,1.25,3.1,"rect")
        s.win(((u-0.45,MAIN[2]),(u+0.45,MAIN[2])),0.5,0.9,4.9,6.2,"rect")
    s.chimney(2.6,-1.4,6.4,8.15,w=0.7,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: foundation band, eave frieze,
    # porch entablature, corner boards.
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,0.6,mat="trim",off=0.09)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.35,EAVE,mat="trim",off=0.14)
    s.band(WING[0],WING[1],WING[2],WING[3],0,0.6,mat="trim",off=0.09)
    s.box(PORCH[0]-0.2,PORCH[1]+0.2,PORCH[3]-0.1,PORCH[3]+0.28,2.82,3.08,"trim")
    for u in (MAIN[0],MAIN[1]):
        for v in (MAIN[2],MAIN[3]):
            s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.6,EAVE,"trim")
    return s

EAVE5=3.55; TOTAL5=7.6
def build5():
    # Stage 5 judge fix (HELD 3.20) ONLY: lower eave / steepen roof
    # to 1.5-storey proportions, remove blank frieze, shrink wing
    # gable window. No new openings/features invented; inferred
    # rhythm/porch/hue and unmodelled contributors unchanged.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    s.B.c=s.T(0,0)
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,EAVE5,mat="wall")
    s.roof_gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE5,TOTAL5,axis="u",over=0.45)
    s.prism([(WING[0],WING[2]),(WING[1],WING[2]),(WING[1],WING[3]),(WING[0],WING[3])],0,EAVE5,mat="wall")
    s.roof_gable(WING[0],WING[1],WING[2]-1.6,WING[3],EAVE5,TOTAL5-0.35,axis="v",over=0.4)
    s.box(PORCH[0],PORCH[1],PORCH[2],PORCH[3],0,0.55,"trim")
    s.roof_shed_v(PORCH[0]-0.15,PORCH[1]+0.15,PORCH[2]-0.2,PORCH[3]+0.2,3.0,2.55,over=0.2)
    # Openings: same inferred rhythm as judged, heights refit to the
    # lowered eave; wing gable window shrunk (0.55 wide, photo scale)
    for u in (-3.55,-1.55):
        s.win(((u+0.42,WING[3]),(u-0.42,WING[3])),0.5,0.84,1.15,2.95,"rect")
    s.win(((-2.28,WING[3]),(-2.82,WING[3])),0.5,0.55,4.5,5.4,"rect")
    s.win(((1.15,MAIN[3]),(0.05,MAIN[3])),0.5,1.05,0.55,2.8,"door")
    s.win(((3.35,MAIN[3]),(2.25,MAIN[3])),0.5,1.0,1.15,2.95,"rect")
    s.column(0.7,4.85,0.55,2.6,r=0.11,mat="trim")
    s.column(4.15,4.85,0.55,2.6,r=0.11,mat="trim")
    s.rail(((0.7,4.85),(4.15,4.85)),0.55,1.35,n=8)
    s.steps(((1.7,5.15),(-0.5,5.15)),0.5,w=1.7,top=0.55,n=3)
    # NE/SW ends + rear: ground windows as judged; upper windows now
    # small in the gable triangles (1.5-storey), rear upper dropped
    # into the roof slope is not invented -- rear keeps ground only
    # plus one small gable-height window pair is NOT added.
    for v in (-3.2,0.6):
        s.win(((MAIN[1],v+0.42),(MAIN[1],v-0.42)),0.5,0.84,1.15,2.95,"rect")
    s.win(((MAIN[1],-0.55),(MAIN[1],-1.15)),0.5,0.6,4.35,5.35,"rect")
    for v in (-3.4,-0.4):
        s.win(((MAIN[0],v-0.42),(MAIN[0],v+0.42)),0.5,0.84,1.15,2.95,"rect")
    s.win(((MAIN[0],-2.15),(MAIN[0],-1.55)),0.5,0.6,4.35,5.35,"rect")
    for u in (-3.0,0.2,3.2):
        s.win(((u-0.45,MAIN[2]),(u+0.45,MAIN[2])),0.5,0.9,1.15,2.95,"rect")
    s.chimney(2.6,-1.4,5.9,8.05,w=0.7,mat="wall")
    # Materials: foundation band, thin eave trim only (blank frieze
    # REMOVED per judge), porch entablature, corner boards to eave
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,0.6,mat="trim",off=0.09)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE5-0.14,EAVE5,mat="trim",off=0.1)
    s.band(WING[0],WING[1],WING[2],WING[3],0,0.6,mat="trim",off=0.09)
    s.box(PORCH[0]-0.2,PORCH[1]+0.2,PORCH[3]-0.1,PORCH[3]+0.28,2.38,2.58,"trim")
    for u in (MAIN[0],MAIN[1]):
        for v in (MAIN[2],MAIN[3]):
            s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.6,EAVE5,"trim")
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1.5-storey cross-gable house; eave 4.6 m ridge 7.5 m estimated from 1904 photo/footprint (ML height 3.22 m eave-biased); nomination not digitized, openings inferred; one-of-several (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE5,TOTAL5,
 "Stage 5 judge fix: eave lowered to 3.55 m, ridge 7.6 m, frieze removed, gable window shrunk; nomination not digitized, openings inferred; one-of-several (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
