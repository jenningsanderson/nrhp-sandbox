#!/usr/bin/env python3
"""Owyhee County Courthouse (82000357), ID 45, Murphy.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1936 single-story brick/concrete Art Deco courthouse, rectangular 105ft2in x 63ft plan lateral to street, additions both ends/rear in compatible reddish brick maintaining flat cornice, centered slightly outset entrance, five tall four-part windows each side plus one in end setbacks, cast-concrete square-arch entry with fluted pilasters, sunburst/frieze entablature, incised legend panel stepped above cornice, fluted concrete coping, four outset string courses above windows. Photos from north and entry viewed; lettering not modelled.
MATCH: Point-in-footprint named 'Owyhee County Courthouse', 2192.9 m2 merged original+additions complex (original alone ~615 m2); identity exact by name+point, footprint_problem merged. Modelled original front block with end/rear additions inside merged outline, front NE. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 66.9m at -45deg, v depth 51.2m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: front windows enlarged to tall four-part (0.85-4.05 m, centre mullion), entry rebuilt as framed door+sidelights on the surround face (was buried door + black recess slab), sunbursts enlarged with rays, legend panel brick with concrete frame/stepped coping, addition end/rear windows+door added. Stage-5 fix (HELD round): original 32.1x19.2 m block rebuilt inside merged outline with end setbacks; additions subordinate/set back with own plain coping; full-width coping slab removed; five regular four-part windows per side on wall plane; fluted pilasters/sunburst/stepped legend panel. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="82000357"; NAME="Owyhee County Courthouse"; GERS="12876172-8bb0-4edf-bed2-c6961038938f"
ANG=-45; EAVE=4.7; TOTAL=5.5; W=66.92; D=51.18
U0=-33.05; U1=33.87; V0=-25.52; V1=25.67
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-116.551157214,43.216721477)
FOOTPRINTS=[
 {'gersId': '12876172-8bb0-4edf-bed2-c6961038938f', 'version': 3, 'outline': [[-116.5508409, 43.2168177], [-116.5511943, 43.2170681], [-116.5512727, 43.2170112], [-116.5513051, 43.2170358], [-116.5514283, 43.2169428], [-116.551321, 43.2168627], [-116.5512593, 43.2169096], [-116.5511949, 43.2168646], [-116.5514176, 43.2167063], [-116.5513211, 43.2166487], [-116.5513264, 43.2165597], [-116.551254, 43.2165577], [-116.5512514, 43.2165353], [-116.5513022, 43.216503], [-116.5512271, 43.2164463], [-116.5511789, 43.2164776], [-116.5510447, 43.2163779], [-116.5507846, 43.2165616], [-116.5509562, 43.2166809], [-116.5508613, 43.2167517], [-116.5508436, 43.2167649], [-116.5508731, 43.2167884], [-116.5508409, 43.2168177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001700000026b330fa40235dc0d358b1aec09b4540770f75c446235dc09f4033e3c89b45405e6b4a0d48235dc0d06ee305c79b45408da72f9548235dc0d5873fd4c79b4540b0a5ec994a235dc0248d1bc8c49b45404626e0d748235dc0731c2e28c29b45406a4716d547235dc01f189bb1c39b4540354ef9c646235dc07f541e38c29b4540159c0b6d4a235dc028ab3308bd9b454010864bd848235dc0479c0425bb9b4540f85a86ee48235dc0d7906e3ab89b45408272dbbe47235dc03799a729b89b4540f3b7f3b347235dc0fbf6bf6db79b45409fcd058948235dc0323ecc5eb69b4540d0ca074e47235dc08ceb2983b49b4540b26fdd8346235dc08528ba89b59b45409648fd5044235dc0e0096245b29b4540fd080d0e40235dc0e3c85e4ab89b4540d221cbdd42235dc07c952133bc9b45407308c14f41235dc01c6d0b85be9b45407fcd830541235dc0da35c6f3be9b4540c12f3f8141235dc07a13e8b8bf9b454026b330fa40235dc0d358b1aec09b4540",-116.551157214,43.216721477)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    # original block at stated scale inside merged outline: 105ft2in x 63ft = 32.1 x 19.2 m
    pwalls(-16.0,16.0,-2.0,17.2,0,EAVE)
    s.box(-15.7,15.7,-1.7,16.9,EAVE,EAVE+0.22,mat='roof')  # original flat roof, inset
    s.band(-16.0,16.0,-2.0,17.2,EAVE-0.14,EAVE+0.1,mat='trim',off=0.1)  # fluted concrete coping, original only
    # original end setbacks (window form each end, blind west/vault side kept as form)
    for a,b in ((-18.5,-16.0),(16.0,18.5)):
        s.walls(a,b,-0.5,15.7,0,EAVE-0.15)
        s.box(a+0.25,b-0.25,-0.25,15.45,EAVE-0.15,EAVE+0.02,mat='roof')
        s.band(a,b,-0.5,15.7,EAVE-0.29,EAVE-0.05,mat='trim',off=0.08)
        s.win(((a,15.7),(b,15.7)),0.5,1.25,0.9,3.95)  # setback tall window
    # later additions subordinate and set well back from original front, plain coping each
    for a,b in ((-23.0,-18.5),(18.5,23.0)):
        pwalls(a,b,-1.0,14.5,0,EAVE-0.4)
        s.box(a+0.25,b-0.25,-0.75,14.25,EAVE-0.4,EAVE-0.22,mat='roof')
        s.band(a,b,-1.0,14.5,EAVE-0.52,EAVE-0.32,mat='trim',off=0.07)
        s.win(((a,14.5),(b,14.5)),0.5,1.25,0.95,3.8)  # addition front window
        for t in (0.3,0.55,0.8): s.win(((b if b>0 else a,-1.0),(b if b>0 else a,14.5)),t,1.15,1.0,3.6)  # addition end windows
    pwalls(-13.0,13.0,-12.0,-2.0,0,EAVE-0.55)  # rear addition
    s.box(-12.7,12.7,-11.7,-2.3,EAVE-0.55,EAVE-0.38,mat='roof')
    s.band(-13.0,13.0,-12.0,-2.0,EAVE-0.66,EAVE-0.48,mat='trim',off=0.07)
    for u in (-10.0,-5.0,5.0,10.0): s.win(((-13.0,-12.0),(13.0,-12.0)),(u+13.0)/26.0,1.25,0.95,3.6)  # rear addition windows
    s.win(((-13.0,-12.0),(13.0,-12.0)),0.5,1.4,0.25,3.0,'door')  # rear addition door
    # five tall four-part windows each side of entry, regular 2.7 m rhythm, on the wall plane
    for u in (-14.0,-11.3,-8.6,-5.9,-3.2,3.2,5.9,8.6,11.3,14.0):
        s.win(((-16.0,17.2),(16.0,17.2)),(u+16.0)/32.0,1.45,0.85,4.05)  # tall four-part window
        for h in (1.62,2.42,3.22): s.box(u-0.72,u+0.72,17.24,17.34,h,h+0.09,mat='trim')  # four-part transom bars
        s.box(u-0.045,u+0.045,17.24,17.34,0.85,4.05,mat='trim')  # centre mullion
    # cast-concrete square-arch entry: fluted pilasters, sunburst entablature, stepped legend panel
    s.box(-2.7,2.7,16.9,17.85,0,3.65,mat='trim')  # cast-concrete entry surround block
    s.win(((-2.7,17.86),(2.7,17.86)),0.5,2.0,0.2,3.05,'door')  # entry door ON surround face (was buried)
    for u in (-1.75,1.75): s.win(((-2.7,17.86),(2.7,17.86)),(u+2.7)/5.4,0.7,0.55,3.05)  # entry sidelights
    s.box(-1.15,1.15,17.86,17.98,3.12,3.42,mat='accent')  # transom panel over door
    for u in (-2.45,2.45):
        s.box(u-0.3,u+0.3,17.7,18.0,0.3,3.65,mat='trim')  # pilaster
        for du in (-0.16,0.0,0.16): s.box(u+du-0.035,u+du+0.035,17.98,18.05,0.45,3.5,mat='accent')  # fluting
    s.box(-3.1,3.1,16.9,18.0,3.65,4.3,mat='trim')  # entablature
    def quad(mat,a,b,c,d): s.B.g.quad(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]),P(s.T(d[0],d[1]),d[2]))
    for u in (-1.85,1.85):
        s.win(((-3.1,18.0),(3.1,18.0)),(u+3.1)/6.2,0.95,3.7,4.26,'disc',mat='accent')  # sunburst disc, enlarged
        for du,dh in ((-0.42,0.1),(-0.24,0.34),(0.0,0.44),(0.24,0.34),(0.42,0.1)):  # sunburst rays
            quad('trim',(u-0.035,18.06,3.98),(u+0.035,18.06,3.98),(u+du+0.035,18.06,3.98+dh),(u+du-0.035,18.06,3.98+dh))
    s.box(-3.4,3.4,17.0,17.95,4.3,5.15,mat='wall')  # legend panel (brick field, lettering not modelled)
    s.box(-3.15,3.15,17.9,18.02,4.48,4.98,mat='trim')  # incised concrete legend tablet
    s.box(-3.55,3.55,16.95,18.0,5.08,5.24,mat='trim')  # stepped coping, lower step
    s.box(-2.9,2.9,17.05,17.9,5.24,TOTAL,mat='wall')  # stepped panel top above cornice
    s.box(-3.05,3.05,17.0,17.95,TOTAL-0.1,TOTAL+0.04,mat='trim')  # top coping
    for h in (4.16,4.3,4.44,4.58): s.box(-15.8,15.8,17.18,17.36,h,h+0.09,mat='trim')  # four string courses above tall windows
    s.box(-3.4,3.4,18.0,19.5,0,0.32,mat='accent'); s.steps(((-16.0,17.2),(16.0,17.2)),0.5,w=3.2,top=0.35,n=2)  # terrace/risers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 5.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
