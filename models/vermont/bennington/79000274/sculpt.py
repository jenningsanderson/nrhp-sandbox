""" Mathews, David, House (79000274), Bennington, Bennington County, VT.
Federal brick 'State Line House', VT/NY border through building; north principal facade 5 bays, central entries both floors with semicircular fanlights, sidelights, splayed brick arches (Sec.7).
South side three stories on sloping site with exposed brick basement; patterned Flemish-bond brickwork, full Doric frieze/cornice circling roof, gable roof with two interior end chimneys west.
Match: assumptive named match: 'David Mathews House' 26.3m, score 30.8; nearer unnamed candidate rejected. Footprint problem: none; west modern addition not in footprint.
Frame u at 89.9 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='79000274'; NAME='Mathews, David, House'; GERS='81c842c3-8d3e-468a-b0bb-cbd1b9165cbc'
ANG=89.9; EAVE=8.4; TOTAL=11.4
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-73.27443654999999,42.940666475)
FOOTPRINTS=[{"gersId":'81c842c3-8d3e-468a-b0bb-cbd1b9165cbc',"version":1,"outline":[[-73.2745338, 42.9407233], [-73.2745341, 42.9406099], [-73.2743393, 42.9406097], [-73.274339, 42.940723], [-73.2745338, 42.9407233]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000005000000622937f6915152c0e80a009f69784540c14879f7915152c09c65bbe7657845407b606cc68e5152c073e60de6657845401c412ac58e5152c029cc7b9c69784540622937f6915152c0e80a009f69784540',-73.27443654999999,42.940666475)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-5.77,5.77,-7.3,7.3,0,8.4,mat='wall')
    s.roof_gable(-5.77,5.77,-7.3,7.3,8.4,11.4,axis="v")    # identity / openings
    s.win(((5.77,-6.13),(5.77,6.13)),0.1,1.05,0.4,2.6,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.3,1.05,0.4,2.6,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.7,1.05,0.4,2.6,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.9,1.05,0.4,2.6,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.1,1.05,3.4,6.0,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.3,1.05,3.4,6.0,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.5,1.05,3.4,6.0,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.7,1.05,3.4,6.0,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.9,1.05,3.4,6.0,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.1,1.05,6.6,8.2,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.3,1.05,6.6,8.2,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.5,1.05,6.6,8.2,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.7,1.05,6.6,8.2,kind='rect')
    s.win(((5.77,-6.13),(5.77,6.13)),0.9,1.05,6.6,8.2,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.25,1.05,0.4,2.6,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.75,1.05,0.4,2.6,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.25,1.05,3.4,6.0,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.75,1.05,3.4,6.0,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.25,1.05,6.6,8.2,kind='rect')
    s.win(((-4.85,-7.3),(4.85,-7.3)),0.75,1.05,6.6,8.2,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.25,1.05,0.4,2.6,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.75,1.05,0.4,2.6,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.25,1.05,3.4,6.0,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.75,1.05,3.4,6.0,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.25,1.05,6.6,8.2,kind='rect')
    s.win(((-4.85,7.3),(4.85,7.3)),0.75,1.05,6.6,8.2,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.25,1.05,0.4,2.6,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.75,1.05,0.4,2.6,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.25,1.05,3.4,6.0,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.75,1.05,3.4,6.0,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.25,1.05,6.6,8.2,kind='rect')
    s.win(((-5.77,-6.13),(-5.77,6.13)),0.75,1.05,6.6,8.2,kind='rect')
    s.win(((5.77,-6.42),(5.77,6.42)),0.5,1.5,0.1,2.9,kind="door")
    s.win(((5.77,-6.42),(5.77,6.42)),0.5,1.5,3.0,3.9,kind="arch")    # materials / refinement
    s.band(-5.77,5.77,-7.3,7.3,0,0.55,mat="accent",off=0.06)
    s.band(-5.77,5.77,-7.3,7.3,7.95,8.4,mat="trim",off=0.10)
    s.chimney(-2.6,-6.1,9.0,12.2,w=0.9)
    s.chimney(2.6,-6.1,9.0,12.2,w=0.9)
    s.steps(((5.77,-6.42),(5.77,6.42)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: west-end chimney pair (moved above), fanlights/sidelights, arches, frieze
    for u in (5.77,-5.77):
        s.win(((u,-6.42),(u,6.42)),0.5,1.5,6.3,7.2,kind="arch")  # upper fanlight, both entries
        s.win(((u,-1.15),(u,-0.55)),0.5,0.45,0.2,2.9); s.win(((u,0.55),(u,1.15)),0.5,0.45,0.2,2.9)  # sidelights
    for v in (-4.9,-2.45,2.45,4.9):  # splayed brick arches over front windows
        for z in (2.65,5.05): s.box(5.72,5.9,v-0.65,v+0.65,z,z+0.32,mat="trim")
    for v in [x*1.1-6.6 for x in range(13)]:  # Doric triglyph frieze, front + rear
        s.box(5.72,5.92,v,v+0.45,7.45,7.95,mat="trim"); s.box(-5.92,-5.72,v,v+0.45,7.45,7.95,mat="trim")
    for i,v in enumerate([x*0.85-6.8 for x in range(17)]):  # Flemish-bond header pattern, front
        for z in (1.2,3.6,6.0):
            if (i+int(z))%2==0: s.box(5.74,5.84,v,v+0.4,z,z+0.28,mat="accent")
    s.band(-5.77,5.77,-7.3,7.3,-0.01,1.1,mat="accent",off=0.08)  # exposed south basement storey band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m, total 11.4m; Overture height None; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
