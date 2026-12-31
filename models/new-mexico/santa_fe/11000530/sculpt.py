#!/usr/bin/env python3
"""La Armeria de Santa Fe (11000530), 1050 Old Pecos Tr., Santa Fe.
Evidence read/viewed: 1938-40 WPA armory, one-and-a-half-story Spanish Pueblo Revival, steps down to one story east/north/southeast entrances, brick/hollow-clay tile light-brown stucco, flat roof, rounded parapets, decorative buttresses, wood canales, east front to Old Pecos Trail with four evenly spaced 6/6 steel windows south end and recessed portal entrance north end with paired wood doors and viga ceiling, secondary NE entrance, 1992 north theater portal. Photos PDF not digitized; plates described in text.
MATCH: Chosen top/nearest GERS, score 31.8, dist 8.2m (assumptive nearest <=25m), 1738m2, east side on Old Pecos Trail as documented; NRHP point just NE of footprint. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 35.7m at -90deg, v depth 51.5m, centre offset (1.4,-0.5) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='11000530'; NAME='La Armeria de Santa Fe'; GERS='64c0ab85-caf8-46c4-b9b1-fa8beff1de5e'
ANG=-90; EAVE=6.8; TOTAL=7.4; W=35.7; D=51.5; CU=1.4; CV=-0.5
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.68, 0.6, 0.5, 1]; ACCENT=[0.36, 0.28, 0.2, 1]; TEXTURE='stucco'; TRIM=[0.42, 0.30, 0.20, 1]
ANCHOR=(-105.937107172,35.673462196)
FOOTPRINTS=[
 {'gersId': '64c0ab85-caf8-46c4-b9b1-fa8beff1de5e', 'version': 2, 'outline': [[-105.9372602, 35.6735718], [-105.9373717, 35.6735736], [-105.9373805, 35.6734599], [-105.9374264, 35.6734634], [-105.9374286, 35.6733959], [-105.9373783, 35.6733941], [-105.9373805, 35.6732733], [-105.9372405, 35.6732697], [-105.9372405, 35.6733301], [-105.937002, 35.673323], [-105.937002, 35.6732839], [-105.9369277, 35.6732751], [-105.9367964, 35.6732857], [-105.9368205, 35.6733835], [-105.9368424, 35.6733835], [-105.9368314, 35.6735096], [-105.9368686, 35.6735096], [-105.9368664, 35.6735896], [-105.9368937, 35.6735885], [-105.9369605, 35.673586], [-105.9369605, 35.6736269], [-105.9370786, 35.6736277], [-105.9372295, 35.6736287], [-105.9372317, 35.6736109], [-105.9372602, 35.6736109], [-105.9372602, 35.6735718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001a000000eab53412fc7b5ac00141ca9937d641408aecdee5fd7b5ac078b9e3a837d641401fdac70afe7b5ac06ed51aef33d641400d9a4ccbfe7b5ac0c806770c34d6414072d586d4fe7b5ac058e13bd631d64140ba9e8d01fe7b5ac0e16822c731d641401fdac70afe7b5ac08f62cad12dd6414026ff93bffb7b5ac0a17197b32dd6414026ff93bffb7b5ac0ca7443ae2fd6414058923cd7f77b5ac08352b4722fd6414058923cd7f77b5ac030b6b52a2ed64140db8d999ff67b5ac006dbe3e02dd64140ad40e378f47b5ac0a72ecf392ed641403b6ef8ddf47b5ac04015376e31d641406560d339f57b5ac04015376e31d641406b37b00bf57b5ac062c5049035d641408e69b7a7f57b5ac062c5049035d64140292e7d9ef57b5ac07e761b2f38d641400555fe10f67b5ac0193be12538d6414034492c29f77b5ac09085e81038d6414034492c29f77b5ac05a9a006839d6414004328518f97b5ac00097b66e39d641402cd67091fb7b5ac0d1121a7739d641409111ab9afb7b5ac054ddc8e138d64140eab53412fc7b5ac054ddc8e138d64140eab53412fc7b5ac00141ca9937d64140',-105.937107172,35.673462196)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - One-and-a-half-story armory block, one-story entrance steps
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.05,V0+D*1.0,0,6.8); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.05-0.12,V0+D*1.0+0.12,6.52,7.02,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.35,V0+D*0.0,V0+D*0.3,0,4.2); s.box(U0+W*0.0-0.12,U0+W*0.35+0.12,V0+D*0.0-0.12,V0+D*0.3+0.12,3.92,4.42,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.65,U0+W*1.0,V0+D*0.0,V0+D*0.3,0,4.2); s.box(U0+W*0.65-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.3+0.12,3.92,4.42,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - 6/6 steel windows, recessed portal entry
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.833, 0.944): s.win(F,t,1.05,1.2,3.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,4.2,5.9,'rect')
    for t in (0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95): s.win(Bk,t,1.05,1.2,3.2,'rect')
    for t in (0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95): s.win(Bk,t,1.05,4.2,5.9,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.05,1.2,3.2,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Lf,t,1.05,4.2,5.9,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.05,1.2,3.2,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Rt,t,1.05,4.2,5.9,'rect')
    s.win(F,0.72,2.0,0.15,3.5500000000000003,'door')  # principal entry
    # Stage 3: materials/refinement - Portal posts, canales, parapet
    s.box(U0+W*0.6,U0+W*0.84,V1,V1+2.2,3.5199999999999996,3.8,mat='roof')  # portal/portale roof
    for i in range(3): s.column(U0+W*0.6+i*W*0.12,V1+1.9500000000000002,0,3.5199999999999996,0.12)  # portal posts
    s.box(U0+W*0.6,U0+W*0.84,V1,V1+2.2,0,0.16,mat='accent')  # portal floor/banco slab
    for t in (0.14,0.26,0.38,0.50): s.win(F,t,1.15,1.3,3.3)  # four evenly spaced 6/6 steel windows, south end of east facade
    for i in range(5): s.box(U0+W*0.06+i*W*0.22-0.14,U0+W*0.06+i*W*0.22+0.14,V1-0.2,V1+0.55,5.9,6.25,mat='accent')  # canales through parapet (approx positions)

    # Stage 5: decorative buttresses, rounded parapets, recessed portal at scale.
    for t in (0.06,0.22,0.38,0.54,0.88):  # stepped buttresses, east front
        s.box(U0+W*t-0.55,U0+W*t+0.55,V1-0.1,V1+0.85,0,3.4,mat='wall')
        s.box(U0+W*t-0.42,U0+W*t+0.42,V1-0.1,V1+0.6,3.4,5.6,mat='wall')
        s.box(U0+W*t-0.3,U0+W*t+0.3,V1-0.1,V1+0.38,5.6,6.85,mat='accent')
    for t in (0.15,0.4,0.65,0.9):  # buttresses, side walls
        s.box(U0-0.8,U0+0.1,V0+D*t-0.5,V0+D*t+0.5,0,4.6,mat='wall')
        s.box(U1-0.1,U1+0.8,V0+D*t-0.5,V0+D*t+0.5,0,4.6,mat='wall')
    s.band(U0,U1,V0+D*0.05,V1,6.38,6.85,mat='wall',off=0.15)  # rounded parapet mass
    for i in range(4): s.column(U0+W*(0.61+i*0.073),V1+1.98,0,3.6,0.2,mat='accent')  # recessed portal posts
    s.box(U0+W*0.58,U0+W*0.86,V1+1.7,V1+2.25,3.55,3.92,mat='accent')  # portal beam / viga ceiling line
    for i in range(7): s.box(U0+W*(0.6+i*0.04)-0.1,U0+W*(0.6+i*0.04)+0.1,V1+0.2,V1+2.2,3.32,3.55,mat='trim')  # portal vigas
    s.win(((U0+W*0.6,V1),(U0+W*0.84,V1)),0.5,2.2,0.12,3.3,'door',mat='trim')  # paired wood doors
    for t in (0.14,0.26,0.38,0.5): s.box(U0+W*t-0.72,U0+W*t+0.72,V1-0.03,V1+0.15,3.3,3.56,mat='accent')  # lintels, 6/6 windows

    # Stage 6: break plain roof slab; armory drill-hall mass reads.
    s.box(U0+W*0.18,U0+W*0.82,V0+D*0.28,V0+D*0.82,7.02,7.55,mat='roof')  # raised drill-hall roof field
    s.band(U0+W*0.18,U0+W*0.82,V0+D*0.28,V0+D*0.82,7.35,7.72,mat='wall',off=0.14)  # drill-hall parapet step
    for t in (0.28,0.42,0.56,0.7): s.win(((U0+W*0.18,V0+D*0.82),(U0+W*0.82,V0+D*0.82)),t,1.2,7.05,7.5,'rect',mat='trim')  # clerestory slots, front
    for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.box(U0+W*t-0.14,U0+W*t+0.14,V1-0.15,V1+0.85,6.25,6.55,mat='trim')  # canales row, east front
    for t in (0.06,0.22,0.38,0.54,0.88): s.box(U0+W*t-0.68,U0+W*t+0.68,V1-0.1,V1+1.0,0,3.55,mat='wall')  # buttresses, deeper base
    s.box(U0+W*0.58,U0+W*0.86,V1-0.3,V1+0.05,0.1,3.55,mat='accent')  # recessed portal shadow bay
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-and-a-half-story main / one-story entrances from Section 7; Overture height 5.04m between the two.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
