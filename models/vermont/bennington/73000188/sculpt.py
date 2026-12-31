""" Munro-Hawkins House (73000188), Shaftsbury Center, Bennington County, VT.
2-story T-shaped frame house, main block 5 bays wide x 2 deep, clapboard, pedimented gable ends with semi-circular windows, modillioned cornices (Sec.7).
Giant fluted Ionic pilasters and centre pediment on west facade, fanlight entry with paired Ionic columns, Palladian window above; 1.5-story dormered rear ell east; two interior chimneys.
Match: matched score 52.1, 12.9m, exact name, 2 floors. Footprint problem: footprint merges main block and rear ell.
Frame u at -2.0 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='73000188'; NAME='Munro-Hawkins House'; GERS='09d0a918-b768-447f-9f29-ff65c3484116'
ANG=-2.0; EAVE=7.2; TOTAL=9.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.20837275,42.9565825)
FOOTPRINTS=[{"gersId":'09d0a918-b768-447f-9f29-ff65c3484116',"version":1,"outline":[[-73.2085374, 42.9567031], [-73.2085437, 42.95657], [-73.208338, 42.9565647], [-73.2083451, 42.9564158], [-73.2082771, 42.9564141], [-73.2082661, 42.9566462], [-73.2083385, 42.9566481], [-73.2083361, 42.956698], [-73.2085374, 42.9567031]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000090000008b3f40ad584d52c0ac3d473f757a45405cd2acc7584d52c0d82ac1e2707a4540e620e868554d52c008814bb6707a45400ab2af86554d52c058303bd56b7a45405e407969544d52c07677f8c66b7a45406417563b544d52c0dd6bf761737a4540daff006b554d52c0e9a3e771737a4540e004f060554d52c006137f14757a45408b3f40ad584d52c0ac3d473f757a4540',-73.20837275,42.9565825)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-13.2,-0.04,-16.47,10.99,0,7.2,mat='wall')
    s.roof_gable(-13.2,-0.04,-16.47,10.99,7.2,9.5,axis="v")
    s.walls(-0.04,7.77,-7.73,2.25,0,4.8,mat='trim')
    s.roof_gable(-0.04,7.77,-7.73,2.25,4.8,7.2,axis="u")
def _stage2(s):
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.1,1.05,0.6,3.6,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.3,1.05,0.6,3.6,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.7,1.05,0.6,3.6,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.9,1.05,0.6,3.6,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.1,1.05,4.4,7.0,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.3,1.05,4.4,7.0,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.5,1.05,4.4,7.0,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.7,1.05,4.4,7.0,kind='rect')
    s.win(((-13.2,-14.27),(-13.2,8.79)),0.9,1.05,4.4,7.0,kind='rect')
    s.win(((-12.15,-16.47),(-1.09,-16.47)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((-12.15,-16.47),(-1.09,-16.47)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((-12.15,-16.47),(-1.09,-16.47)),0.25,1.05,4.4,7.0,kind='rect')
    s.win(((-12.15,-16.47),(-1.09,-16.47)),0.75,1.05,4.4,7.0,kind='rect')
    s.win(((-12.15,10.99),(-1.09,10.99)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((-12.15,10.99),(-1.09,10.99)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((-12.15,10.99),(-1.09,10.99)),0.25,1.05,4.4,7.0,kind='rect')
    s.win(((-12.15,10.99),(-1.09,10.99)),0.75,1.05,4.4,7.0,kind='rect')
    s.win(((-0.04,-14.27),(-0.04,8.79)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((-0.04,-14.27),(-0.04,8.79)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((-0.04,-14.27),(-0.04,8.79)),0.25,1.05,4.4,7.0,kind='rect')
    s.win(((-0.04,-14.27),(-0.04,8.79)),0.75,1.05,4.4,7.0,kind='rect')
    s.win(((-13.2,-14.82),(-13.2,9.34)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-13.2,-0.04,-16.47,10.99,0,0.55,mat="accent",off=0.06)
    s.band(-13.2,-0.04,-16.47,10.99,6.75,7.2,mat="trim",off=0.10)
    s.walls(-15.27,-13.87,-5.86,0.38,0,7.2)
    s.roof_gable(-15.27,-13.87,-5.86,0.38,7.2,9.0,axis="u",gable="trim")
    s.dormer(-12.27,-10.54,"W",6.65,w=1.3,h=1.8)
    s.dormer(-12.27,5.06,"W",6.65,w=1.3,h=1.8)
    s.chimney(-2.71,-2.74,7.6,9.35,w=1.15)
    s.chimney(-2.71,-11.48,7.6,9.35,w=1.15)
    s.steps(((-13.2,-14.82),(-13.2,9.34)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: giant Ionic pilasters + centre pediment, fanlight entry, Palladian, shuttered 5x2 bays, pedimented gable ends, rear ell
    for v in (-15.9,-10.4,-4.9,0.6,6.1,10.4):              # giant fluted Ionic pilasters, west facade
        s.box(-13.48,-13.18,v-0.36,v+0.36,0,6.75,mat="trim")
        s.box(-13.52,-13.14,v-0.5,v+0.5,6.3,6.75,mat="trim")
        s.box(-13.5,-13.42,v-0.08,v+0.08,0,6.3,mat="accent")
    s.box(-15.45,-13.1,-6.15,0.65,6.75,7.3,mat="trim")     # centre pediment entablature
    s.roof_gable(-15.45,-13.1,-6.15,0.65,7.3,9.15,axis="u",gable="trim")
    s.win(((-15.27,-3.6),(-15.27,-1.9)),0.5,1.35,7.55,8.55,kind="disc")
    s.win(((-15.27,-3.55),(-15.27,-1.95)),0.5,1.45,0.1,3.15,kind="door")  # fanlight entry
    s.win(((-15.27,-3.45),(-15.27,-2.05)),0.5,1.3,3.3,4.15,kind="disc")
    for v in (-4.35,-1.15): s.column(-15.65,v,0,3.6,r=0.22,mat="trim")  # paired Ionic columns
    s.box(-15.85,-15.35,-4.7,-0.8,3.6,3.95,mat="trim")
    s.win(((-15.27,-3.6),(-15.27,-1.9)),0.5,1.3,4.55,6.6,kind="arch")   # Palladian above
    for v in (-4.25,-1.25): s.win(((-15.27,v-0.45),(-15.27,v+0.45)),0.5,0.75,4.55,6.0)
    for v in (-13.15,-7.65,3.35,8.25):                     # shuttered sash, west bays
        for z0,z1 in [(0.7,3.55),(4.45,6.95)]:
            s.win(((-13.2,v-0.95),(-13.2,v+0.95)),0.5,1.35,z0,z1)
            s.box(-13.32,-13.16,v-1.15,v-0.78,z0,z1,mat="accent"); s.box(-13.32,-13.16,v+0.78,v+1.15,z0,z1,mat="accent")
    for v in (-16.47,10.99):                               # pedimented gable ends
        s.box(-13.35,-0.0,v-0.18,v+0.18,6.7,7.2,mat="trim")
        s.brackets(((-12.6,v),(-0.7,v)),6.75,n=12)         # modillioned cornice
        s.win(((-8.3,v),(-4.9,v)),0.5,1.9,7.55,8.65,kind="disc")  # semi-circular gable window
        for u in (-11.0,-6.6,-2.2):
            for z0,z1 in [(0.7,3.55),(4.45,6.95)]: s.win(((u-0.95,v),(u+0.95,v)),0.5,1.35,z0,z1)
    for seg in [((0.6,-7.73),(7.1,-7.73)),((0.6,2.25),(7.1,2.25)),((7.77,-6.5),(7.77,1.0))]:  # rear ell
        for t in (0.25,0.55,0.85):
            for z0,z1 in [(0.7,3.1),(3.7,4.6)]: s.win(seg,t,1.25,z0,z1)
    s.dormer(3.9,-6.9,"S",4.35,w=1.25,h=1.7); s.dormer(3.9,1.45,"N",4.35,w=1.25,h=1.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 9.5m; Overture height 9.5; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
