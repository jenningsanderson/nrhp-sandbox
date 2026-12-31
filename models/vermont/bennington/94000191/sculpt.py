""" Jenks Tavern (94000191), Rupert, Bennington County, VT.
Early-19th-century Federal tavern, 2.5-story (39ft wide x 37ft deep, 3 stories with gable ends), blue-painted weatherboard, slate roof, upper/lower front porches (Sec.7).
First/second floors 3-bay centre-hall, third-floor ballroom; 12/12 sash; two enclosed chimneys; later barn attached NE corner (not in footprint).
Match: assumptive named match: 'Jenks Tavern' exact name 91.8m from NRHP point, score 25.0; nearer unnamed candidate rejected. Footprint problem: none; attached barn excluded.
Frame u at -81.4 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='94000191'; NAME='Jenks Tavern'; GERS='fb6ed2f3-79dd-4f41-9a1c-27b6319b77e6'
ANG=-81.4; EAVE=8.2; TOTAL=11.0
WALL=[0.35, 0.45, 0.55, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.12465995,43.272219899999996)
FOOTPRINTS=[{"gersId":'fb6ed2f3-79dd-4f41-9a1c-27b6319b77e6',"version":1,"outline":[[-73.1247481, 43.2722857], [-73.1247178, 43.2721382], [-73.1245718, 43.2721541], [-73.1246021, 43.2723016], [-73.1247481, 43.2722857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000050000003e6f74dffb4752c090550042daa24540a90e5e60fb4752c0047fae6cd5a245403fc0fffbf84752c0757c0ff2d5a24540d420167bf94752c0015361c7daa245403e6f74dffb4752c090550042daa24540',-73.12465995,43.272219899999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-5.95,5.95,-5.5,5.5,0,8.2,mat='wall')
    s.roof_gable(-5.95,5.95,-5.5,5.5,8.2,11.0,axis="u")    # identity / openings
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.167,1.05,4.6,8.0,kind='rect')
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.5,1.05,4.6,8.0,kind='rect')
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.833,1.05,4.6,8.0,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.167,1.05,4.6,8.0,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.5,1.05,4.6,8.0,kind='rect')
    s.win(((-6.38,5.5),(6.38,5.5)),0.833,1.05,4.6,8.0,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.167,1.05,4.6,8.0,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.5,1.05,4.6,8.0,kind='rect')
    s.win(((-7.6,-4.62),(-7.6,4.62)),0.833,1.05,4.6,8.0,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.167,1.05,0.6,3.8,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.5,1.05,0.6,3.8,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.833,1.05,0.6,3.8,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.167,1.05,4.6,8.0,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.5,1.05,4.6,8.0,kind='rect')
    s.win(((7.6,-4.62),(7.6,4.62)),0.833,1.05,4.6,8.0,kind='rect')
    s.win(((-5.2,-5.5),(5.2,-5.5)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-5.95,5.95,-5.5,5.5,0,0.55,mat="accent",off=0.06)
    s.band(-5.95,5.95,-5.5,5.5,7.75,8.2,mat="trim",off=0.10)
    s.box(-5.95,5.95,-7.7,-5.5,3.55,3.8,mat="trim")
    s.column(-5.78,-7.45,0.0,3.55,r=0.16,mat="trim")
    s.column(-1.93,-7.45,0.0,3.55,r=0.16,mat="trim")
    s.column(1.93,-7.45,0.0,3.55,r=0.16,mat="trim")
    s.column(5.78,-7.45,0.0,3.55,r=0.16,mat="trim")
    s.box(-5.95,5.95,-7.7,-5.5,6.95,7.2,mat="trim")
    s.column(-5.78,-7.45,3.4,6.95,r=0.16,mat="trim")
    s.column(-1.93,-7.45,3.4,6.95,r=0.16,mat="trim")
    s.column(1.93,-7.45,3.4,6.95,r=0.16,mat="trim")
    s.column(5.78,-7.45,3.4,6.95,r=0.16,mat="trim")
    s.chimney(5.15,0.0,8.2,11.2,w=0.95)
    s.chimney(-5.15,0.0,8.2,11.2,w=0.95)
    s.steps(((-5.2,-5.5),(5.2,-5.5)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: porch rails/trim at documented width; ballroom gable windows
    s.rail(((-5.78,-7.45),(5.78,-7.45)),3.8,4.7,n=15)
    for u in (-5.95,5.95): s.win(((u,-1.4),(u,1.4)),0.5,1.0,8.6,10.2,kind="arch")  # ballroom gable windows
    for u in (-3.9,0.0,3.9): s.box(u-0.7,u+0.7,-5.62,-5.44,3.85,4.1,mat="trim")  # porch-level trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m, total 11.0m; Overture height 9.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
