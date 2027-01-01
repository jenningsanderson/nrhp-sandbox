#!/usr/bin/env python3
"""Madison National Bank (375 Main St., Madison).
Evidence: 1918 Beaux Arts Madison National Bank: three-story rectangular brick building, symmetrical limestone facade facing east on Main St, flat roof and parapet, dominated by a three-story multi-light arched window flanked by Corinthian pilasters, central double door with escutcheon/frieze/dentils, large dentiled cornice with 'Madison National Bank' frieze (lettering not modelled), alley side elevation asymmetrical with six 12-foot arched metal casements. Photos PDF is a not-digitized placeholder; form from Section 7 text only.
MATCH: Top candidate score 43.3, Overture name exactly 'Madison National Bank', 223 m2, dist 21.7 m (NRHP point offset SW); 2nd is Boone-Madison Public Library 26.3 (the bank's later use, adjacent). Identity verified by exact name + east-facing narrow facade plan 26.6x9.2 m. Address renumbered: nomination 157 Main St vs record 375 Main St - flagged, not a different building.
Frame u at 152.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000779"; NAME='Madison National Bank'; GERS="59de5a41-9462-41d4-82ae-f261f84e90d9"
ANG=152.1; EAVE=11.0; TOTAL=12.2
WALL=[0.48, 0.26, 0.20, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.13, 0.16, 0.19, 1]; TEXTURE="brick"  # brick body; limestone only on facade slab (trim)
ANCHOR=(-81.82239986666666, 38.0641589)
FOOTPRINTS=[
 {'gersId': '59de5a41-9462-41d4-82ae-f261f84e90d9', 'version': 1, 'outline': [[-81.822519, 38.0642642], [-81.8225673, 38.0641901], [-81.8223912, 38.064117], [-81.82238, 38.0641338], [-81.8222907, 38.0640967], [-81.822251, 38.0641516], [-81.822519, 38.0642642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ac55bb26a47454c0dca62ecf39084340941051f1a47454c00d1d9661370843402a21b30ea27454c00f0f61fc340843409b38b9dfa17454c0bbc84e893508434084132c69a07454c009241752340843409c86a8c29f7454c038fe9f1e36084340ac55bb26a47454c0dca62ecf39084340",-81.82239986666666,38.0641589)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-11.9,14.6,-5.4,3.8,0,11.0)  # three-story BRICK block; east/SE (u-) end is limestone Main St facade (judge orientation fix)
    s.box(-11.9,14.6,-5.4,3.8,10.85,11.05,mat='roof')  # flat roof
    s.walls(-11.9,14.6,-5.4,3.8,11.0,11.7)  # parapet
    s.walls(-12.3,-11.9,-5.4,3.8,0,11.7,mat='trim')  # limestone facade, east/SE (u-) end ONLY (panelized walls, no single-quad mis-sort)
    # openings/features

    _seg=((-12.3,-5.4),(-12.3,3.8)); _aa,_bb=s.T(*_seg[0]),s.T(*_seg[1])
    _arch=lambda w,h0,h1:[(-.5,h0),(.5,h0),(.5,h1-w/2)]+[(0.5*math.cos(math.pi*i/8),h1-w/2+w/2*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,h1-w/2)]
    s.B.poly(_aa,_bb,0.5,3.7,_arch(3.7,3.1,10.55),'trim',0.06); s.B.poly(_aa,_bb,0.5,3.4,_arch(3.4,3.2,10.4),'accent',0.10)  # three-story arch, custom outline (no pale fan)
    W(((-12.3,-5.4),(-12.3,3.8)),[0.5],1.9,0,3.0,'door')  # central double door
    for v in (-4.4,2.8):
        s.box(-12.6,-12.3,v-0.35,v+0.35,0,11.0,mat='trim'); s.box(-12.68,-12.24,v-0.52,v+0.52,10.15,11.0,mat='trim')  # Corinthian pilasters + capitals
    for v in (-1.95,-0.8,0.35): s.box(-12.42,-12.34,v-0.045,v+0.045,3.2,10.1,mat='trim')  # great-arch multi-light vertical subdivision
    for h in (5.0,6.9,8.7): s.box(-12.42,-12.34,-2.45,0.85,h,h+0.09,mat='trim')  # great-arch horizontal lights
    W(((-11.9,3.8),(14.6,3.8)),[0.14,0.30,0.46,0.62,0.78,0.92],1.5,1.2,4.85,'arch')  # six 12-foot arched casements, SOUTH (v+) alley elevation
    W(((-11.9,3.8),(14.6,3.8)),[0.14,0.30,0.46,0.62,0.78,0.92],1.2,7.6,10.2)  # alley-side upper windows, stone sills (rect trim)
    W(((14.6,-5.4),(-11.9,-5.4)),[0.15,0.35,0.55,0.75,0.92],1.2,2.0,4.6); W(((14.6,-5.4),(-11.9,-5.4)),[0.15,0.35,0.55,0.75,0.92],1.2,6.2,8.8)  # north side INFERRED (text-only, photos not digitized)
    W(((14.6,3.8),(14.6,-5.4)),[0.3,0.7],1.2,2.0,4.6); W(((14.6,3.8),(14.6,-5.4)),[0.3,0.7],1.2,6.2,8.8)  # rear/river (u+) elevation INFERRED
    # materials/refinement

    s.band(-11.9,14.6,-5.4,3.8,10.55,11.0,mat='trim',off=0.10)  # dentiled cornice
    s.band(-12.3,-11.9,-5.4,3.8,3.05,3.35,mat='trim',off=0.06)  # acanthus band 1st/2nd story, facade
    s.band(-12.3,-11.9,-5.4,3.8,6.9,7.15,mat='trim',off=0.06)  # recessed-cross band 2nd/3rd story
    s.box(-12.55,-12.3,-1.25,-0.35,3.35,4.15,mat='trim')  # escutcheon above door
    s.box(-12.5,-12.3,-5.2,3.6,11.0,11.55,mat='trim')  # name frieze band (lettering not modelled)
    for v in (-4.7,3.1): s.box(-12.52,-12.3,v-0.45,v+0.45,11.02,11.53,mat='accent')  # floral end panels (dark inset)
    for t in (0.16,0.84): s.win(((-12.3,-5.4),(-12.3,3.8)),t,0.85,9.3,10.15,'disc',mat='trim')  # floral spandrel discs above arch
    s.brackets(((-12.3,-5.4),(-12.3,3.8)),10.55,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0 m / total 12.2 m (parapet/cornice) from three stories with 12-foot side arches in Section 7; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
