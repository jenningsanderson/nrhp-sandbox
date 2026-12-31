#!/usr/bin/env python3
"""Baumann, Jane and Gustave, House and Studio (12000875), 409 Camino de Las Animas, Santa Fe.
Evidence read/viewed: One-story adobe house, irregular grouping of volumes at different heights, earth stucco, red-brick coping on parapets, entry projects forward/higher than flanking masses, pairs of 4/4 wood double-hung windows flanking roughly centered porch/front door, flat asphalt roofs with canales, enclosed west porch and east screened porch shed roofs, gable-roofed east addition, wood lintels/bull-nosed jambs; studio and shed north of house (separate footprint, not modelled). Text-embedded photos viewed (interiors, studio exterior); Photos PDF not digitized.
MATCH: Chosen top GERS dcb06098, score 40.0, dist 0.0, but 592m2/52m trace is a merged row along Camino de Las Animas; NRHP point at west end identifies Baumann segment - modelled western ~19m segment only, neighbours in trace excluded. Studio candidate 9780c2d6 (108m2, 9.4m north) noted, not modelled. Anchor is merged-trace vertex-mean, unverified for house segment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.7m at 173deg, v depth 5.3m, centre offset (4.2,-0.4) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='12000875'; NAME='Baumann, Jane and Gustave, House and Studio'; GERS='dcb06098-659c-4524-b586-9819487ee433'
ANG=173; EAVE=3.8; TOTAL=4.3; W=18.7; D=5.3; CU=4.2; CV=-0.4
WALL=[0.78, 0.64, 0.5, 1]; ROOF=[0.66, 0.58, 0.5, 1]; ACCENT=[0.55, 0.25, 0.2, 1]; TEXTURE='stucco'; TRIM=[0.40, 0.30, 0.20, 1]
ANCHOR=(-105.93704577826087,35.679514652173914)
FOOTPRINTS=[
 {'gersId': 'dcb06098-659c-4524-b586-9819487ee433', 'version': 1, 'outline': [[-105.9371526, 35.6794755], [-105.9371516, 35.6794876], [-105.9370903, 35.6794842], [-105.9370916, 35.6794688], [-105.9370044, 35.679464], [-105.9370031, 35.6794798], [-105.9369641, 35.6794776], [-105.9369654, 35.679461], [-105.9368794, 35.6794563], [-105.936878, 35.6794732], [-105.9368766, 35.6794731], [-105.9368717, 35.6795326], [-105.9368702, 35.6795522], [-105.9369562, 35.679557], [-105.9369578, 35.679537], [-105.9370005, 35.6795393], [-105.9369985, 35.6795625], [-105.9370857, 35.6795673], [-105.9370877, 35.6795438], [-105.9371462, 35.679547], [-105.9371422, 35.6795948], [-105.9374346, 35.6796109], [-105.9374445, 35.6794915], [-105.9371526, 35.6794755]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000180000002117e64efa7b5ac075779d0df9d641403959b44afa7b5ac0ce041e73f9d6414086f99749f97b5ac009939856f9d64140ced60b4ff97b5ac0815369d5f8d64140528d4de1f77b5ac0996725adf8d641400ab0d9dbf77b5ac075a5af31f9d64140abc14538f77b5ac0aa2e3b1ff9d64140f39eb93df77b5ac028f4fa93f8d64140f3d203d5f57b5ac0d4c78d6cf8d64140e19524cff57b5ac0154152faf8d64140d05845c9f57b5ac081817bf9f8d641401103b8b4f57b5ac06ec89aecfad6414035666daef57b5ac062760591fbd6414034322317f77b5ac04a6249b9fbd64140db2ed91df77b5ac003b68311fbd641407bf5f1d0f77b5ac062ecce24fbd64140ab798ec8f77b5ac0448b6ce7fbd6414027c34c36f97b5ac02c77b00ffcd64140f83eb03ef97b5ac08b998e4afbd6414086240e34fa7b5ac0268c6665fbd64140e52c4723fa7b5ac00d4460f6fcd64140e348b1edfe7b5ac0a8c06e7dfdd641402a543717ff7b5ac07a34d593f9d641402117e64efa7b5ac075779d0df9d64140',-105.93704577826087,35.679514652173914)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Three varied-height volumes, gabled east addition
    s.walls(U0+W*0.0,U0+W*0.42,V0+D*0.25,V0+D*1.0,0,3.9); s.box(U0+W*0.0-0.12,U0+W*0.42+0.12,V0+D*0.25-0.12,V0+D*1.0+0.12,3.62,4.12,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.42,U0+W*0.68,V0+D*0.35,V0+D*1.0,0,4.2); s.box(U0+W*0.42-0.12,U0+W*0.68+0.12,V0+D*0.35-0.12,V0+D*1.0+0.12,3.92,4.42,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.68,U0+W*1.0,V0+D*0.15,V0+D*0.95,0,3.5); s.roof_gable(U0+W*0.68,U0+W*1.0,V0+D*0.15,V0+D*0.95,3.5,4.02,axis='u',over=0.35)  # stage6: east gable addition demoted
    # Stage 2: openings/features - Paired 4/4 windows, centered porch door
    for t in (0.083, 0.25, 0.75, 0.917): s.win(F,t,0.95,1.1,2.8,'rect',mat='trim')  # stage5: wood windows, not red panels
    for t in (0.5, 0.833): s.win(Lf,t,1.05,1.1,2.8,'rect',mat='trim')  # stage6: wood side windows, not red
    for t in (0.167, 0.5, 0.833): s.win(Rt,t,1.05,1.1,2.8,'rect',mat='trim')  # stage6: wood side windows, not red
    s.win(F,0.5,1.25,0.15,3.15,'door')  # principal entry
    # Stage 3: materials/refinement - Brick coping band, porch posts, chimney
    s.band(U0+W*0.0,U0+W*0.42,V0+D*0.25,V0+D*1.0,3.48,3.82,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.42,U0+W*0.68,V0+D*0.35,V0+D*1.0,3.7800000000000002,4.12,mat='accent',off=0.09)  # coping/cornice band
    s.box(U0+W*0.37,U0+W*0.63,V1,V1+1.7,2.8200000000000003,3.1,mat='roof')  # portal/portale roof
    for i in range(3): s.column(U0+W*0.37+i*W*0.13,V1+1.45,0,2.8200000000000003,0.12)  # portal posts
    s.box(U0+W*0.37,U0+W*0.63,V1,V1+1.7,0,0.16,mat='accent')  # portal floor/banco slab
    s.chimney(U0+W*0.3,V0+D*0.6,3.6,4.7,0.72,mat='wall')
    for t in (0.16,0.84): s.win(F,t,1.15,1.05,2.85,'rect',mat='trim')  # paired 4/4 windows at scale

    # Stage 5: porch/coping/canales at scale; studio separate footprint, noted.
    for i in range(4): s.column(U0+W*(0.38+i*0.08),V1+1.5,0,2.9,0.17,mat='accent')  # porch posts
    s.box(U0+W*0.35,U0+W*0.65,V1+1.25,V1+1.78,2.85,3.18,mat='accent')  # porch beam
    for t in (0.12,0.3,0.55,0.8): s.box(U0+W*t-0.13,U0+W*t+0.13,V1-0.12,V1+0.8,3.55,3.82,mat='accent')  # canales
    for t in (0.083,0.25,0.75,0.917): s.box(U0+W*t-0.68,U0+W*t+0.68,V1-0.03,V1+0.14,2.8,3.04,mat='accent')  # wood lintels, regular
    s.band(U0,U0+W*0.42,V0+D*0.25,V1,3.5,3.92,mat='accent',off=0.11)  # red-brick coping at scale, west volume
    s.band(U0+W*0.42,U0+W*0.68,V0+D*0.35,V1,3.8,4.22,mat='accent',off=0.11)  # brick coping, entry volume
    s.box(U0+W*0.68,U1,V0+D*0.15,V0+D*0.95,3.28,3.52,mat='roof')  # demoted east addition eave line under gable

    # Stage 6: segment merged row; porches; studio separate footprint, omitted.
    for a in (0.42,0.68): s.box(U0+W*a-0.16,U0+W*a+0.16,V0+D*0.15,V1,0,4.3,mat='wall')  # volume junction piers
    s.box(U0+W*0.02,U0+W*0.3,V1,V1+1.35,2.55,2.82,mat='roof')  # enclosed west porch shed roof
    s.walls(U0+W*0.02,U0+W*0.3,V1,V1+1.35,0,2.55,sides='NESW')  # enclosed west porch
    s.box(U0+W*0.7,U0+W*0.98,V1,V1+1.25,2.5,2.76,mat='roof')  # east screened porch shed roof, demoted
    for i in range(4): s.column(U0+W*(0.72+i*0.08),V1+1.1,0,2.5,0.13,mat='trim')  # screened porch posts
    for t in (0.083,0.25,0.75,0.917): s.box(U0+W*t-0.06,U0+W*t+0.06,V1-0.02,V1+0.16,1.05,2.85,mat='trim')  # 4/4 window centre mullions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story varied volumes from Section 7; no Overture height on chosen trace.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
