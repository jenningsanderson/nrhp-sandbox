""" Whitney, Cora B., School (01001237), Bennington, Bennington County, VT.
2-story 5x2-bay Flemish-bond brick Colonial Revival school on raised marble basement, hipped overhanging roof, marble stringcourses (Sec.7).
Centre 1-bay entrance pavilion with hipped roof, triplet upper windows, marble name panels; paired 1/1 windows each bay.
2-story 3x1 rear wing with bow window; twin ridge chimneys with hipped metal caps; 1957 and 1999 rear additions.
Match: matched score 35.1, nearest 4.9m on Gage St. Footprint problem: merged footprint includes rear wing and 1957/1999 additions; modelled as separate masses within it.
Frame u at -2.7 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='01001237'; NAME='Whitney, Cora B., School'; GERS='32f96e09-06ce-4805-8454-173584a3640d'
ANG=-2.7; EAVE=9.2; TOTAL=13.0
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.18271608888888,42.88175292222222)
FOOTPRINTS=[{"gersId":'32f96e09-06ce-4805-8454-173584a3640d',"version":1,"outline":[[-73.1825263, 42.8818077], [-73.1825183, 42.8819397], [-73.1828303, 42.8819507], [-73.1828383, 42.8818157], [-73.1829383, 42.8818187], [-73.1829453, 42.8817057], [-73.1828573, 42.8817027], [-73.1828623, 42.8816177], [-73.1827594, 42.8816147], [-73.1827594, 42.8816067], [-73.1825653, 42.8816007], [-73.1825583, 42.8817217], [-73.1826223, 42.8817247], [-73.1826203, 42.8817617], [-73.1826873, 42.8817637], [-73.1826853, 42.8817947], [-73.1826583, 42.8817937], [-73.1826573, 42.8818117], [-73.1825263, 42.8818077]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000130000003c4aca82ae4b52c0356e2013df704540fa5a3c61ae4b52c0a3456c66e3704540f2cddb7db34b52c09797b2c2e370454033bd699fb34b52c0b74c3c56df704540e5ebd742b54b52c028c0666fdf7045403e1d3460b54b52c030197dbbdb7045406ed51aefb34b52c0bfa552a2db704540f78a1304b44b52c091894ad9d870454057827b54b24b52c0201620c0d870454057827b54b24b52c09d37047dd87045409a385e26af4b52c0bb50af4ad870454041070209af4b52c036d6b441dc7045404d817115b04b52c0a749df5adc7045407c050e0db04b52c0c42e4091dd70454040b91226b14b52c0652607a2dd704540703daf1db14b52c0a02413a6de704540f33570acb04b52c0d0a8af9dde7045400b783ea8b04b52c0765dae34df7045403c4aca82ae4b52c0356e2013df704540',-73.18271608888888,42.88175292222222)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-16.43,13.15,-15.56,-0.48,0,9.2,mat='wall')
    s.roof_hip(-16.43,13.15,-15.56,-0.48,9.2,11.4,6.33)
    s.walls(-5.67,2.39,-0.48,8.57,0,9.2,mat='wall')
    s.roof_hip(-5.67,2.39,-0.48,8.57,9.2,11.0,3.39)
    s.walls(-17.11,-2.31,8.57,20.64,0,6.4,mat='wall')
    s.roof_gable(-17.11,-2.31,8.57,20.64,6.4,8.6,axis="u")
    s.walls(-0.97,13.83,10.08,20.64,0,7.6,mat='trim')
    s.roof_hip(-0.97,13.83,10.08,20.64,7.6,9.6,4.44)
def _stage2(s):
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.1,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.3,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.7,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.9,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.1,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.3,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.5,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.7,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.9,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.1,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.3,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.5,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.7,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-15.56),(10.78,-15.56)),0.9,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.167,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.5,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.833,1.05,0.4,2.2,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.167,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.5,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.833,1.05,3.4,5.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.167,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.5,1.05,6.6,8.8,kind='rect')
    s.win(((-14.06,-0.48),(10.78,-0.48)),0.833,1.05,6.6,8.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.167,1.05,0.4,2.2,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.5,1.05,0.4,2.2,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.833,1.05,0.4,2.2,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.167,1.05,3.4,5.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.5,1.05,3.4,5.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.833,1.05,3.4,5.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.167,1.05,6.6,8.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.5,1.05,6.6,8.8,kind='rect')
    s.win(((-16.43,-14.35),(-16.43,-1.69)),0.833,1.05,6.6,8.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.167,1.05,0.4,2.2,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.5,1.05,0.4,2.2,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.833,1.05,0.4,2.2,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.167,1.05,3.4,5.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.5,1.05,3.4,5.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.833,1.05,3.4,5.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.167,1.05,6.6,8.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.5,1.05,6.6,8.8,kind='rect')
    s.win(((13.15,-14.35),(13.15,-1.69)),0.833,1.05,6.6,8.8,kind='rect')
    s.win(((-14.66,-15.56),(11.38,-15.56)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-16.43,13.15,-15.56,-0.48,0,0.55,mat="accent",off=0.06)
    s.band(-16.43,13.15,-15.56,-0.48,8.75,9.2,mat="trim",off=0.10)
    s.walls(-5.0,1.72,-17.71,-16.31,0,9.2)
    s.roof_hip(-5.0,1.72,-17.71,-16.31,9.2,10.9,1.35)  # stage-5: hipped pavilion roof, was gabled
    s.chimney(-1.64,2.54,9.8,12.7,w=1.15)
    s.chimney(-11.05,2.54,9.8,12.7,w=1.15)
    s.steps(((-14.66,-15.56),(11.38,-15.56)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: paired 1/1 windows + marble mullions/stringcourses/basement, pavilion triplet + name panels, rear banks + bow
    s.band(-16.43,13.15,-15.56,-0.48,0,2.7,mat="trim",off=0.04)   # raised marble basement
    for z in (3.15,6.35): s.band(-16.43,13.15,-15.56,-0.48,z,z+0.28,mat="trim",off=0.12)  # stringcourses
    for t in (0.1,0.3,0.7,0.9):
        for z0,z1 in [(3.4,5.8),(6.6,8.8)]: s.win(((-14.06,-15.56),(10.78,-15.56)),t,1.75,z0,z1)
    for seg in [((-16.43,-14.35),(-16.43,-1.69)),((13.15,-14.35),(13.15,-1.69))]:
        for t in (0.167,0.5,0.833):
            for z0,z1 in [(3.4,5.8),(6.6,8.8)]: s.win(seg,t,1.6,z0,z1)
    for t in (0.28,0.5,0.72): s.win(((-5.0,-17.71),(1.72,-17.71)),t,0.85,6.6,8.8)  # triplet
    for a,b in [(-4.6,-2.6),(-0.7,1.3)]: s.box(a,b,-17.85,-17.68,5.75,6.35,mat="trim")  # name panels
    s.win(((-5.0,-17.71),(1.72,-17.71)),0.5,1.7,0.15,3.1,kind="door")
    s.cyl(2.39,4.0,1.55,0,6.4,mat="wall"); s.cone(2.39,4.0,1.8,6.4,7.5,mat="roof")  # rear bow window
    for t in (0.25,0.5,0.75): s.win(((3.94,2.6),(3.94,5.4)),t,0.8,1.0,5.6)
    for seg,rows in [(((-17.11,20.64),(-2.31,20.64)),[(0.7,2.7),(3.6,5.6)]),(((-0.97,20.64),(13.83,20.64)),[(0.7,3.0),(4.0,6.8)])]:
        for t in (0.14,0.32,0.5,0.68,0.86):
            for z0,z1 in rows: s.win(seg,t,1.7,z0,z1)   # 1957/1999 rear window banks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m, total 13.0m; Overture height 13.2; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
