#!/usr/bin/env python3
"""Rex Mill (79000712), Rex Rd., Rex.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. Rex Mill: 1.5-story frame grist mill on east bank of Cotton Indian Creek, raised on stone piers/cement pillars on slope, oldest middle section with one-story shed additions north and south (south: two rooms+porch; north: storage), pitch roof with boxed cornice on gable ends, weatherboarding traditionally painted red. Photo 1 (southeast/southwest facades) viewed.
MATCH: Nearest candidate 21.8m, score 18.2, area 307.9m2, 20.8x14.9m incl. shed additions; next 41m rejected by distance. Assumptive, identity_held.
Frame: u width 20.8m at 104.3deg, v depth 14.9m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79000712"; NAME="Rex Mill"; GERS="20a7b2d2-c67b-40da-b644-08c7b3f122b4"
ANG=104.3; EAVE=3.8; TOTAL=6.4; W=20.8; D=14.9
WALL=[0.45, 0.12, 0.09, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.25, 0.2, 0.17, 1]; TEXTURE="weatherboard"
ANCHOR=(-84.2686169,33.5932189)
FOOTPRINTS=[{'gersId': '20a7b2d2-c67b-40da-b644-08c7b3f122b4', 'version': 2, 'outline': [[-84.2685666, 33.593326], [-84.2687222, 33.5932933], [-84.2686672, 33.5931118], [-84.2685116, 33.5931445], [-84.2685666, 33.593326]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000011f3f631301155c0e9ee3a1bf2cb4040632d99be321155c0cc37ec08f1cb40408160e9d7311155c094ef6316ebcb40402f26474b2f1155c0b1a6b228eccb404011f3f631301155c0e9ee3a1bf2cb4040",-84.2686169,33.5932189)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-5,4),(5,4)); Bk=((5,-4.5),(-5,-4.5)); Lf=((-5,-4.5),(-5,4)); Rt=((5,4),(5,-4.5))
def build():
    # stage-5: shrink inflated mill, deepen red weatherboarding, strengthen sheds/piers/porch
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,5,-4.5,4,0.7,EAVE)
    s.roof_gable(-5,5,-4.5,4,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-8.6,-5,-4,3.5,0.7,2.9); s.roof_shed_u(-8.6,-5,-4,3.5,2.45,3.25)
    s.walls(5,8.6,-4,3.5,0.7,2.9); s.roof_shed_u(5,8.6,-4,3.5,3.25,2.45)
    s.box(-5,5,4,6.6,0.7,1.05,mat='trim'); s.roof_shed_v(-5,5,4,6.8,3.5,3.0)
    s.win(F,0.5,1.8,1.05,3.3,'door')
    for t in (0.16,0.84): s.win(F,t,1.0,1.6,3.1)
    for seg in (Lf,Rt): s.win(seg,0.5,0.95,4.5,5.8)
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.95,1.6,3.1)
    s.win(((-8.6,3.5),(-5,3.5)),0.5,0.95,1.5,2.7); s.win(((5,3.5),(8.6,3.5)),0.5,0.95,1.5,2.7)
    for u in (-4.8,-1.6,1.6,4.8): s.column(u,6.35,1.05,3.05,0.12,mat='accent')
    for u in (-7.5,-4,-1.3,1.3,4,7.5):
        for v in (-3.8,3.4): s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,0.75,mat='trim')
    s.band(-5,5,-4.5,4,3.65,3.9,mat='trim',off=0.09)
    s.steps(((-5,6.6),(5,6.6)),0.5,w=2.4,top=1.05,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
