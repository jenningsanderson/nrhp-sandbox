#!/usr/bin/env python3
"""Portsmouth Friends Meetinghouse Parsonage and Cemetery (73000053), Portsmouth, Newport County, RI.
Evidence: Meeting house built 1699-1702: large plain two-story shingled frame building, two end interior brick chimneys, moderately tall hipped roof, facing east near Quaker Hill crest; present form two bays deep five slightly irregular bays long, 15/15 sash main level 10/15 gallery (10/10 above front vestibule), enclosed vestibule and small one-story hip-roofed south office ell late-19th-century, small enclosed pedimented north portico. Men's meeting southern two-thirds, women's northern third; Middle Road east, Hedley Street south, cemetery south/west/north, parsonage north (separate, later). Photo 1: white east long facade, hip roof, vestibule with two white doors, end chimneys.
Match REMATCHED stage-3 resculpt: previous d8f929fe E-W rectangle north of site rejected (published coords outside it, long axis contradicts east-facing N-S arrangement). Pool search around 11 Middle Rd/2232 E Main: no footprint contains either published coord (41.59111,-71.25444 / 41.590565,-71.254086); chosen 96f7f32b v4 area232m2, 20.5x10.5m N-S long axis at 77deg, east vestibule bulge and south-west office-ell bulge in outline, place coord 41.590578,-71.254106 ~6m east of its east facade. d8f929fe is the separate E-W building immediately north; 43c877d5 small cottage NE is parsonage candidate, scoped separate later. One-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 77 deg (NNE long axis), east facade at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate, resculpt)."""
import json, sys
from pathlib import Path
REF="73000053"; NAME="Portsmouth Friends Meetinghouse Parsonage and Cemetery"; GERS="96f7f32b-2a54-40f4-8402-2c45e1043371"
ANG=77; EAVE=6.8; TOTAL=9.8
WALL=[0.93, 0.92, 0.88]; ROOF=[0.52, 0.40, 0.32]; ACCENT=[0.15, 0.18, 0.21]; TRIM=[0.96, 0.95, 0.92]; TEXTURE="clapboard"
ANCHOR=(-71.25427533, 41.59056679)
FOOTPRINTS=[
 {'gersId': '96f7f32b-2a54-40f4-8402-2c45e1043371', 'version': 4, 'outline': [[-71.2541814, 41.5906147], [-71.2541989, 41.5906183], [-71.2541865, 41.5906519], [-71.2543071, 41.5906767], [-71.2543597, 41.590534], [-71.2543896, 41.5905402], [-71.254402, 41.5905066], [-71.2542649, 41.5904783], [-71.254247, 41.5905268], [-71.2542162, 41.5905204], [-71.2541814, 41.5906147]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000b0000001810108244d051c0b884324399cb4440788b76cb44d051c0a675656199cb44406c25749744d051c0fee8407b9acb44400069499146d051c02e814a4b9bcb4440e73ae86d47d051c089963c9e96cb4440521c51eb47d051c095fc3ed296cb44405e82531f48d051c03c8963b895cb4440538149e045d051c0b4bffdca94cb4440cb86359545d051c0adb4d66196cb44404247061445d051c078cf262c96cb44401810108244d051c0b884324399cb4440",-71.25427533,41.59056679)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2
    # main meetinghouse: five bays long N-S (u), two deep (v), east facade -v
    s.walls(-9.5,11,-5,5.5,0,6.8); s.roof_hip(-9.5,11,-5,5.5,6.8,9.8,4.5)
    s.walls(2,7.5,-7.4,-5,0,3.4); s.roof_hip(2,7.5,-7.4,-5,3.4,4.6,1.8)  # enclosed east vestibule
    s.walls(-9.5,-5.5,5.3,8.4,0,3.2); s.roof_hip(-9.5,-5.5,5.3,8.4,3.2,4.3,1.4)  # south office ell
    s.walls(11,13,-1.5,1.5,0,3.0); s.roof_gable(11,13,-1.5,1.5,3.0,3.9,axis="u",over=0.2)  # north portico
    # east facade: gallery windows five bays, foreshortened above vestibule; main level clear of vestibule
    for u in (-7.5,-3.5,0.5,8.5):
        s.win(((-9.5,-5),(11,-5)),(u+9.5)/20.5,1.1,1.25,3.65)
        s.win(((-9.5,-5),(11,-5)),(u+9.5)/20.5,1.05,4.35,6.25)
    s.win(((-9.5,-5),(11,-5)),(4.7+9.5)/20.5,1.05,5.0,6.25)  # 10/10 above vestibule
    for u in (-7.5,-3.5,0.5,4.7,8.5):  # west facade five bays
        s.win(((11,5.5),(-9.5,5.5)),(11-u)/20.5,1.05,4.35,6.25)
        if u!=-7.5:
            s.win(((11,5.5),(-9.5,5.5)),(11-u)/20.5,1.1,1.25,3.65)
    for v in (-2.5,2.8):  # north/south ends, two bays deep
        s.win(((11,-5),(11,5.5)),(v+5)/10.5,1.1,1.25,3.65)
        s.win(((11,-5),(11,5.5)),(v+5)/10.5,1.05,4.35,6.25)
        s.win(((-9.5,5.5),(-9.5,-5)),(5.5-v)/10.5,1.1,1.25,3.65)
        s.win(((-9.5,5.5),(-9.5,-5)),(5.5-v)/10.5,1.05,4.35,6.25)
    for u in (3.1,6.4):  # vestibule white doors with dark outline
        s.win(((2,-7.4),(7.5,-7.4)),(u-2)/5.5,1.4,0.12,2.95,mat="accent")
        s.win(((2,-7.4),(7.5,-7.4)),(u-2)/5.5,1.2,0.2,2.85,mat="trim")
    s.win(((2,-7.4),(7.5,-7.4)),0.5,0.95,1.15,2.85)
    s.win(((11,-1.5),(13,-1.5)),0.5,0.85,1.1,2.7)
    s.win(((13,1.5),(13,-1.5)),0.5,1.05,0.2,2.7,mat="trim")  # north portico door
    s.win(((-9.5,8.4),(-9.5,5.3)),0.5,1.05,0.2,2.7,mat="trim")  # office ell south door
    s.win(((-9.5,8.4),(-5.5,8.4)),0.5,0.95,1.1,2.7)
    s.band(-9.5,11,-5,5.5,0,0.45,mat="trim",off=0.09)
    s.band(-9.5,11,-5,5.5,6.55,6.85,mat="trim",off=0.12)
    s.chimney(-8,0.25,8.4,10.6,w=1.05,mat="roof")  # brick end chimneys
    s.chimney(9.5,0.25,8.4,10.6,w=1.05,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 9.8m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
