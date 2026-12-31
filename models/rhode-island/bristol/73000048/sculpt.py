#!/usr/bin/env python3
"""Bristol County Jail (73000048), Bristol, Bristol County, RI.
Evidence: 1828 gable-roofed two-and-a-half-storey stone-walled jail, five-bay front faces north on Court St, 36ft wide by 46ft deep (OCR dimensions), severe rubble exterior devoid of embellishment, 21in stone walls.
Evidence: 1859 two-storey rear (south) addition offset east, cut granite 20ft wide by 43ft deep, flat roof, barred windows a full two stories, two galleries of five cells.
Evidence: Deeply recessed Greek Revival front entrance with newer doors/transom and bracketed wooden Victorian hood over sidewalk; east kitchen entrance, rear fanlight entrance; 12/8 and 12/12 sash mostly changed to 2/2; two original internal brick chimneys, eastern removed above first floor.
Evidence: Photo p.1: stone front gable, 5 bays, attic pair, hood over centre door, long east side with tall windows and tall brick chimney near front.
Match: Chosen 08fa5df1 score 37.1 dist 2.9m area 303.5m2; in 17deg frame it is exactly main block 14.6x14.9m plus south-east rear addition 6.7x13.3m, matching 1828 block + 1859 addition. Rejected 9b17a7e9 named Bristol Town Hall (score 33.6 inflated by name similarity, 24.5m west), e70b1f03/8aa64240 neighbours, af9539d4 Bristol Oyster Bar. Identity confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 17 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="73000048"; NAME="Bristol County Jail"; GERS="08fa5df1-6e60-4656-a290-12c33c55df01"
ANG=17; EAVE=7.4; TOTAL=11.5
WALL=[0.32, 0.29, 0.26]; ROOF=[0.25, 0.24, 0.23]; ACCENT=[0.22, 0.17, 0.14]; TEXTURE="stone"; TRIM=[0.62, 0.60, 0.56, 1]
ANCHOR=(-71.27514068333333, 41.66956761666667)
FOOTPRINTS=[
 {'gersId': '08fa5df1-6e60-4656-a290-12c33c55df01', 'version': 2, 'outline': [[-71.2752771, 41.6696725], [-71.2752249, 41.6695435], [-71.275134, 41.6695639], [-71.2750875, 41.6694486], [-71.2750104, 41.669466], [-71.2751102, 41.6697112], [-71.2752771, 41.6696725]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009d75d7239ed151c0e94317d4b7d54440df22e6489dd151c0ecdff599b3d544402101a3cb9bd151c0868a1645b4d5444075029a089bd151c02fade17db0d54440d58338c599d151c058e4d70fb1d54440f2f2cf679bd151c0e9e1ba18b9d544409d75d7239ed151c0e94317d4b7d54440",-71.27514068333333,41.66956761666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 judge fix: main block shrunk to documented 36x46ft
    # (11.0x14.0m) rooted on footprint front line/centre; addition
    # 20x43ft (6.1x13.1m) offset east. Eastern chimney deleted (removed
    # above first floor); dark rubble main vs cut-granite addition.
    s.walls(-5.5,5.5,0.4,14.4,0,7.4); s.roof_gable(-5.5,5.5,0.4,14.4,7.4,10.2,axis="v")
    s.walls(0.9,7.0,-12.7,0.4,0,7.0,mat="trim")  # cut-granite addition
    s.box(0.95,6.95,-12.65,0.35,7.0,7.3,mat="roof")  # unambiguously flat roof
    s.band(0.9,7.0,-12.7,0.4,7.3,7.62,mat="trim",off=0.12)  # parapet/cornice band
    front=((-5.5,14.4),(5.5,14.4))
    for u in (-4.4,-2.2,0,2.2,4.4):
        t=(u+5.5)/11.0
        if u!=0: s.win(front,t,1.1,1.05,3.0)
        s.win(front,t,1.1,4.15,6.35)
    for u in (-2.2,2.2): s.win(front,(u+5.5)/11.0,0.95,7.8,9.1)  # attic pair
    s.box(-1.0,1.0,14.36,14.56,0.0,3.35,mat="accent")  # deeply recessed entrance shadow
    s.win(((-5.5,14.56),(5.5,14.56)),0.5,1.35,0.1,3.1,"door")
    s.steps(front,0.5,w=2.0,top=0.35,n=2)
    s.box(-1.65,1.65,14.35,15.5,3.42,3.66,mat="trim")  # bracketed Victorian hood
    s.brackets(((-1.4,15.3),(1.4,15.3)),3.42,n=4)
    for seg in (((5.5,0.4),(5.5,14.4)),((-5.5,14.4),(-5.5,0.4))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.05,1.1,3.0); s.win(seg,t,1.0,4.2,6.3)
    s.win(((5.5,0.4),(5.5,14.4)),(2.0-0.4)/14.0,1.05,0.1,2.7,"door")  # east kitchen entrance
    s.win(((-5.5,0.4),(0.9,0.4)),0.39,1.05,0.1,2.6,"door")  # rear entrance, exposed west segment
    s.win(((-5.5,0.4),(0.9,0.4)),0.39,0.9,2.62,3.2,"disc")  # rear fanlight
    def barred(seg,t):
        s.win(seg,t,0.9,1.0,6.2)
    for v in (-11.4,-8.8,-6.2,-3.6,-1.0):  # five-cell gallery rhythm, east
        barred(((7.0,-12.7),(7.0,0.4)),(v+12.7)/13.1)
        for dv in (-0.26,0.0,0.26):
            s.box(7.08,7.16,v+dv-0.035,v+dv+0.035,1.05,6.15,mat="accent")
    for u in (2.6,5.4):
        barred(((7.0,-12.7),(0.9,-12.7)),(7.0-u)/6.1)
        for du in (-0.26,0.0,0.26):
            s.box(u+du-0.035,u+du+0.035,-12.86,-12.78,1.05,6.15,mat="accent")
    for v in (-9.5,-4.0): barred(((0.9,0.4),(0.9,-12.7)),(0.4-v)/13.1)
    s.band(-5.5,5.5,0.4,14.4,0,0.55,mat="accent",off=0.07)
    s.chimney(-2.7,10.8,8.4,11.5,w=1.05,mat="accent")  # surviving western chimney only
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m (2.5 storeys), ridge 10.4m, chimney 11.5m, flat addition 7.3m; Overture height 3.86m rejected as ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light texture + wall baseColorFactor so wall colour actually
    # renders (texture-only wall fell back to beige); TRIM sets trim colour.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
