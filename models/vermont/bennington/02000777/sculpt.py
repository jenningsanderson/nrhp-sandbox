""" Pratt--McDaniels--LaFlamme HOuse (02000777), Bennington, Bennington County, VT.
c.1800 2-story gable-front Federal main block (505 South St), 3-bay east facade, reeded pilasters, full pediment, half-elliptical gable window, slate roof, central chimney (Sec.7).
1.5-story Greek Revival north wing (501-503) with deep entablature/frieze windows and c.1920 shed porches; detached 1.5-story rear dwelling 507.
Match: matched score 36.9, nearest 3.1m on South St. Footprint problem: merged footprint includes main block, north wing and detached rear dwelling; modelled as separate masses.
Frame u at 12.3 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='02000777'; NAME='Pratt--McDaniels--LaFlamme HOuse'; GERS='e93e2447-7898-4bce-9dc0-4069ee61bc6d'
ANG=12.3; EAVE=6.8; TOTAL=9.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.196800475,42.872345450000005)
FOOTPRINTS=[{"gersId":'e93e2447-7898-4bce-9dc0-4069ee61bc6d',"version":1,"outline":[[-73.1969343, 42.8723067], [-73.1968963, 42.8721767], [-73.1968143, 42.8721897], [-73.1968363, 42.8722657], [-73.1966103, 42.8723007], [-73.1966333, 42.8723777], [-73.1966773, 42.8723707], [-73.1967153, 42.8725027], [-73.1968644, 42.8724787], [-73.1968513, 42.8724337], [-73.1969023, 42.8724257], [-73.1968703, 42.8723167], [-73.1969343, 42.8723067]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000d0000007b7d52929a4c52c0754af6bea76f4540054df0f2994c52c0a66a717ca36f4540a678019b984c52c03bb47ee9a36f45409aca47f7984c52c016760767a66f4540a2235e43954c52c09263a18ca76f45407e33d6a3954c52c03ea18d12aa6f454066d7625c964c52c08b3ed5d7a96f4540dc07c5fb964c52c0fa15212bae6f4540c9ef236d994c52c0727acd61ad6f454035eb3136994c52c0d2b650e8ab6f454076c01a0c9a4c52c04fd834a5ab6f45407003e385994c52c09820d912a86f45407b7d52929a4c52c0754af6bea76f4540',-73.196800475,42.872345450000005)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-3.9,12.04,-15.94,-4.39,0,6.8,mat='wall')
    s.roof_gable(-3.9,12.04,-15.94,-4.39,6.8,9.2,axis="u")
    s.walls(-2.87,11.53,-4.39,9.73,0,5.6,mat='wall')
    s.roof_gable(-2.87,11.53,-4.39,9.73,5.6,7.8,axis="v")
    s.walls(-11.1,-2.87,1.06,14.86,0,4.8,mat='trim')
    s.roof_gable(-11.1,-2.87,1.06,14.86,4.8,6.8,axis="v")
def _stage2(s):
    s.win(((12.04,-15.02),(12.04,-5.31)),0.083,1.05,0.5,2.9,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.25,1.05,0.5,2.9,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.75,1.05,0.5,2.9,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.917,1.05,0.5,2.9,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.083,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.25,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.417,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.583,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.75,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.02),(12.04,-5.31)),0.917,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.167,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.5,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.833,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.167,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.5,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-15.94),(10.76,-15.94)),0.833,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.167,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.5,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.833,1.05,0.5,2.9,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.167,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.5,1.05,3.6,6.2,kind='rect')
    s.win(((-2.62,-4.39),(10.76,-4.39)),0.833,1.05,3.6,6.2,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.167,1.05,0.5,2.9,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.5,1.05,0.5,2.9,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.833,1.05,0.5,2.9,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.167,1.05,3.6,6.2,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.5,1.05,3.6,6.2,kind='rect')
    s.win(((-3.9,-15.02),(-3.9,-5.31)),0.833,1.05,3.6,6.2,kind='rect')
    s.win(((12.04,-15.25),(12.04,-5.08)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-3.9,12.04,-15.94,-4.39,0,0.55,mat="accent",off=0.06)
    s.band(-3.9,12.04,-15.94,-4.39,6.35,6.8,mat="trim",off=0.10)
    s.box(12.04,14.24,-14.79,-5.54,3.35,3.6,mat="trim")
    s.column(13.99,-14.55,0.0,3.35,r=0.16,mat="trim")
    s.column(13.99,-12.36,0.0,3.35,r=0.16,mat="trim")
    s.column(13.99,-10.16,0.0,3.35,r=0.16,mat="trim")
    s.column(13.99,-7.97,0.0,3.35,r=0.16,mat="trim")
    s.column(13.99,-5.78,0.0,3.35,r=0.16,mat="trim")
    s.chimney(1.25,-0.54,7.4,8.8,w=0.85)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: full pediment + reeded pilasters + half-elliptical gable window, Greek Revival entablature/frieze, shed porches, rear dwelling
    for v in (-15.55,-11.9,-8.25,-4.75):   # reeded pilasters, 3-bay east facade
        s.box(12.02,12.26,v-0.34,v+0.34,0,6.35,mat="trim"); s.box(12.24,12.30,v-0.09,v+0.09,0,6.35,mat="accent")
    s.box(11.95,12.34,-15.94,-4.39,6.35,6.85,mat="trim")  # pediment entablature
    s.win(((12.04,-13.0),(12.04,-8.0)),0.5,2.3,7.05,8.25,kind="disc")  # half-elliptical gable window
    s.band(-2.87,11.53,-4.39,9.73,4.75,5.6,mat="trim",off=0.13)  # north-wing deep entablature/frieze
    for v in (-2.5,1.5,5.5): s.win(((11.68,v-1.2),(11.68,v+1.2)),0.5,1.1,4.9,5.45)  # frieze windows
    for v in (-4.1,9.45): s.box(11.45,11.72,v-0.35,v+0.35,0,5.6,mat="trim")  # wing corner pilasters
    s.box(-2.95,11.6,9.6,9.86,5.0,5.6,mat="trim"); s.win(((2.0,9.73),(6.6,9.73)),0.5,2.0,6.0,7.1,kind="disc")  # partial pediment
    s.roof_shed_u(12.04,14.35,-14.9,-5.4,4.05,3.45)  # shed porch roof, main block
    for v in (-14.55,-12.36,-10.16,-7.97,-5.78): s.box(13.82,14.16,v-0.17,v+0.17,0,3.45,mat="trim")
    s.rail(((14.24,-14.79),(14.24,-5.54)),0.15,0.95,n=12)
    s.box(11.53,13.55,-3.6,8.6,3.25,3.5,mat="trim"); s.roof_shed_u(11.53,13.65,-3.7,8.7,3.95,3.4)  # enclosed wing porch
    for v in (-3.2,0.4,4.0,7.6): s.box(13.3,13.62,v-0.17,v+0.17,0,3.4,mat="trim")
    for v in (-1.6,2.2,6.0): s.win(((13.55,v-1.5),(13.55,v+1.5)),0.5,1.7,0.7,2.9)
    s.rail(((13.55,-3.6),(13.55,8.6)),0.15,0.95,n=14)
    for seg in [((-2.87,2.0),(-2.87,13.5)),((-11.1,2.0),(-11.1,13.5))]:  # rear dwelling 507 fenestration
        for t in (0.2,0.5,0.8):
            for z0,z1 in [(0.6,2.7),(3.3,4.5)]: s.win(seg,t,1.15,z0,z1)
    s.win(((-8.5,14.86),(-5.5,14.86)),0.5,1.4,0.1,2.7,kind="door"); s.chimney(-7.0,7.9,5.6,7.3,w=0.95)
    s.box(-2.87,-0.9,3.0,12.8,2.85,3.1,mat="trim")  # 507 shed porch
    for v in (3.6,7.9,12.2): s.box(-1.25,-0.95,v-0.16,v+0.16,0,2.85,mat="trim")
    for t in (0.167,0.5,0.833):  # widen east sash, both blocks
        s.win(((12.04,-15.02),(12.04,-5.31)),t,1.35,3.6,6.2); s.win(((11.53,-3.5),(11.53,8.8)),t,1.3,0.6,3.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, total 9.2m; Overture height 8.9; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
