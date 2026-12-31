#!/usr/bin/env python3
"""Curry County Courthouse (87000881), 700 blk. of Main St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1936 Art Deco courthouse, three-and-a-half stories, cruciform plan, blond brick and cast concrete, flat roof, geometric cast-concrete cornice, symmetrical east facade, recessed third-story jail, paired 1/1 windows, broad entry stairs, fluted pilasters, Zia-form spandrels on north/south wings and northwest chimney; 1954 two-story addition behind.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Named Curry County Court House, score 114.5, point-in-footprint. Footprint includes later addition, modelled lower and flagged.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87000881'; NAME='Curry County Courthouse'; GERS='95d8abe4-7381-4ab6-8061-1648c2afb01e'
ANG=0; EAVE=11.0; TOTAL=14.2
WALL=[0.82, 0.72, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE='brick'
ANCHOR=(-103.20585592105263,34.405138921052625)
FOOTPRINTS=[{'gersId': '95d8abe4-7381-4ab6-8061-1648c2afb01e', 'version': 2, 'outline': [[-103.2057634, 34.4050223], [-103.2055411, 34.4050216], [-103.2055403, 34.4052059], [-103.2055394, 34.4053901], [-103.205761, 34.4053908], [-103.2057617, 34.4052533], [-103.2058019, 34.4052534], [-103.2058017, 34.4052892], [-103.2060576, 34.40529], [-103.2060584, 34.4051195], [-103.2061538, 34.4051198], [-103.2061545, 34.4049684], [-103.206111, 34.4049683], [-103.2061114, 34.4048795], [-103.2058692, 34.4048787], [-103.2058681, 34.4051184], [-103.2058028, 34.4051182], [-103.2058026, 34.4051761], [-103.2057626, 34.405176], [-103.2057634, 34.4050223]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000014000000ae6d403a2bcd59c04a534ec5d7334140f89edb9527cd59c038166fbfd7334140a4a0809227cd59c0b85274c9dd3341408742ba8e27cd59c0a3cfa2d2e3334140b4722f302bcd59c0b50c82d8e33341403d111f332bcd59c04c0c1357df334140197dbbdb2bcd59c0e1cbe957df33414084bde4da2bcd59c004b63984e0334140e745370c30cd59c0abb2ef8ae03341403b44920f30cd59c066bcadf4da3341408d3cb59f31cd59c025fb31f7da33414016dba4a231cd59c0ecf42801d6334140231631ec30cd59c057355200d63341404c95deed30cd59c011a96917d33341403c5002f62ccd59c06aacb310d33341408a3265f12ccd59c0018173ebda33414037db81df2bcd59c0d701c6e9da334140a21babde2bcd59c0774f79cfdc3341405b6fe5362bcd59c0e28fa2cedc334140ae6d403a2bcd59c04a534ec5d7334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-18.5,29,-13,16.7,0,11.0)
    s.box(-18.38,28.88,-12.88,16.58,10.78,11.0,mat='roof')
    s.band(-18.5,29,-13,16.7,10.62,11.0,mat='trim',off=0.05)
    s.walls(-8,20,-8,12,11.0,14.2)
    s.box(-7.88,19.88,-7.88,11.88,13.979999999999999,14.2,mat='roof')
    s.band(-8,20,-8,12,13.819999999999999,14.2,mat='trim',off=0.05)
    s.walls(-27.4,-1,-28.8,-2,0,7.0)
    s.box(-27.279999999999998,-1.12,-28.68,-2.12,6.78,7.0,mat='roof')
    s.band(-27.4,-1,-28.8,-2,6.62,7.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((29, -13), (29, 16.7)),t,2.4,0.4,3.8,'door')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((29, -13), (29, 16.7)),t,1.15,1.2,3.5,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((29, -13), (29, 16.7)),t,1.15,4.6,6.9,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((29, -13), (29, 16.7)),t,1.15,8.0,10.3,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-18.5, 16.7), (29, 16.7)),t,1.15,4.6,6.9,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-18.5, 16.7), (29, 16.7)),t,1.15,8.0,10.3,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-18.5, -13), (29, -13)),t,1.15,4.6,6.9,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-18.5, -13), (29, -13)),t,1.15,8.0,10.3,'rect')
def refinement(s):
    [s.box(28.85,29.25,v-.35,v+.35,0,11.2,mat='trim') for v in range(-11,17,4)]  # fluted pilasters
    s.steps(((29,-13),(29,16.7)),.5,w=5.0,top=.45,n=3)
    s.box(29.05,29.22,-8,-3,3.8,4.6,mat='accent')  # Zia spandrel panel
    s.box(29.05,29.22,7,12,3.8,4.6,mat='accent')
    s.chimney(-15,13.5,11.0,13.6,1.0)
    # stage-5: central projecting bay, Zia spandrels, cornice dentils, flat segmented caps
    s.walls(29,30.3,-4.2,4.2,0,11.45); s.box(28.95,30.45,-4.35,4.35,11.45,11.68,mat='trim')
    for h0 in (1.2,4.6,8.0):
        s.box(30.30,30.46,-1.5,-0.25,h0,h0+2.3,mat='accent')
        s.box(30.30,30.46,0.25,1.5,h0,h0+2.3,mat='accent')  # paired windows, central bay
    s.box(30.30,30.48,-1.25,1.25,0.35,3.9,mat='accent')  # entry doors
    s.steps(((30.3,-4.2),(30.3,4.2)),0.5,w=6.4,top=0.55,n=4)  # broad entry stairs
    for v in (-8.5,8.5):  # Zia spandrel panels: circle + rays as geometry
        s.box(29.02,29.20,v-1.5,v+1.5,3.75,4.75,mat='trim')
        s.box(29.20,29.30,v-0.42,v+0.42,3.98,4.52,mat='accent')
        for dv in (-1.05,-0.72,0.72,1.05): s.box(29.20,29.30,v+dv-0.11,v+dv+0.11,4.08,4.42,mat='accent')
    for (u0,u1,v0,v1,h) in ((-18.5,29,-13,16.7,11.0),(-8,20,-8,12,14.2)):
        n=max(2,int((u1-u0)//10))
        for i in range(n): s.box(u0+i*(u1-u0)/n,u0+(i+1)*(u1-u0)/n-0.08,v0,v1,h,h+0.16,mat='roof')
        s.band(u0,u1,v0,v1,h,h+0.55,mat='trim',off=0.05)  # geometric cornice/parapet
    for v in range(-12,17,2): s.box(29.02,29.20,v-0.32,v+0.32,10.35,10.78,mat='trim')  # dentils
    for t in (0.14,0.38,0.62,0.86):  # recessed third-storey jail windows
        s.win(((-8,-8),(20,-8)),t,1.0,11.7,13.7,'rect')
        s.win(((20,-8),(20,12)),t,1.0,11.7,13.7,'rect')
    # stage-6: vertical hierarchy + large Zia spandrels on three faces
    s.walls(29,30.6,-4.6,4.6,0,12.3); s.box(28.9,30.85,-4.85,4.85,12.3,12.75,mat='trim')
    s.box(29.4,30.7,-3.2,3.2,12.75,13.35,mat='wall'); s.box(29.7,30.7,-1.8,1.8,13.35,13.9,mat='trim')
    for v in range(-11,17,4): s.box(28.8,29.45,v-0.52,v+0.52,0,11.35,mat='trim')
    for v in (-8.5,8.5):  # large Zia: disc + rays, east face
        s.box(29.0,29.34,v-2.3,v+2.3,3.55,5.15,mat='trim')
        s.win(((29.34,v-2.3),(29.34,v+2.3)),0.5,1.5,3.85,5.35,'disc')
        for dv in (-1.85,-1.35,1.35,1.85): s.box(29.34,29.5,v+dv-0.14,v+dv+0.14,4.05,4.95,mat='accent')
    for u in (-8,14):  # Zia panels, north/south wings
        for vv,sg in ((16.7,1),(-13,-1)):
            s.box(u-2.3,u+2.3,vv,vv+sg*0.34,3.55,5.15,mat='trim')
            s.box(u-0.55,u+0.55,vv+sg*0.34,vv+sg*0.5,3.9,4.9,mat='accent')
            for du in (-1.85,-1.35,1.35,1.85):
                s.box(u+du-0.14,u+du+0.14,vv+sg*0.34,vv+sg*0.5,4.05,4.85,mat='accent')
    s.steps(((30.6,-5),(30.6,5)),0.5,w=9.0,top=0.6,n=4)  # broad entry stairs
    for v in range(-12,17,2): s.box(29.0,29.34,v-0.42,v+0.42,10.25,10.85,mat='trim')
    s.band(-27.4,-1,-28.8,-2,7.0,7.55,mat='trim',off=0.1)  # 1954 addition cornice break
    s.box(30.6,30.82,-1.45,1.45,0,4.2,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 11.0m/total 14.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
