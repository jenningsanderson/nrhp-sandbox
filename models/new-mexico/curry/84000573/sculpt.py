#!/usr/bin/env python3
"""Old Clovis Post Office (84000573), 4th and Mitchell Sts., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1931 two-story main rectangle with smaller one-story rear loading rectangle, sandstone basement/podium, tan textured brick, truncated hipped French-tile roof, wide coffered eaves/dentils, arched portico with sandstone trim and iron lamps, 8/8 windows with sidelights/fanlights, end-bay 4/4 windows and relief panels.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Nearest merged complex, 20.1 m. Rejected candidate 1, a shallow 29.2x11.2 m rectangle too shallow for main-plus-rear plan; historic building modelled as southeast subset of merged footprint, provisional.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='84000573'; NAME='Old Clovis Post Office'; GERS='8a90d587-e006-49d3-89aa-3d4c3a07a1d0'
ANG=0; EAVE=8.0; TOTAL=9.85
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.5, 0.34, 0.28, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE='brick'
ANCHOR=(-103.2175265375,34.40251208125)
FOOTPRINTS=[{'gersId': '8a90d587-e006-49d3-89aa-3d4c3a07a1d0', 'version': 2, 'outline': [[-103.2176213, 34.4028263], [-103.2178749, 34.4028252], [-103.2178737, 34.4026219], [-103.2177897, 34.4026222], [-103.2177881, 34.4023705], [-103.2177585, 34.4023706], [-103.2177579, 34.4022708], [-103.2176421, 34.4022713], [-103.2176402, 34.4019807], [-103.2173648, 34.4019819], [-103.2173671, 34.4023429], [-103.2171226, 34.402344], [-103.2171244, 34.4026248], [-103.2170369, 34.4026251], [-103.2170396, 34.4030588], [-103.2176228, 34.4030563], [-103.2176213, 34.4028263]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000006f9ae381edcd59c0fe3beccf8f334140a28790a9f1cd59c09900b2c68f334140250a88a4f1cd59c0a2934a1d89334140f6b93544f0cd59c061d2ce1f8933414050bd7f3df0cd59c0063065e08033414044fb58c1efcd59c09aef3be18033414085bcd4beefcd59c060110d9c7d334140e66e21d9edcd59c049cf3ea07d334140e05229d1edcd59c0c50f841a743341404dd30c4ee9cd59c0bf0a9524743341407d6eb257e9cd59c08fa3def87f3341403d8e3056e5cd59c0f4de180280334140794abd5de5cd59c07e479e35893341409de1bceee3cd59c03d86223889334140f7fb0ffae3cd59c0b82e466e973341404b372e88edcd59c030794d59973341406f9ae381edcd59c0fe3beccf8f334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(16,44,-12,8,0,8.0)
    s.roof_hip(16,44,-12,8,8.0,9.85,8.4,over=0.55)
    s.walls(20,40,8,13,0,4.0)
    s.box(20.12,39.88,8.12,12.88,3.78,4.0,mat='roof')
    s.band(20,40,8,13,3.62,4.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((16, -12), (44, -12)),t,2.0,0.4,3.6,'arch')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((16, -12), (44, -12)),t,1.25,1.0,3.8,'arch')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((16, -12), (44, -12)),t,1.15,5.0,7.3,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((44, -12), (44, 8)),t,1.1,5.0,7.3,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((16, -12), (16, 8)),t,1.1,1.0,3.6,'rect')
def refinement(s):
    s.box(25,35,-14.8,-12,4.7,5.15,mat='trim')  # arched portico roof slab
    [s.column(u,-14.45,.35,4.7,0.13) for u in (25.6,28.2,31.8,34.4)]
    s.band(16,44,-12,8,7.55,8.05,mat='trim',off=0.16)  # dentil/eave line
    s.box(18,24,-12.18,-12.05,4.15,4.75,mat='accent')  # relief panel
    s.box(36,42,-12.18,-12.05,4.15,4.75,mat='accent')
    # stage-5: sandstone podium, arched portico, dentil eaves, relief panels, end/rear windows
    s.band(16,44,-12,8,0,1.25,mat='trim',off=0.09)  # sandstone podium
    s.box(24.6,35.4,-15.0,-11.9,4.7,5.25,mat='trim')  # portico entablature
    for u in (26,28.7,31.3,34): s.win(((16,-12),(44,-12)),(u-16)/28,1.7,0.4,4.55,'arch')
    for u in range(17,44,2): s.box(u-0.3,u+0.3,-12.42,-12.24,7.18,7.55,mat='trim')  # dentils
    s.band(16,44,-12,8,7.55,8.02,mat='trim',off=0.42)  # wide coffered eave
    for u in (19.5,40.5):  # relief panels with inset geometry
        s.box(u-1.7,u+1.7,-12.20,-12.06,4.05,4.95,mat='trim')
        s.box(u-0.55,u+0.55,-12.30,-12.20,4.28,4.72,mat='accent')
    s.steps(((16,-15.0),(44,-15.0)),0.5,w=6.0,top=0.45,n=3)
    for t in (0.14,0.38,0.62,0.86):
        s.win(((44,-12),(44,8)),t,1.1,1.0,3.6,'rect')
        s.win(((16,8),(44,8)),t,1.1,5.0,7.3,'rect')
    for u in (25.6,34.4): s.cyl(u,-14.45,0.16,4.7,5.6,mat='accent',seg=8)  # iron lamps
    # stage-6: full-scale arched portico + coffered eave; historic block legible
    s.box(24.2,35.8,-15.6,-11.8,4.85,5.55,mat='trim')  # deep portico entablature
    s.box(24.2,35.8,-15.75,-15.35,5.55,6.05,mat='trim')  # portico parapet
    for u in (25.4,28.6,31.4,34.6): s.column(u,-15.15,0.35,4.85,0.3,mat='trim')
    for u in (27,30,33):
        s.win(((16,-12),(44,-12)),(u-16)/28,2.3,0.3,4.7,'arch')
        s.box(u-1.35,u+1.35,-12.42,-12.18,4.35,4.75,mat='trim')
    s.band(16,44,-12,8,7.5,8.15,mat='trim',off=0.62)  # wide coffered eave
    for u in range(17,44,2): s.box(u-0.34,u+0.34,-12.78,-12.5,7.05,7.5,mat='trim')
    for u in (19.5,40.5):
        s.box(u-2.1,u+2.1,-12.38,-12.12,3.9,5.15,mat='trim')
        s.box(u-0.85,u+0.85,-12.56,-12.38,4.15,4.9,mat='accent')
    for u in (16.4,43.6): s.box(u-0.55,u+0.55,-12.45,-11.95,0,8.1,mat='trim')  # end pilasters
    s.steps(((16,-15.6),(44,-15.6)),0.5,w=8.0,top=0.5,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.0m/total 11.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
 photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    # stage-6: every material carries explicit evidence baseColorFactor, no texture
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    _trim=[min(1.0,c+0.20) for c in WALL[:3]]+[1]  # pale stone/stucco trim from wall colour
    _cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":_trim}
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]=_cols.get(m["name"],WALL)
        m["pbrMetallicRoughness"].pop("baseColorTexture",None)
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
