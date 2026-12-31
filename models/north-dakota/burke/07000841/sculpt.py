#!/usr/bin/env python3
"""William E. Metzger House (1904-05 Queen Anne free classic), 112 Makee St, Portal.
Section 7 + Photos #2-7 viewed: balloon-frame clapboard, modified rectangular plan
34x32ft, asymmetrical facades, centered gable on each of four sides, steeply
pitched irregular hipped roof dominant front (NW) gable, asphalt shingles; porch
spans NW front, four tapered octagonal columns, no railing, dentil soffits;
granite foundation; drip-cap double-hung windows 9 per floor, art-glass windows,
three attic singles; two-story bay SE dining/master; SW side projection
(stair/service); central brick chimney; small pedimented back porch SE.
Match: point-in-footprint but merged/oversize; Queen Anne plan 34x32ft, NW porch, SE two-story bay located within NE portion of polygon. Chosen bdfaa3f5-dbbb-4f80-86d8-11eda8d75570 v1 score 90.0 0.0m 341.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: clapboard wall factor, centred gables on all four sides + attic singles, hipped porch roof, stouter porch columns, dentils, art-glass front window; merged-footprint/anchor caveat unchanged (cannot fix in geometry)."""
import sys
from pathlib import Path
REF="07000841"; NAME='Metzger, William E., House'; GERS="bdfaa3f5-dbbb-4f80-86d8-11eda8d75570"
ANG=45; EAVE=6.8; TOTAL=10.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.36, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-102.55359617500001,48.997347125)
FOOTPRINTS=[
 {"gersId": "bdfaa3f5-dbbb-4f80-86d8-11eda8d75570", "version": 1, "outline": [[-102.5535064, 48.9974306], [-102.5535784, 48.9973827], [-102.5536364, 48.9974203], [-102.553711, 48.9973707], [-102.5536525, 48.9973328], [-102.5537189, 48.9972886], [-102.5535894, 48.9972048], [-102.5533764, 48.9973465], [-102.5535064, 48.9974306]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001c881ba66ca359c0cc834fceab7f484069f118d46da359c0500c7f3caa7f484003f85dc76ea359c0ea6ee877ab7f4840df1b430070a359c08b3ed5d7a97f48405036e50a6fa359c0339de799a87f484056ab652170a359c039d62027a77f4840631a3c026ea359c005b52968a47f48403518d9846aa359c0d923d40ca97f48401c881ba66ca359c0cc834fceab7f4840",-102.55359617500001,48.997347125)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-3.2,7.2,-9.0,0.8,0,6.8)                    # main block 10.4x9.8m
    s.roof_hip(-3.2,7.2,-9.0,0.8,6.8,10.2,3.4,over=0.55)     # irregular hip approx.
    s.roof_gable(-1.2,5.2,-1.5,1.6,6.8,9.6,axis="v",over=0.35) # dominant front NW gable
    s.roof_gable(-1.2,5.2,-9.6,-6.5,6.8,9.4,axis="v",over=0.35) # SE gable
    s.roof_gable(4.6,7.6,-6.6,-2.4,6.8,9.2,axis="u",over=0.35)  # NE centred gable
    s.roof_gable(-3.6,-0.6,-6.6,-2.4,6.8,9.2,axis="u",over=0.35) # SW centred gable
    s.walls(-3.2,7.2,0.8,3.1,0,3.4,sides="EW")          # NW front porch
    s.roof_hip(-3.5,7.5,0.6,3.4,3.4,4.15,1.1,over=0.25) # hipped porch roof
    s.walls(0.6,4.6,-10.6,-9.0,0,6.4)                   # two-story SE bay
    s.roof_hip(0.6,4.6,-10.6,-9.0,6.4,7.6,1.2,over=0.3)
    s.walls(-5.0,-3.2,-6.5,-1.5,0,6.8)                  # SW stair/service projection
    s.roof_gable(-5.6,-2.8,-6.5,-1.5,6.8,8.8,axis="u",over=0.3)

def identity(s):
    s.win(((-3.2,0.8),(7.2,0.8)),0.72,1.15,0.5,3.1,"door")   # front vestibule door
    for u in (-1.6,1.2,5.6):
        s.win(((-3.2,0.8),(7.2,0.8)),(u+3.2)/10.4,1.05,1.2,3.1)
        s.win(((-3.2,0.8),(7.2,0.8)),(u+3.2)/10.4,1.05,4.2,6.1)
    s.win(((-3.2,0.8),(7.2,0.8)),0.5,0.9,7.4,8.8)           # attic single, front gable
    for _seg in (((7.2,-6.6),(7.2,-2.4)),((-3.2,-2.4),(-3.2,-6.6))):  # side attic singles
        s.win(_seg,0.5,0.9,7.2,8.6)
    s.win(((-3.2,0.8),(7.2,0.8)),0.5,1.1,4.2,6.1,mat="accent")  # front art-glass window
    for v in (-7.2,-4.1,-1.0):                          # NE side
        s.win(((7.2,0.8),(7.2,-9.0)),(0.8-v)/9.8,1.05,1.2,3.1)
        s.win(((7.2,0.8),(7.2,-9.0)),(0.8-v)/9.8,1.05,4.2,6.1)
    for u in (-1.6,5.8):                                # SE back + bay windows
        s.win(((7.2,-9.0),(-3.2,-9.0)),(7.2-u)/10.4,1.05,4.2,6.1)
    for h in (1.2,4.2):
        s.win(((4.6,-10.6),(0.6,-10.6)),0.5,2.2,h,h+1.9)
    s.win(((7.2,-9.0),(-3.2,-9.0)),0.18,1.1,0.5,2.9,"door")  # back door
    s.win(((-5.0,-1.5),(-5.0,-6.5)),0.5,1.0,3.4,5.6)        # SW art-glass stair window
    for u in (-2.7,0.4,3.6,6.7):                        # four porch columns
        s.column(u,3.0,0.35,3.4,r=0.21,mat="trim")          # tapered octagonal porch columns

def finish(s):
    s.box(-3.5,7.5,0.6,3.4,0.15,0.4,mat="trim")         # porch deck
    s.band(-3.2,7.2,-9.0,0.8,6.45,6.8,mat="trim",off=0.08)   # dentil soffit band
    s.brackets(((-3.2,3.35),(7.2,3.35)),3.4,n=14)            # porch dentils
    s.brackets(((-3.2,0.95),(7.2,0.95)),6.45,n=14)           # eave dentils front
    s.band(-3.2,7.2,-9.0,0.8,0,0.8,mat="accent",off=0.05)    # granite foundation
    s.chimney(2.0,-4.1,8.6,11.0,0.8,mat="accent")       # central brick chimney
    s.steps(((-3.2,3.1),(7.2,3.1)),0.72,w=2.2,top=0.35,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories+attic eave 6.8m/ridge 10.6m from photos; plan 10.4x9.8m (34x32ft) within merged footprint. Frame u NE, v NW, front +v.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
