""" Manley--Lefevre House (89002324), Dorset, Bennington County, VT.
c.1820 Federal house of ashlar marble quarried behind site: 2-story simple box, side-gabled roof, unadorned cornice, semi-circular fanlights in gable ends, dressed marble sills/lintels/door surrounds (Sec.8; Sec.7 continuation not in PDF).
Five ranked double-hung windows front facade, sidelights at entrance, interior chimneys; extensive marble use and 20th-century additions/formal garden by Eugene Lang/Charles Downing Lay.
Match: matched by exact name + polygon-overlap 1.00, score 55.0. Footprint problem: footprint (429m2, 39.7m long) merges original house with 20th-century additions; Overture height 3.0m is bogus; NRHP point 353m from named footprint.
Frame u at -45.7 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='89002324'; NAME='Manley--Lefevre House'; GERS='4605b0a1-3227-4d57-a439-b9f2afb417fc'
ANG=-45.7; EAVE=7.2; TOTAL=10.0
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='stone'
ANCHOR=(-73.08766247333332,43.23001420666667)
FOOTPRINTS=[{"gersId":'4605b0a1-3227-4d57-a439-b9f2afb417fc',"version":2,"outline":[[-73.0874866, 43.2300563], [-73.0873941, 43.2301214], [-73.087531, 43.2302248], [-73.087657, 43.2301362], [-73.0876312, 43.2301167], [-73.0878096, 43.2299913], [-73.0877669, 43.2299591], [-73.0877643, 43.22995], [-73.0877858, 43.2299292], [-73.0877858, 43.2299021], [-73.0877617, 43.229884], [-73.0877265, 43.2298821], [-73.0876177, 43.2299586], [-73.0876769, 43.2300032], [-73.087542, 43.2300981], [-73.0874866, 43.2300563]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000010000000a6756561994552c0905e1e7c729d454041576cdd974552c00c8e379e749d4540b7989f1b9a4552c0345d9901789d4540fd101b2c9c4552c017505e1a759d4540fe86e4bf9b4552c0b961ca76749d4540971128ac9e4552c0a9eedb5a709d4540f74a0ff99d4552c074f5be4c6f9d4540689027ee9d4552c08cdb68006f9d4540680355489e4552c09e32ed516e9d4540680355489e4552c00f64986e6d9d4540d9d53fe39d4552c0d4efc2d66c9d4540861f9c4f9d4552c0c8b7d2c66c9d45403f0345879b4552c08c378d486f9d45405787927f9c4552c0d8fcaebe709d4540b1c1c2499a4552c0952fc3da739d4540a6756561994552c0905e1e7c729d4540',-73.08766247333332,43.23001420666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-7.71,5.3,-2.32,10.4,0,7.2,mat='wall')
    s.roof_gable(-7.71,5.3,-2.32,10.4,7.2,10.0,axis="v")
    s.walls(-6.2,3.8,-11.2,-2.32,0,4.6,mat='wall')
    s.roof_gable(-6.2,3.8,-11.2,-2.32,4.6,6.4,axis="v")
    s.walls(-6.2,3.8,10.4,19.2,0,4.6,mat='wall')
    s.roof_gable(-6.2,3.8,10.4,19.2,4.6,6.4,axis="v")    # identity / openings
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.1,1.05,0.6,3.8,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.3,1.05,0.6,3.8,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.7,1.05,0.6,3.8,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.9,1.05,0.6,3.8,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.1,1.05,4.6,7.0,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.3,1.05,4.6,7.0,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.5,1.05,4.6,7.0,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.7,1.05,4.6,7.0,kind='rect')
    s.win(((-7.71,-1.3),(-7.71,9.38)),0.9,1.05,4.6,7.0,kind='rect')
    s.win(((-6.67,-2.32),(4.26,-2.32)),0.25,1.05,0.6,3.8,kind='rect')
    s.win(((-6.67,-2.32),(4.26,-2.32)),0.75,1.05,0.6,3.8,kind='rect')
    s.win(((-6.67,-2.32),(4.26,-2.32)),0.25,1.05,4.6,7.0,kind='rect')
    s.win(((-6.67,-2.32),(4.26,-2.32)),0.75,1.05,4.6,7.0,kind='rect')
    s.win(((-6.67,10.4),(4.26,10.4)),0.25,1.05,0.6,3.8,kind='rect')
    s.win(((-6.67,10.4),(4.26,10.4)),0.75,1.05,0.6,3.8,kind='rect')
    s.win(((-6.67,10.4),(4.26,10.4)),0.25,1.05,4.6,7.0,kind='rect')
    s.win(((-6.67,10.4),(4.26,10.4)),0.75,1.05,4.6,7.0,kind='rect')
    s.win(((5.3,-1.3),(5.3,9.38)),0.25,1.05,0.6,3.8,kind='rect')
    s.win(((5.3,-1.3),(5.3,9.38)),0.75,1.05,0.6,3.8,kind='rect')
    s.win(((5.3,-1.3),(5.3,9.38)),0.25,1.05,4.6,7.0,kind='rect')
    s.win(((5.3,-1.3),(5.3,9.38)),0.75,1.05,4.6,7.0,kind='rect')
    s.win(((-7.71,-1.56),(-7.71,9.64)),0.5,1.5,0.1,2.9,kind="door")
    s.win(((-7.71,-1.56),(-7.71,9.64)),0.5,1.5,3.0,3.9,kind="arch")    # materials / refinement
    s.band(-7.71,5.3,-2.32,10.4,0,0.55,mat="accent",off=0.06)
    s.band(-7.71,5.3,-2.32,10.4,6.75,7.2,mat="trim",off=0.10)
    s.chimney(-1.21,4.04,7.8,9.6,w=0.85)
    s.chimney(-1.21,-7.08,7.8,9.6,w=0.85)
    s.steps(((-7.71,-1.56),(-7.71,9.64)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: fanlights both gables, dressed marble trim, sidelights
    for v in (-2.32,10.4): s.win(((-3.2,v),(0.8,v)),0.5,1.6,7.5,8.7,kind="arch")  # gable fanlights
    for v in (-0.2,2.0,6.1,8.3):
        for z0,z1 in [(0.7,3.6),(4.3,6.9)]:
            s.box(-7.8,-7.62,v-0.68,v+0.68,z1,z1+0.3,mat="trim")  # dressed lintels
            s.box(-7.8,-7.62,v-0.68,v+0.68,z0-0.28,z0,mat="trim")  # dressed sills
    for v in (3.0,5.1): s.box(-7.82,-7.6,v-0.2,v+0.2,0,3.5,mat="trim")  # door surround
    s.box(-7.82,-7.6,2.9,5.2,3.5,3.85,mat="trim")
    s.win(((-7.71,3.05),(-7.71,3.55)),0.5,0.42,0.2,3.2); s.win(((-7.71,4.55),(-7.71,5.05)),0.5,0.42,0.2,3.2)  # sidelights
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 10.0m; Overture height 2.958660364151001; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
