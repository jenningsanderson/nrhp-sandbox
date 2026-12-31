#!/usr/bin/env python3
"""McKinley County Courthouse (87000879), 205--209 W. Hill St., Gallup.
Evidence: 1939 Pueblo Revival brown stucco, flat parapeted roofs, central 3.5-story section, asymmetrical lower wings (east 1-story, west 2-story), one-story entry porch on four piers with incised motifs, viga ends, bell tower NE parapet corner with rounded openings, inset metal windows. Photo in 87002216 file (north facade) viewed; own Photos file shows Palace Hotel (MPS mix-up).
MATCH: score 115.0 point-in-footprint + exact name; footprint is merged courthouse-square complex (3544m2, multipolygon), model is courthouse massing within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24m at 20deg, v depth 22m, front facade at +v, centre offset (8,0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000879"; NAME='McKinley County Courthouse'; GERS="4be5cb08-0bdf-4db7-a8b3-3b9c2ac95eed"
ANG=20; EAVE=13.0; TOTAL=14.2; W=24; D=22; CU=8; CV=0
WALL=[0.34, 0.23, 0.15, 1]; ROOF=[0.3, 0.2, 0.13, 1]; ACCENT=[0.16, 0.1, 0.06, 1]; TEXTURE='stucco'
ANCHOR=(-108.74252374,35.52455259)
FOOTPRINTS=[
 {'gersId': '4be5cb08-0bdf-4db7-a8b3-3b9c2ac95eed', 'version': 3, 'outline': [[-108.7422281, 35.5244467], [-108.7422148, 35.5244164], [-108.742401, 35.5243601], [-108.7425633, 35.5247282], [-108.7426724, 35.524752], [-108.7426937, 35.5248104], [-108.7427149, 35.5248429], [-108.7427522, 35.5248559], [-108.7428054, 35.5248516], [-108.7428453, 35.5248191], [-108.7428373, 35.5247628], [-108.7428879, 35.524752], [-108.7428692, 35.5246849], [-108.7428879, 35.5246697], [-108.7426937, 35.5242453], [-108.7425447, 35.5242929], [-108.7425207, 35.5242366], [-108.7423797, 35.5242886], [-108.7423292, 35.524202], [-108.741986, 35.5243233], [-108.7420365, 35.524451], [-108.7420791, 35.5244359], [-108.742103, 35.5244813], [-108.7422281, 35.5244467]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0106000000020000000103000000010000001800000006eb49aa802f5bc0607fc81121c34140dc268172802f5bc037be9b1320c3414022e17b7f832f5bc0e569543b1ec341406e2d3828862f5bc0fc242d4b2ac341401469d1f1872f5bc05b41d3122bc341407f1c284b882f5bc0e34cb8fc2cc341401f7013a4882f5bc0d784590d2ec341400d028640892f5bc06bce667a2ec34140b312a91f8a2f5bc06ba054562ec34140305f03c78a2f5bc07868b3452dc34140ef6f75a58a2f5bc025146c6d2bc3414006c6b0798b2f5bc05b41d3122bc341402acd412b8b2f5bc03e1af3df28c3414006c6b0798b2f5bc0df59716028c341407f1c284b882f5bc0754a51781ac341405c9434da852f5bc033839d071cc3414098c68a75852f5bc0e12e562f1ac34140b72d2526832f5bc033558be31bc341406a375552822f5bc0b83f170d19c34140c005d9b27c2f5bc0f103a1061dc341400dfca8867d2f5bc060adda3521c34140e36256397e2f5bc096ac2fb720c34140ddd0949d7e2f5bc0896e073422c3414006eb49aa802f5bc0607fc81121c3414001030000000100000005000000eb3713d3852f5bc04cc3f01131c341404b749659842f5bc01a868f8829c341402b8881ae7d2f5bc0904e5df92cc34140cb4bfe277f2f5bc0c18bbe8234c34140eb3713d3852f5bc04cc3f01131c34140',-108.74252374,35.52455259)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): correct swapped photo used: dark brown stucco, bell tower moved to U0 end with rounded openings, thick porch piers with motif panels+vigas, stepped parapets, fewer/larger windows, rear row removed
    s=UVSculptor(PTS,T,_th)
    # correct photo (in 87002216 file): dark brown stucco, tower at LEFT (U0) end
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat='wall')
    s.walls(U1,U1+16,V0+2,V1-2,0,5.0); s.box(U1,U1+16.15,V0+1.85,V1-1.85,5.0,5.5,mat='wall')  # east 1-storey wing
    s.walls(U0-16,U0,V0+1,V1-1,0,8.5); s.box(U0-16.15,U0,V0+0.85,V1-0.85,8.5,9.0,mat='wall')  # west 2-storey wing
    for i,h in enumerate((14.6,15.3,14.6)):  # stepped parapet centre
        s.box(CU-9+i*6,CU-3+i*6,V1-0.3,V1+0.15,TOTAL,h,mat='wall')
    # bell tower at U0 parapet corner, rounded openings two faces
    s.walls(U0,U0+4.2,V1-4.6,V1,0,17.8)
    s.box(U0-0.3,U0+4.5,V1-4.9,V1+0.3,17.8,18.35,mat='wall')
    s.win(((U0,V1),(U0+4.2,V1)),0.5,1.5,14.9,17.2,'arch')
    s.win(((U0,V1-4.6),(U0,V1)),0.5,1.5,14.9,17.2,'arch')
    # entry porch: thick piers with incised motif bands, beam, vigas, stairs
    s.box(CU-9,CU+9,V1,V1+3.4,4.75,5.2,mat='wall')
    for u in (CU-8.2,CU-2.75,CU+2.75,CU+8.2):
        s.box(u-0.62,u+0.62,V1+2.35,V1+3.4,0,4.75,mat='wall')
        s.box(u-0.66,u+0.66,V1+3.32,V1+3.46,2.6,3.5,mat='trim')  # incised motif panel
    for i in range(13): s.box(CU-8.4+i*1.4-0.12,CU-8.4+i*1.4+0.12,V1+3.4,V1+4.15,4.35,4.6,mat='accent')
    s.steps(F,0.5,w=7.5,top=0.9,n=5)
    s.win(F,0.5,2.3,0.9,3.9,'door')
    # fewer, larger inset windows; wings single/double row; no rear row
    for h0,h1 in ((1.3,3.9),(5.6,8.0),(9.9,12.3)):
        for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.5,h0,h1,'rect')  # wider inset windows, not slits
    for t in (0.2,0.5,0.8):
        s.win(((U1,V1-2),(U1+16,V1-2)),t,1.4,1.3,3.9,'rect')
        s.win(((U0-16,V1-1),(U0,V1-1)),t,1.4,1.3,3.9,'rect')
        s.win(((U0-16,V1-1),(U0,V1-1)),t,1.4,5.4,7.8,'rect')
    for i in range(11): s.box(U0+1.5+i*2.1-0.12,U0+1.5+i*2.1+0.12,V1,V1+0.7,12.55,12.8,mat='accent')  # viga ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 14.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
