#!/usr/bin/env python3
"""Pond-Kelly House (100003031), 535 E Palace Ave., Santa Fe.
Evidence read/viewed: 1925 Meem & McCormick Spanish Revival split-level house, rectangular east-west axis set back ~150 ft north of E. Palace Ave. into a steep hill, four floor levels. West end one-story horizontal slab (living room with French doors to south terrace, library/kitchen); east end vertical slab with basement garage and two bedroom floors above, east facade with shiplap half-timber-pattern double garage door, red sandstone stairs, iron handrail. Beige/white stucco, sharp corners, brick coping and brick dentil cornice, flat roofs, tall chimney, wood double-hung/casement windows, masonry wall and garden pavilion south on lawn (structures), guest apartment behind/north of main house (second contributing building). Nomination aerial (p.29) shows main roof north of lawn within red boundary, driveway east. Photos 1-14 viewed in Text PDF (main/west/east facades, terrace, pavilion, guest apartment, dentil cornice, handrail).
MATCH: Chosen GERS ad6d96ab-5bd2-41bf-9bf9-212106fefa93 v2 (OpenStreetMap+Microsoft ML), score 19.3, dist 20.7 m, area 289.9 m2, height 3.98 m. Top candidate 73344c67 (score 19.3, 330 m2, h5.55) rejected: on the nomination aerial it is the neighbouring house south-east of the red boundary, across the driveway. Candidate 1181c91b (661 m2 west) is the 531/533 E. Palace compound west of the boundary. Chosen footprint sits north of the lawn/pavilion inside the boundary, long axis ESE matching the aerial roof, with the guest-apartment footprint (1135454b, 164 m2) behind it to the north-east, not modelled as part of the main house. NRHP point (35.685418,-105.928394) matches the 535 E. Palace Ave. geocode; Palace Ave. curves south-east here, so the point is not erroneous. Identity provisional: scores tie and height is west-slab scale.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.0m at -34.7deg, v depth 15.5m, centre offset (1.56,-2.57) from anchor; front/entry side per door spec in build().
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='100003031'; NAME='Pond-Kelly House'; GERS='ad6d96ab-5bd2-41bf-9bf9-212106fefa93'
ANG=-34.7; EAVE=7.5; TOTAL=8.0; W=23.0; D=15.5; CU=1.56; CV=-2.57
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.55, 0.3, 0.2, 1]; TEXTURE='stucco'; TRIM=[0.38, 0.30, 0.22, 1]
ANCHOR=(-105.9283043,35.68569481666667)
FOOTPRINTS=[
 {'gersId': 'ad6d96ab-5bd2-41bf-9bf9-212106fefa93', 'version': 2, 'outline': [[-105.9283802, 35.685775], [-105.9284389, 35.6856482], [-105.9282157, 35.68558], [-105.9281676, 35.6856838], [-105.928317, 35.6857295], [-105.9283064, 35.6857524], [-105.9283802, 35.685775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000004150c9946a7b5ac00bb5a679c7d7414064f5fd8a6b7b5ac0d8c7f951c3d741408fc8d2e2677b5ac05665df15c1d741403ccd1319677b5ac0d1329c7cc4d7414089d4b48b697b5ac08333f8fbc5d74140b82a3f5f697b5ac0a69311bcc6d741404150c9946a7b5ac00bb5a679c7d74140',-105.9283043,35.68569481666667)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - west one-story slab, east three-level bedroom/garage slab
    s.walls(U0,U0+13,V0+2.3,V1-1.2,0,3.6); s.box(U0-0.12,U0+13.12,V0+2.18,V1-1.08,3.34,3.74,mat='roof')  # west horizontal slab
    s.walls(U0+13,U1,V0+1.3,V1-0.2,0,7.5); s.box(U0+12.88,U1+0.12,V0+1.18,V1-0.08,7.24,7.64,mat='roof')  # east vertical slab over basement garage
    # Stage 2: openings/features - French doors to south terrace, bedroom windows, east garage
    FW=((U0+13,V0+2.3),(U0,V0+2.3)); FE=((U1,V0+1.3),(U0+13,V0+1.3))
    BW=((U0,V1-1.2),(U0+13,V1-1.2)); BE=((U0+13,V1-0.2),(U1,V1-0.2))
    LW=((U0,V0+2.3),(U0,V1-1.2)); RE=((U1,V1-0.2),(U1,V0+1.3))
    for t in (0.25,0.5,0.75): s.win(FW,t,1.4,0.3,2.7,'door',mat='trim')  # living-room French doors
    s.win(FW,0.08,1.1,0.1,2.6,'door',mat='trim')  # entry
    for t in (0.3,0.7): s.win(FE,t,1.0,3.9,5.7,mat='trim'); s.win(FE,t,1.0,5.9,7.1,mat='trim')
    for t in (0.25,0.5,0.75): s.win(BW,t,1.0,1.0,2.6,mat='trim')
    for t in (0.3,0.7): s.win(BE,t,1.0,3.9,5.7,mat='trim'); s.win(BE,t,1.0,5.9,7.1,mat='trim')
    for t in (0.35,0.65): s.win(LW,t,1.0,1.0,2.6,mat='trim')
    s.win(RE,0.5,2.8,0.15,2.45,'door',mat='accent')  # basement double garage door, east facade
    for t in (0.28,0.72): s.win(RE,t,1.0,3.9,5.7,mat='trim'); s.win(RE,t,1.0,5.9,7.1,mat='trim')
    s.win(RE,0.5,0.9,2.7,3.5,mat='trim')
    # Stage 3: materials/refinement - brick dentil cornice bands, terrace, chimney, stairs
    s.band(U0,U0+13,V0+2.3,V1-1.2,3.28,3.56,mat='accent',off=0.07)  # brick dentil cornice, west slab
    s.band(U0+13,U1,V0+1.3,V1-0.2,7.18,7.46,mat='accent',off=0.07)  # brick dentil cornice, east block
    s.box(U0+1,U0+12,V0+0.4,V0+2.3,0,0.22,mat='accent')  # south terrace slab
    s.rail(((U0+1,V0+0.55),(U0+12,V0+0.55)),0.22,0.95,n=12)
    s.chimney(U0+14.2,V1-2.2,7.2,9.0,0.8)
    s.steps(RE,0.85,w=1.6,top=1.1,n=4)  # red sandstone stairs, east facade (approx.)

    # Stage 5: dentil cornice, half-timber garage door, French-door rhythm.
    # Guest apartment is a separate footprint (not in FOOTPRINTS) - still omitted, noted.
    for i in range(16): s.box(U0+0.4+i*0.78,U0+0.72+i*0.78,V0+2.05,V0+2.38,3.3,3.58,mat='accent')  # brick dentils, west slab
    for i in range(12): s.box(U0+13.4+i*0.78,U0+13.72+i*0.78,V0+1.05,V0+1.38,7.2,7.48,mat='accent')  # brick dentils, east block
    for t in (0.25,0.5,0.75): s.box(U0+13*t-0.85,U0+13*t+0.85,V0+2.12,V0+2.34,2.7,2.94,mat='accent')  # French-door lintels
    # half-timber pattern over east garage door (RE face, u=U1)
    for v in (V0+3.4,V0+5.9,V0+8.4): s.box(U1-0.05,U1+0.16,v-0.11,v+0.11,0.2,2.4,mat='trim')
    s.box(U1-0.05,U1+0.16,V0+2.6,V0+9.2,1.18,1.42,mat='trim')  # garage door mid rail
    s.band(U0,U0+13,V0+2.3,V1-1.2,3.34,3.66,mat='accent',off=0.1)  # stage6: brick coping (accent), roof pale
    s.band(U0+13,U1,V0+1.3,V1-0.2,7.24,7.56,mat='accent',off=0.1)  # stage6: brick coping (accent), roof pale

    # Stage 6: split-level identity; guest apartment separate footprint, still omitted.
    s.band(U0+13,U1,V0+1.3,V1-0.2,0,2.62,mat='trim',off=0.08)  # exposed basement level, east slab
    s.box(U0+12.7,U0+13.3,V0+1.1,V1-0.0,0,7.65,mat='wall')  # split-level junction pier west|east
    for i in range(5): s.box(U1+0.1,U1+1.15,V0+9.6+i*0.02,V0+11.1,0.18*i,0.18*i+0.2,mat='accent')  # red sandstone stair treads, east
    s.rail(((U1+1.05,V0+9.7),(U1+1.05,V0+11.0)),0.7,1.55,n=5)  # iron handrail
    for t in (0.25,0.5,0.75):
        for i in range(3): s.box(U0+13*t-0.55+i*0.5,U0+13*t-0.42+i*0.5,V0+2.18,V0+2.36,0.3,2.72,mat='trim')  # French-door mullions
    s.chimney(U0+14.2,V1-2.2,7.2,9.35,0.92)  # tall chimney at scale
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'West slab 3.6 m; east bedroom block 7.5 m parapet over basement garage level, from elevations/photos. Overture height 3.98 m is west-slab scale only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
