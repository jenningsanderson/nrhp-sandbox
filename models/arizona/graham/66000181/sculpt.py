#!/usr/bin/env python3
"""Sierra Bonita Ranch (66000181), SW of Bonita, Bonita.
Evidence: 1872 adobe hacienda ranch house, walls 16ft high 20in thick, flat roof with defensive parapet, south porch on posts, stable/corral complex; nomination text+photos viewed.
MATCH: chosen GERS 96a12af9-73dc-491b-b279-b9466071f8a9 score 55.0 dist 234.9m area 1438.6m2 name 'Sierra Bonita Ranch'. complex/merged footprint (house+stable courtyard, 1438m2); modelled as one adobe mass rooted in footprint, identity_held complex
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=59.8m at 62.2deg, v=46.4m, front +v long side (street side inferred).
Stage-5 fix: courtyard ranges around open void replacing solid slab; attached south porch posts; unevidenced chimney removed. Modelled block 46.0x34.0 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="66000181"; NAME='Sierra Bonita Ranch'; GERS="96a12af9-73dc-491b-b279-b9466071f8a9"
ANG=62.2; EAVE=4.9; TOTAL=5.4; W=46.00; D=34.00  # modelled dims (stage-5), footprint bbox 46.0x34.0 m  # modelled dims (stage-5), footprint bbox 46.0x34.0 m  # modelled dims (stage-5), footprint bbox 59.8x46.4 m
WALL=[0.76, 0.62, 0.45, 1]; ROOF=[0.55, 0.45, 0.35, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="adobe"
ANCHOR=(-110.04087964,32.51090698)
FOOTPRINTS=[{'gersId': '96a12af9-73dc-491b-b279-b9466071f8a9', 'version': 2, 'outline': [[-110.0405669, 32.5109781], [-110.0408852, 32.5112245], [-110.0410457, 32.511077], [-110.04109, 32.5110363], [-110.0409841, 32.5109544], [-110.041158, 32.5107945], [-110.0409769, 32.5106544], [-110.0409145, 32.5107118], [-110.0410207, 32.510794], [-110.0409152, 32.510891], [-110.0408129, 32.5108119], [-110.0407067, 32.5109095], [-110.0406713, 32.5108822], [-110.0405669, 32.5109781]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000003533e9a598825bc0723cfaba67414040fd38f5dc9d825bc0fc34eecd6f4140400dc9247ea0825bc0705e9cf86a414040548cf337a1825bc0d0c831a369414040fc49c67b9f825bc0a8df2af46641404000fe2955a2825bc0043dd4b6614140400e59935d9f825bc07dc7951f5d414040a9dbd9579e825bc0355717015f414040613d4915a0825bc01b7fa2b261414040327ac95a9e825bc00e6954e06441404051b0b5ad9c825bc02d74ca4862414040994e46f09a825bc09cdb847b65414040b1d8cb5b9a825bc0e48d8296644140403533e9a598825bc0723cfaba67414040",-110.04087964,32.51090698)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.92; CV=0.92  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Perimeter adobe ranges around an open courtyard void (merged footprint); no solid slab, no chimney evidenced
    R=6.0  # range depth
    s.box(U0,CU-2.2,V1-R,V1,0,EAVE,mat='wall'); s.box(CU+2.2,U1,V1-R,V1,0,EAVE,mat='wall')  # front (south) range with gate opening
    s.box(U0,U1,V0,V0+R,0,EAVE,mat='wall')  # rear range
    s.box(U0,U0+R,V0+R,V1-R,0,EAVE-0.5,mat='wall')  # stable side range, lower
    s.box(U1-R,U1,V0+R,V1-R,0,EAVE,mat='wall')  # side range
    s.box(U0-0.18,CU-2.2,V1-R-0.18,V1+0.18,EAVE,EAVE+0.5,mat='roof'); s.box(CU+2.2,U1+0.18,V1-R-0.18,V1+0.18,EAVE,EAVE+0.5,mat='roof')  # flat roofs + parapet
    s.box(U0-0.18,U1+0.18,V0-0.18,V0+R+0.18,EAVE,EAVE+0.5,mat='roof')
    s.box(U0-0.18,U0+R+0.18,V0+R,V1-R,EAVE-0.5,EAVE,mat='roof'); s.box(U1-R-0.18,U1+0.18,V0+R,V1-R,EAVE,EAVE+0.5,mat='roof')
    s.win(F,0.140,0.95,1.15,3.1)
    s.win(F,0.300,0.95,1.15,3.1)
    s.win(F,0.700,0.95,1.15,3.1)
    s.win(F,0.860,0.95,1.15,3.1)
    s.win(F,0.5,2.2,0.1,3.3,'door')  # courtyard gate
    s.roof_shed_v(U0+1.0,CU-2.6,V1,V1+1.9,4.15,3.85,over=0.15); s.roof_shed_v(CU+2.6,U1-1.0,V1,V1+1.9,4.15,3.85,over=0.15)  # south porch roofs attached to front range
    s.column(-20.48,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.column(-7.08,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.column(-2.28,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.column(4.12,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.column(8.92,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.column(22.32,V1+1.62,0,3.88,0.12)  # porch post under porch roof edge
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.167,0.95,0.9,2.7)
    s.win(Bk,0.333,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.667,0.95,0.9,2.7)
    s.win(Bk,0.833,0.95,0.9,2.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 5.4m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
