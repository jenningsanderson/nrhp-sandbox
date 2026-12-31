#!/usr/bin/env python3
"""Bristol Customshouse and Post Office (72000015), Bristol, Bristol County, RI.
Evidence: 1858 Ammi B. Young Renaissance Revival rectangular palazzo, deep red brick on granite base, low hipped roof behind heavy decorated entablature/cornice.
Evidence: Front (west) wall three large arched openings on each of two stories, greyish sandstone arch moldings and belt course; centre first-floor doorway flanked by iron-barred windows.
Evidence: Second-story arches with granite sills and shallow iron balcony on brackets across them; sides/rear similar with some blind recesses, browner sandstone; one altered rear chimney extant, front dormer gone.
Evidence: Photo p.1 entrance front: 3+3 arches, balcony, cornice, hip roof; upper ceiling about 17 ft (Text continuation).
Match: Chosen 96005301 score 37.6 dist 2.4m area 95.4m2, rectangular palazzo plan on Hope St frontage. Margin over next is small, so identity is flagged assumptive/moderate: rejected e3b01545 (score 34.9, 5.1m, irregular plan east/south) as the attached modern YMCA/annex fabric described in Section 7, and 3a939657/ada176b6/5ed3fe87 as neighbouring houses. Footprint 11.6x8.4m is smaller than the roughly 46x32ft building reported elsewhere, an ML/OSM under-read noted as a gap.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 16 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="72000015"; NAME="Bristol Customshouse and Post Office"; GERS="96005301-6652-4a8d-b46a-9359dd257adc"
ANG=16; EAVE=8.6; TOTAL=11.0
WALL=[0.42, 0.14, 0.10]; ROOF=[0.42, 0.42, 0.40]; ACCENT=[0.08, 0.08, 0.09]; TEXTURE="brick"; TRIM=[0.55, 0.50, 0.44, 1]
ANCHOR=(-71.274791, 41.66626975)
FOOTPRINTS=[
 {'gersId': '96005301-6652-4a8d-b46a-9359dd257adc', 'version': 2, 'outline': [[-71.2748445, 41.6662195], [-71.2747105, 41.6662475], [-71.2747375, 41.6663205], [-71.2748715, 41.6662915], [-71.2748445, 41.6662195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000012bf620d97d151c08e3a3aae46d544408a5759db94d151c058c51b9947d54440075f984c95d151c0c2137afd49d544408fc6a17e97d151c0280d350a49d5444012bf620d97d151c08e3a3aae46d54440",-71.274791,41.66626975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 judge fix: footprint front is only 8.4m vs ~46x32ft reported;
    # massing rooted on footprint centre, widened partway to 11.2m front /
    # 10.0m deep (gap to documented ~14.0m front remains, see README).
    # Deep-red brick wall, grey granite base, greyish sandstone trim (TRIM).
    s.walls(-5.0,5.0,-5.6,5.6,0,8.6)
    s.band(-5.0,5.0,-5.6,5.6,0,0.85,mat="roof",off=0.15)  # raised granite base
    s.band(-5.0,5.0,-5.6,5.6,3.92,4.28,mat="trim",off=0.14)  # belt course
    # heavy entablature/cornice, projecting well past the low hip behind it
    s.band(-5.0,5.0,-5.6,5.6,7.95,8.45,mat="trim",off=0.24)
    s.band(-5.0,5.0,-5.6,5.6,8.45,8.85,mat="trim",off=0.34)
    s.roof_hip(-4.8,4.8,-5.4,5.4,8.85,9.7,3.4,over=0.08)
    front=((-5.0,-5.6),(-5.0,5.6))
    for v in (-3.73,3.73):  # flanking first-floor arches, iron-barred
        t=(v+5.6)/11.2
        s.win(front,t,1.6,0.75,3.65,"arch")
        for dv in (-0.42,0.0,0.42):
            s.box(-5.14,-5.06,v+dv-0.035,v+dv+0.035,0.85,3.45,mat="accent")
    s.win(front,0.5,1.7,0.15,3.65,"arch")  # centre arched doorway only, no window behind
    for v in (-3.73,0.0,3.73):
        s.win(front,(v+5.6)/11.2,1.55,4.65,7.85,"arch")
    for v in (-1.87,1.87):  # torchere piers with globe
        s.box(-5.22,-4.98,v-0.13,v+0.13,2.1,2.6,mat="accent")
        s.cyl(-5.18,v,0.15,2.6,2.95,mat="trim",seg=10)
    s.box(-5.58,-4.95,-4.65,4.65,4.32,4.52,mat="accent")  # shallow iron balcony
    s.rail(((-5.52,-4.6),(-5.52,4.6)),4.52,5.35,n=17)
    s.brackets(((-5.35,-4.3),(-5.35,4.3)),4.32,n=7)
    s.steps(front,0.5,w=2.4,top=0.55,n=3)
    # sides/rear similar to front, some blind recesses (rear-most lower bay
    # each side + one rear bay blind; positions inferred, text gives no bay)
    for seg in (((-5.0,-5.6),(5.0,-5.6)),((5.0,5.6),(-5.0,5.6))):
        for i,t in enumerate((0.2,0.5,0.8)):
            s.win(seg,t,1.35,0.85,3.55,"arch",mat="wall" if i==2 else "accent")
            s.win(seg,t,1.3,4.75,7.75,"arch")
    rear=((5.0,-5.6),(5.0,5.6))
    for i,t in enumerate((0.32,0.68)):
        s.win(rear,t,1.3,0.85,3.55,"arch",mat="wall" if i==0 else "accent")
        s.win(rear,t,1.25,4.75,7.75,"arch")
    s.chimney(3.9,0,8.9,10.9,w=0.8,mat="wall")  # one extant rear chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m from two tall stories (17ft upper ceiling) in photo; hip ridge 10.4m, rear chimney 11.0m. Overture height 5.67m rejected as ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
