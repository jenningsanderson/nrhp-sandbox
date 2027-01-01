#!/usr/bin/env python3
"""Johnson Hall--Deseret Mercantile Building (4 W. Main St., Grantsville).
Evidence: Two brick two-part commercial blocks south facade: Deseret Mercantile c.1890 two-story 24x45ft yellow brick stepped parapet, dentilated string course, storefront plate glass recessed entrance; Johnson Hall 1898 three bays colossal pilasters, central pilasters rise to brick signboard 'Johnson Hall A1898D', corbelled cornice, upper central door + flanking sash (balcony removed). NPS Text Sec.7 + Photos viewed.
MATCH: Score 38.4, named candidate 339.2m2 merged both blocks (record comprises both); sculpted as two blocks within trace. Dup-GERS vs Johnson House candidate rejected there by name/address. Identity held merged.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="05001628"; NAME='Johnson Hall--Deseret Mercantile Building'; GERS="7e2faafe-c392-4623-aad1-03b4f64bc112"
ANG=0; EAVE=7.0; TOTAL=8.4
WALL=[0.8, 0.6, 0.34, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.56, 0.3, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.46408808333332, 40.60017476666667)
FOOTPRINTS=[
 {'gersId': '7e2faafe-c392-4623-aad1-03b4f64bc112', 'version': 2, 'outline': [[-112.4641067, 40.6001968], [-112.464185, 40.6001968], [-112.464185, 40.6000645], [-112.4639716, 40.6000672], [-112.4639752, 40.600263], [-112.464105, 40.6002603], [-112.4641067, 40.6001968]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b09696ecb31d5cc0f994ad3fd34c4440cd920035b51d5cc0f994ad3fd34c4440cd920035b51d5cc0cc7edde9ce4c44407511f0b5b11d5cc07eb38300cf4c4440ec8909c5b11d5cc0daff006bd54c44403f3a75e5b31d5cc028cb5a54d54c4440b09696ecb31d5cc0f994ad3fd34c4440",-112.46408808333332,40.60017476666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-8.2,9.8,-12.2,9.8  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,a+8,c,d,0,7.0); s.box(a-0.3,a+8.3,c-0.3,d+0.3,7.0,7.5,mat='roof')
    s.walls(a+8,b,c,d,0,7.0); s.box(a+7.7,b+0.3,c-0.3,d+0.3,7.0,7.5,mat='roof')
    # identity: openings/features

    W(((a,c),(a+8,c)),[.5],1.7,0,3.3,'door'); W(((a,c),(a+8,c)),[.18,.82],1.9,0.7,3.3); W(((a,c),(a+8,c)),[.3,.7],1.05,4.4,6.5)
    W(((a+8,c),(b,c)),[.5],1.35,3.9,6.6,'door'); W(((a+8,c),(b,c)),[.18,.82],1.1,4.4,6.5)
    W(((a+8,c),(b,c)),[.18,.5,.82],1.8,0.6,3.3)
    for seg in [((b,c),(b,d)),((a,d),(a,c)),((a+8,d),(b,d))]:
        W(seg,[.3,.7],1.0,1.4,3.6); W(seg,[.3,.7],1.0,4.4,6.5)
    # materials/refinement

    s.band(a,b,c,d,6.55,7.0,mat='accent',off=0.18); s.band(a,b,c,d,3.55,3.9,off=0.13)
    for u in (a+8.6,(a+b)/2+2,b-0.6): s.box(u-0.45,u+0.45,c-0.3,c+0.3,0,7.0,mat='accent')
    s.box((a+b)/2-0.5,(a+b)/2+4.5,c-0.35,c+0.15,7.0,8.4,mat='accent')
    s.box(a,a+8,c-0.3,c+0.1,7.5,8.0,mat='accent')
    s.steps(((a,c),(b,c)),0.35,w=2.2,top=0.4,n=3)
    # Stage 5: split two blocks/tones, stepped parapets, pilasters to signboard, storefronts
    s.walls(a+8.15,b,c-0.12,d,0,7.15)  # Johnson Hall volume proud of Deseret Mercantile
    s.box(a-0.35,a+8.35,c-0.4,c+0.25,7.45,8.15,mat='accent'); s.box(a+1.2,a+6.8,c-0.4,c+0.25,8.15,8.6,mat='accent')
    s.box(a+7.8,b+0.35,c-0.45,c+0.2,7.5,8.35,mat='accent')
    for u in (a+8.55,a+11.4,b-0.55): s.box(u-0.42,u+0.42,c-0.5,c+0.15,0,8.35,mat='accent')
    s.band(a,b,c,d,6.5,6.95,mat='accent',off=0.22); s.brackets(((a+0.3,c-0.35),(b-0.3,c-0.35)),6.5,n=18)
    W(((a,c),(a+8,c)),[.18,.5,.82],1.85,0.55,3.35); W(((a+8,c-0.12),(b,c-0.12)),[.18,.5,.82],1.85,0.55,3.35)
    W(((a,c),(a+8,c)),[.5],1.05,4.4,6.5); W(((a+8,c-0.12),(b,c-0.12)),[.5],1.4,3.9,6.6,'door')
    s.seg((a+8.6,c-0.55),(b-0.6,c-0.55),7.55,8.3,'trim',0.06)  # signboard panel (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, parapet/signboard 8.4 from photos; Overture height 6.7 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
