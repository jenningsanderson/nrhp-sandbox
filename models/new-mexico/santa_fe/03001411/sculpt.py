#!/usr/bin/env python3
"""Jones, Everret, House (03001411), 210 Brownell Howland Rd., Santa Fe.
Evidence read/viewed: 1951 John Gaw Meem Pueblo Revival residence (additions 1955/1959/1970), one-story flat-roofed earth-colored stucco over concrete block/hollow clay tile, asymmetrical three-zone massing: bedroom wing south stepped forward, recessed central entrance portal, service wing/garage east angled forward, central mass minimally higher. Projecting viga ends and corbel brackets, round portal posts, flagstone terraces/portals (northwest terraces), steel casement windows some with exposed wood lintels, large wood-framed picture-window alcove north of living room, decorative wood panel doors, pedimented entry surround, canales through parapets, corner fireplaces. Original 3,495 sq ft plus ~700 sq ft additions. Photos 1,3,5,7,9 viewed (front, terrace railing/gate, entry court, portal).
MATCH: Chosen GERS e03bafab-4e7c-44b3-9978-4300b1d92e54 v4 (Microsoft ML Buildings), the sole candidate, score 0.0, dist 48.5 m, area 391 m2 in matches (382.5 m2 recomputed). Score is low only because the NRHP point (-105.900800342, 35.72384505) sits ~48 m north of the roof; identity converges: footprint area matches the nomination floor area (3,495+~700 sq ft = ~390 m2), it is the only building within 400 m in the Overture dump (next 299 m away), and the address geocode for 210 Brownell Howland Rd (35.72127,-105.90152) is on the same ridge road south of the house. The identical point/candidate also appears under Dodge-Bailey (07000414), whose nomination copied this UTM (13 418580 3953490); that ref was reassigned to its own Sun Mountain footprint, leaving this footprint to Jones. Assumptive only in that the point is offset; no competing footprint exists.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.0m at 26.3deg, v depth 17.0m, centre offset (0.7,0.0) from anchor; front/entry side per door spec in build().
No procedural generator; explicit dimensions from evidence above."""
import json, math, sys
from pathlib import Path
REF='03001411'; NAME='Jones, Everret, House'; GERS='e03bafab-4e7c-44b3-9978-4300b1d92e54'
ANG=26.3; EAVE=3.4; TOTAL=3.9; W=34.0; D=17.0; CU=0.7; CV=0.0
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.66, 0.6, 0.52, 1]; ACCENT=[0.4, 0.27, 0.17, 1]; TEXTURE='stucco'; TRIM=[0.45, 0.32, 0.20, 1]
ANCHOR=(-105.90070878333333,35.72327828333333)
FOOTPRINTS=[
 {'gersId': 'e03bafab-4e7c-44b3-9978-4300b1d92e54', 'version': 4, 'outline': [[-105.9007516, 35.7231992], [-105.9006264, 35.7232626], [-105.9005283, 35.7232507], [-105.9005121, 35.723339], [-105.9005829, 35.7233476], [-105.9005876, 35.723322], [-105.9006318, 35.7233274], [-105.9006576, 35.7233143], [-105.9006805, 35.7233441], [-105.90072, 35.7233241], [-105.9007495, 35.7233624], [-105.9007994, 35.7233371], [-105.9008065, 35.7232987], [-105.900906, 35.7232483], [-105.9008755, 35.7232087], [-105.9008269, 35.7232029], [-105.9007838, 35.7231468], [-105.9007317, 35.7231732], [-105.9007516, 35.7231992]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001300000076f409eaa5795ac0273f98ca91dc4140827ae9dca3795ac0c0b56ede93dc4140d7677341a2795ac091a79b7a93dc4140bfc980fda1795ac0ef75525f96dc41408fb57526a3795ac0eed176a796dc4140b84b2c3aa3795ac0193db7d095dc414035af8ff3a3795ac07ea603fe95dc41403539c65fa4795ac0549d1f9095dc414047e9d2bfa4795ac095a01a8a96dc41409ab67f65a5795ac04ef454e295dc4140db183be1a5795ac0fa939d2397dc414069d086b2a6795ac0e33d624f96dc41408d614ed0a6795ac0a2de420d95dc41404bb1a371a8795ac09db1796693dc41402191b6f1a7795ac06257491a92dc4140dab6de25a7795ac0a9efa1e991dc414010711871a6795ac0811a081390dc41401c7e9296a5795ac0fdab7df090dc414076f409eaa5795ac0273f98ca91dc4140',-105.90070878333333,35.72327828333333)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - three asymmetrical one-story masses, flat parapet roofs
    s.walls(U0,U0+11,V0,V1-3,0,3.2); s.box(U0-0.12,U0+11.12,V0-0.12,V1-2.88,2.94,3.34,mat='roof')  # bedroom wing (SW, stepped forward to front -v)
    s.walls(U0+10,U0+23,V0+2,V1,0,3.7); s.box(U0+9.88,U0+23.12,V0+1.88,V1+0.12,3.44,3.84,mat='roof')  # central mass, minimally higher, front recessed
    s.walls(U0+22,U1,V0+0.5,V1-4,0,3.2); s.box(U0+21.88,U1+0.12,V0+0.38,V1-3.88,2.94,3.34,mat='roof')  # service wing (NE)
    s.walls(U0+27,U1,V0+0.5,V1-6.5,0,2.9); s.box(U0+26.88,U1+0.12,V0+0.38,V1-6.38,2.66,3.02,mat='roof')  # garage, lower
    # Stage 2: openings/features - steel casements, glazed terrace doors, garage
    FB=((U0+11,V0),(U0,V0)); FC=((U0+23,V0+2),(U0+10,V0+2)); FS=((U1,V0+0.5),(U0+22,V0+0.5))
    BC=((U0+10,V1),(U0+23,V1)); BB=((U0,V1-3),(U0+11,V1-3)); LW=((U0,V0),(U0,V1-3)); RE=((U1,V1-6.5),(U1,V0+0.5))
    for t in (0.25,0.55,0.85): s.win(FB,t,1.1,1.0,2.5)
    for t in (0.3,0.7): s.win(FS,t,1.1,1.0,2.5)
    s.win(FC,0.5,1.2,0.1,2.6,'door')  # pedimented entry under recessed portal
    for t in (0.22,0.78): s.win(FC,t,1.4,0.3,2.6,'door')  # three-light glazed doors to terrace
    for t in (0.3,0.7): s.win(BB,t,1.1,1.0,2.5)
    s.win(BC,0.5,3.2,0.7,2.9)  # picture-window alcove, NW of living room
    for t in (0.3,0.65): s.win(LW,t,1.0,1.0,2.4)
    s.win(RE,0.5,2.6,0.1,2.3,'door')  # garage door, NE end
    # Stage 3: materials/refinement - portals with round posts, viga ends, chimneys, canales
    s.box(U0+12,U0+21,V0+0.2,V0+2.0,2.75,2.95,mat='roof')  # recessed entry portal roof
    for i in range(4): s.column(U0+12.4+i*2.7,V0+0.55,0,2.75,0.13)
    s.box(U0+12,U0+21,V0+0.2,V0+2.0,0,0.14,mat='accent')  # flagstone portal floor
    s.box(U0+11,U0+22,V1-1.9,V1,2.75,2.95,mat='roof')  # NW terrace portal (1955 covered strip)
    for i in range(4): s.column(U0+11.6+i*3.2,V1-0.45,0,2.75,0.13)
    s.brackets(FB,3.05,n=6); s.brackets(FS,3.05,n=6)  # projecting viga ends, front parapets
    s.brackets(BC,3.4,n=8)
    for u,v in ((U0+2,V1-4.5),(U0+16,V1-2.5),(U0+24,V0+3)): s.chimney(u,v,3.0,4.3,0.7)
    s.steps(FC,0.5,w=2.2,top=0.3,n=2)

    # Stage 5: viga ends/corbels at scale, picture-window alcove, terraces.
    for seg,h,n in ((FB,3.2,7),(FS,3.2,7),(BC,3.7,9)):
        a,b=seg
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.11,u+0.11,v-0.55,v+0.18,h-0.34,h-0.08,mat='accent')  # projecting viga end
            s.box(u-0.16,u+0.16,v-0.3,v+0.05,h-0.62,h-0.34,mat='trim')  # corbel bracket under viga
    s.box(U0+13.2,U0+20.8,V1-0.15,V1+0.55,0,0.5,mat='accent')  # picture-window alcove sill/base, NW
    s.box(U0+13.2,U0+20.8,V1-0.1,V1+0.3,2.9,3.18,mat='accent')  # alcove wood lintel
    for t in (0.3,0.5,0.7): s.win(BC,t,1.15,0.65,2.9,'rect',mat='trim')  # regular alcove glazing divisions
    s.box(U0+10.5,U0+23.5,V1-0.2,V1+2.3,0,0.2,mat='trim')  # NW flagstone terrace slab
    s.box(U0+10.5,U0+23.5,V1+2.05,V1+2.3,0,0.62,mat='wall')  # terrace low wall
    s.box(U0+11.5,U0+22.5,V0-1.9,V0+0.2,0,0.18,mat='trim')  # entry flagstone terrace
    for i in range(4): s.column(U0+12.4+i*2.7,V0+0.55,0,2.8,0.19,mat='accent')  # round portal posts at scale

    # Stage 6: Meem viga/corbel + picture window at readable scale.
    for seg,h,n in ((FB,3.2,7),(FS,3.2,7),(BC,3.7,9)):
        a,b=seg
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.17,u+0.17,v-0.85,v+0.2,h-0.42,h-0.05,mat='accent')  # viga end, enlarged
            s.box(u-0.24,u+0.24,v-0.42,v+0.08,h-0.78,h-0.42,mat='trim')  # corbel, enlarged
    for i in range(6): s.box(U0+13.6+i*1.32,U0+13.82+i*1.32,V1-0.05,V1+0.32,0.6,2.95,mat='accent')  # picture-window mullion grid
    s.box(U0+13.2,U0+20.8,V1-0.05,V1+0.34,1.68,1.9,mat='accent')  # picture-window transom bar
    for i in range(4): s.column(U0+12.4+i*2.7,V0+0.55,0,2.82,0.24,mat='accent')  # portal posts, thicker
    s.roof_gable(U0+15.2,U0+18.8,V0+0.1,V0+2.1,2.95,3.75,axis='v',over=0.2)  # pedimented entry gablet
    for t in (0.12,0.4,0.68,0.92): s.win(FB,t,1.2,0.95,2.6); s.win(FS,t,1.2,0.95,2.6)  # denser steel casements
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story from Section 7/photos; central mass 3.7 m, wings 3.2-3.4 m parapets. No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # stage 6: every material explicit baseColorFactor
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
