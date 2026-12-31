#!/usr/bin/env python3
"""First Baptist Church of Tiverton (13000569), Tiverton, Newport County, RI.
Evidence: 1841 Greek Revival east-facing front-gable church, 'approximately 45 feet by 55 feet', two bays wide three deep, rubblestone stucco walls, asphalt roof plain box cornice partial returns, hipped-roof belfry set back from facade with louvered openings/pilasters/frieze/cornice and copper rooster weathervane, two facade door pairs with blind transoms and marble tablet, three tall 16-over-16 windows each side with shutters, two brick chimneys lancet caps near east end, 1958 Fellowship Hall 30x60ft off northwest corner wood shingles.
Match: Top candidates score30 polygon-overlap only at parcel point ~110m away. Rematch at published 41.56167,-71.14278: reassigned provisional to a84cba50 v2 area498m2 merged church+Fellowship Hall footprint; documented church inset east, hall northwest.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="13000569"; NAME="First Baptist Church of Tiverton"; GERS="a84cba50-bf58-4860-bb10-1a7f278994c2"
ANG=14; EAVE=5.6; TOTAL=11.8
WALL=[0.88,0.85,0.78]; ROOF=[0.43,0.44,0.45]; ACCENT=[0.52,0.31,0.25]; TRIM=[0.96,0.95,0.91]; TEXTURE="ashlar"
ANCHOR=(-71.14300525, 41.56154025)
FOOTPRINTS=[
 {'gersId': 'a84cba50-bf58-4860-bb10-1a7f278994c2', 'version': 2, 'outline': [[-71.143007, 41.561489], [-71.142988, 41.561435], [-71.142766, 41.561477], [-71.142809, 41.561603], [-71.143046, 41.561558], [-71.143081, 41.56166], [-71.143202, 41.561637], [-71.143143, 41.561463], [-71.143007, 41.561489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000090000005706d50627c951c029081edfdec744401cee23b726c951c036ea211addc74440c43e011423c951c0643a747adec74440c4245cc823c951c0f12a6b9be2c74440b6f468aa27c951c05167ee21e1c7444074eb353d28c951c056bc9179e4c7444032aeb8382ac951c09d9ca1b8e3c74440afe9414129c951c000750305dec744405706d50627c951c029081edfdec74440",-71.14300525,41.56154025)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east (facade), v north
    s.walls(-1,15.8,-6.8,6.8,0,5.6); s.roof_gable(-1,15.8,-6.8,6.8,5.6,9.2,axis="u",over=0.35)
    # Fellowship Hall restored: pale wood-shingle walls, gable roof (stage-5
    # regression had roof-material walls and the gable call commented out)
    s.walls(-16,-4,-1,8,0,3.8,mat="wall"); s.roof_gable(-16,-4,-1,8,3.8,6.05,axis="u",over=0.3,gable="wall")
    for hh in (1.05,1.75,2.45,3.15): s.band(-16,-4,-1,8,hh,hh+0.07,mat="roof",off=0.045)  # shingle courses
    s.walls(-4,-1,3.5,6.5,0,3.2); s.box(-4.2,-0.8,3.3,6.7,3.2,3.45,mat="roof")
    # ==IDENT==
    for v in (-3.4,3.4):
        s.win(((15.8,-6.8),(15.8,6.8)),(v+6.8)/13.6,1.7,0.55,3.55,"door",mat="roof")
        s.win(((15.8,-6.8),(15.8,6.8)),(v+6.8)/13.6,1.7,4.25,4.85,mat="trim")  # blind transom panel
        s.steps(((15.8,-6.8),(15.8,6.8)),(v+6.8)/13.6,w=2.4,top=0.55,n=3)
        for dv in (-1.35,1.35): s.box(15.72,15.92,v+dv-0.22,v+dv+0.22,0.5,5.35,mat="trim")  # corner/door pilasters
    s.box(15.75,16.05,-1.1,1.1,3.9,5.0,mat="trim"); s.box(16.0,16.12,-0.85,0.85,4.35,4.55,mat="accent")  # marble tablet
    for u in (2.5,7.4,12.3):
        s.win(((-1,-6.8),(15.8,-6.8)),(u+1)/16.8,1.35,1.7,4.9,mat="roof")
        s.win(((15.8,6.8),(-1,6.8)),(15.8-u)/16.8,1.35,1.7,4.9,mat="roof")
    s.box(10.9,13.5,-1.4,1.4,8.2,8.65,mat="trim")  # belfry frieze base
    s.walls(11.0,13.4,-1.3,1.3,8.65,10.35,mat="wall")
    for seg in (((13.4,-1.3),(13.4,1.3)),((11.0,1.3),(11.0,-1.3)),((11.0,-1.3),(13.4,-1.3)),((13.4,1.3),(11.0,1.3))):
        s.win(seg,0.5,1.35,8.85,10.15,mat="roof")
        for k in range(5):  # louvre slats proud of opening
            hh=9.0+k*0.24; a,b=seg; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
            if a[0]==b[0]: s.box(mx-0.09,mx+0.09,my-0.68,my+0.68,hh,hh+0.1,mat="trim")
            else: s.box(mx-0.68,mx+0.68,my-0.09,my+0.09,hh,hh+0.1,mat="trim")
    for u in (11.0,13.4):
        for v in (-1.3,1.3): s.box(u-0.17,u+0.17,v-0.17,v+0.17,8.6,10.45,mat="trim")  # belfry pilasters
    s.box(10.85,13.55,-1.45,1.45,10.35,10.68,mat="trim")  # cornice
    s.pyramid(12.2,0,1.55,1.55,10.68,11.85)
    s.cyl(12.2,0,0.045,11.8,12.75,mat="accent",seg=8)  # copper rooster weathervane
    s.box(11.75,12.75,-0.05,0.05,12.55,12.68,mat="accent"); s.box(12.45,12.85,-0.06,0.06,12.68,13.0,mat="accent")
    s.cone(12.62,0,0.16,12.95,13.25,mat="accent",seg=8); s.box(11.7,12.05,-0.05,0.05,12.68,12.98,mat="accent")
    for v in (-2.8,2.8):
        s.chimney(13.8,v,7.5,9.9,w=0.75,mat="accent"); s.cone(13.8,v,0.42,9.9,10.45,mat="accent",seg=4)  # lancet caps
    for u in (-13,-10,-7):
        s.win(((-16,-1),(-4,-1)),(u+16)/12,1.1,1.2,3.1,mat="roof")
        s.win(((-4,8),(-16,8)),(-4-u)/12,1.1,1.2,3.1,mat="roof")
    s.win(((-16,8),(-16,-1)),0.5,1.5,0.4,3.0,"door",mat="roof")
    # ==MAT==
    for u in (2.5,7.4,12.3):
        for du in (-1.05,1.05):
            s.box(u+du-0.28,u+du+0.28,-6.9,-6.72,1.7,4.9,mat="roof"); s.box(u+du-0.28,u+du+0.28,6.72,6.9,1.7,4.9,mat="roof")  # shutters
    s.chimney(-6,3.5,5.2,7.6,w=0.7,mat="accent")  # Fellowship Hall brick chimney
    s.band(-1,15.8,-6.8,6.8,5.35,5.7,mat="trim",off=0.14)
    s.band(-1,15.8,-6.8,6.8,0,0.5,mat="trim",off=0.12)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 11.8m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
