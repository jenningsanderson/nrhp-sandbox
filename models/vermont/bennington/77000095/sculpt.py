""" Hildene (77000095), Manchester, Bennington County, VT.
1904 Georgian Revival mansion, 14 bays x 2, 2.5-story hipped centre section flanked by 2-story hipped wings, light yellow-brown stucco over marble-faced foundation, wood quoins (Sec.7).
Projecting central gable-front entrance with colossal pilasters and 1-story flat-roof porte-cochere; 12/12 first-story and 8/8 second-story sash with black shutters; five chimneys; modillion cornice; south dormers.
Match: matched score 44.0, polygon-overlap 1.00, name 'Hildene Main House' (438m from polygon centroid point). Footprint problem: estate complex; main house only modelled, other 21 structures excluded.
Frame u at 59.7 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='77000095'; NAME='Hildene'; GERS='44b6de93-3116-4f98-98c2-4cbe1fd2946e'
ANG=59.7; EAVE=8.8; TOTAL=12.4
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='ashlar'
ANCHOR=(-73.07930721111111,43.14035385555556)
FOOTPRINTS=[{"gersId":'44b6de93-3116-4f98-98c2-4cbe1fd2946e',"version":1,"outline":[[-73.0793717, 43.1404321], [-73.0795862, 43.140524], [-73.0796554, 43.1404381], [-73.0795473, 43.1403918], [-73.0795631, 43.1403722], [-73.0793074, 43.1402626], [-73.0792942, 43.1402789], [-73.079176, 43.1402283], [-73.0791594, 43.1402489], [-73.0791307, 43.1402365], [-73.0790998, 43.1402749], [-73.0791288, 43.1402874], [-73.0791148, 43.1403048], [-73.0792336, 43.1403557], [-73.0792258, 43.1403654], [-73.0793288, 43.1404096], [-73.0792807, 43.1404694], [-73.0793261, 43.1404888], [-73.0793717, 43.1404321]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000001300000096ee096d144552c08067d6adf9914540a08db7f0174552c0cc26c0b0fc914540c97cf612194552c0624e2be0f99145400cff8e4d174552c034d0c65bf8914540fa1dd48f174552c040225cb7f79145402c55585f134552c00cedf71ff4914540cdf0fa27134552c0d0e8b3a8f491454033a83638114552c0a13c3d00f3914540f18a96f2104552c066660badf39145400327367a104552c04e9a0645f3914540b0879bf80f4552c08ff92587f4914540fe0a3e72104552c03b8501f0f49145404ba88537104552c065bcf781f5914540a32fce29124552c052a7f22cf7914540f7ff1609124552c0b73e517ef791454061681ab9134552c0b00518f1f89145400e6d5bef124552c05c8bbbe6fa914540084ec7ad134552c026ba7889fb91454096ee096d144552c08067d6adf9914540',-73.07930721111111,43.14035385555556)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-6.64,10.87,-2.61,12.78,0,9.6,mat='wall')
    s.roof_hip(-6.64,10.87,-2.61,12.78,9.6,12.4,6.46)
    s.walls(-5.39,9.62,-17.03,-2.61,0,8.0,mat='wall')
    s.roof_hip(-5.39,9.62,-17.03,-2.61,8.0,10.6,6.06)
    s.walls(-5.39,9.62,12.78,27.2,0,8.0,mat='wall')
    s.roof_hip(-5.39,9.62,12.78,27.2,8.0,10.6,6.06)    # identity / openings
    s.win(((10.87,-1.38),(10.87,11.55)),0.036,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.107,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.179,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.25,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.321,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.393,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.607,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.679,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.75,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.821,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.893,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.964,1.1,0.9,3.7,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.036,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.107,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.179,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.25,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.321,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.393,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.464,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.536,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.607,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.679,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.75,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.821,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.893,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.38),(10.87,11.55)),0.964,1.1,5.0,7.9,kind='rect')
    s.win(((-5.24,-2.61),(9.47,-2.61)),0.25,1.1,0.9,3.7,kind='rect')
    s.win(((-5.24,-2.61),(9.47,-2.61)),0.75,1.1,0.9,3.7,kind='rect')
    s.win(((-5.24,-2.61),(9.47,-2.61)),0.25,1.1,5.0,7.9,kind='rect')
    s.win(((-5.24,-2.61),(9.47,-2.61)),0.75,1.1,5.0,7.9,kind='rect')
    s.win(((-5.24,12.78),(9.47,12.78)),0.25,1.1,0.9,3.7,kind='rect')
    s.win(((-5.24,12.78),(9.47,12.78)),0.75,1.1,0.9,3.7,kind='rect')
    s.win(((-5.24,12.78),(9.47,12.78)),0.25,1.1,5.0,7.9,kind='rect')
    s.win(((-5.24,12.78),(9.47,12.78)),0.75,1.1,5.0,7.9,kind='rect')
    s.win(((-6.64,-1.38),(-6.64,11.55)),0.25,1.1,0.9,3.7,kind='rect')
    s.win(((-6.64,-1.38),(-6.64,11.55)),0.75,1.1,0.9,3.7,kind='rect')
    s.win(((-6.64,-1.38),(-6.64,11.55)),0.25,1.1,5.0,7.9,kind='rect')
    s.win(((-6.64,-1.38),(-6.64,11.55)),0.75,1.1,5.0,7.9,kind='rect')
    s.win(((10.87,-1.69),(10.87,11.86)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-6.64,10.87,-2.61,12.78,0,0.55,mat="accent",off=0.06)
    s.band(-6.64,10.87,-2.61,12.78,9.15,9.6,mat="trim",off=0.10)
    s.walls(12.12,13.52,0.28,9.89,0,8.8)
    s.roof_gable(12.12,13.52,0.28,9.89,8.8,10.6,axis="u",gable="trim")
    s.dormer(10.52,-6.93,"E",8.4)
    s.dormer(10.52,5.09,"E",8.4)
    s.dormer(10.52,17.1,"E",8.4)
    s.chimney(1.7,5.09,9.4,12.0,w=0.85)
    s.chimney(-4.14,5.09,9.4,12.0,w=0.85)
    s.chimney(7.54,5.09,9.4,12.0,w=0.85)
    s.chimney(-0.8,5.09,9.4,12.0,w=0.85)
    s.steps(((10.87,-1.69),(10.87,11.86)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: porte-cochere + colossal pilasters, 5th chimney, shutters/quoins/modillions
    s.box(13.52,17.6,1.6,8.6,3.55,3.85,mat="roof")  # 1-story flat-roof porte-cochere
    s.box(13.52,17.6,1.6,8.6,3.25,3.55,mat="trim")
    for v in (2.0,5.09,8.2): s.column(17.25,v,0,3.25,r=0.22,mat="trim")
    for v in (0.55,2.2,7.98,9.62): s.box(13.45,13.78,v-0.28,v+0.28,0,8.8,mat="trim")  # colossal pilasters
    s.box(13.45,13.8,0.28,9.89,8.35,8.8,mat="trim")  # entrance entablature
    s.chimney(4.0,-9.0,8.2,11.0,w=0.85)  # fifth chimney on wing
    for i in range(12):  # black shutters flanking front sash, both floors
        v=-1.38+(0.036+i*0.071)*12.93
        if abs(v-5.09)<1.0: continue
        for z0,z1 in [(0.9,3.7),(5.0,7.9)]:
            s.box(10.82,10.95,v-0.95,v-0.62,z0,z1,mat="accent"); s.box(10.82,10.95,v+0.62,v+0.95,z0,z1,mat="accent")
    for u,v in [(10.87,-2.61),(10.87,12.78),(-6.64,-2.61),(-6.64,12.78)]:  # wood quoins
        for z in [0.8,2.0,3.2,4.4,5.6,6.8,8.0]: s.box(u-0.32,u+0.32,v-0.32,v+0.32,z,z+0.55,mat="trim")
    for v in [x*0.9-2.2 for x in range(18)]: s.box(10.8,11.05,v,v+0.35,8.95,9.25,mat="trim")  # modillions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m, total 12.4m; Overture height 10.4; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
