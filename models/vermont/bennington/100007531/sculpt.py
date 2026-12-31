""" Bull, William C., House (100007531), Bennington, Bennington County, VT.
c.1901 symmetrical 2-story 3x2-bay Colonial Revival main block, hip roof with deck, central pedimented pavilion, Ionic pilasters, denticulated modillion cornice, swag friezes (VT nomination Sec.7; NPS pdfhost not digitized).
Full-width hip-roof front porch with triplet columns; east 2-story 3-sided bay; 1-story ell to c.1874 1.5-story gable-front rear block facing Valentine St.
Match: matched score 90, point-in-footprint, 219 Pleasant St. Footprint problem: footprint merges main block, ell and rear block.
Frame u at 86.6 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='100007531'; NAME='Bull, William C., House'; GERS='a48b6049-9bdc-4082-8acf-c50f2c0db9bd'
ANG=86.6; EAVE=7.4; TOTAL=10.3
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.19257440909091,42.878899700000005)
FOOTPRINTS=[{"gersId":'a48b6049-9bdc-4082-8acf-c50f2c0db9bd',"version":1,"outline":[[-73.1927143, 42.8787767], [-73.1924863, 42.8787687], [-73.1924763, 42.8789237], [-73.1924463, 42.8789227], [-73.1924403, 42.8790167], [-73.1926083, 42.8790217], [-73.1926124, 42.8789617], [-73.1926143, 42.8789287], [-73.1926013, 42.8789277], [-73.1926083, 42.8788227], [-73.1927104, 42.8788257], [-73.1927143, 42.8787767]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000c0000002efe5b6e554c52c0507e41c17b70454065db0eb2514c52c0cd9f257e7b70454053701d88514c52c0f4966192807045401e2f490a514c52c0231bfe8980704540adbb1ef1504c52c0a591859e837045400b5cc3b1534c52c0b7fc76c88370454076b3f5c2534c52c0e1f725d1817045407ccfedca534c52c0060253bc80704540b22a6794534c52c03586efb3807045400b5cc3b1534c52c0c0bd21437d7045405766005e554c52c031314c5c7d7045402efe5b6e554c52c0507e41c17b704540',-73.19257440909091,42.878899700000005)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(1.88,12.72,-9.65,9.96,0,7.4,mat='wall')
    s.roof_hip(1.88,12.72,-9.65,9.96,7.4,10.3,4.55)
    s.walls(-3.68,1.88,-4.02,4.33,0,4.2,mat='trim')
    s.roof_gable(-3.68,1.88,-4.02,4.33,4.2,6.0,axis="u")
    s.walls(-13.41,-3.68,-7.78,8.09,0,5.4,mat='wall')
    s.roof_gable(-13.41,-3.68,-7.78,8.09,5.4,8.2,axis="u")
def _stage2(s):
    s.win(((12.72,-8.08),(12.72,8.39)),0.167,1.05,0.6,3.6,kind='rect')
    s.win(((12.72,-8.08),(12.72,8.39)),0.833,1.05,0.6,3.6,kind='rect')
    s.win(((12.72,-8.08),(12.72,8.39)),0.167,1.05,4.4,7.2,kind='rect')
    s.win(((12.72,-8.08),(12.72,8.39)),0.5,1.05,4.4,7.2,kind='rect')
    s.win(((12.72,-8.08),(12.72,8.39)),0.833,1.05,4.4,7.2,kind='rect')
    s.win(((2.75,-9.65),(11.85,-9.65)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((2.75,-9.65),(11.85,-9.65)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((2.75,-9.65),(11.85,-9.65)),0.25,1.05,4.4,7.2,kind='rect')
    s.win(((2.75,-9.65),(11.85,-9.65)),0.75,1.05,4.4,7.2,kind='rect')
    s.win(((2.75,9.96),(11.85,9.96)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((2.75,9.96),(11.85,9.96)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((2.75,9.96),(11.85,9.96)),0.25,1.05,4.4,7.2,kind='rect')
    s.win(((2.75,9.96),(11.85,9.96)),0.75,1.05,4.4,7.2,kind='rect')
    s.win(((1.88,-8.08),(1.88,8.39)),0.25,1.05,0.6,3.6,kind='rect')
    s.win(((1.88,-8.08),(1.88,8.39)),0.75,1.05,0.6,3.6,kind='rect')
    s.win(((1.88,-8.08),(1.88,8.39)),0.25,1.05,4.4,7.2,kind='rect')
    s.win(((1.88,-8.08),(1.88,8.39)),0.75,1.05,4.4,7.2,kind='rect')
    s.win(((12.72,-8.47),(12.72,8.78)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(1.88,12.72,-9.65,9.96,0,0.55,mat="accent",off=0.06)
    s.band(1.88,12.72,-9.65,9.96,6.95,7.4,mat="trim",off=0.10)
    s.box(12.72,14.92,-7.69,8.0,3.35,3.6,mat="trim")
    s.column(14.67,-7.3,0.0,3.35,r=0.16,mat="trim")
    s.column(14.67,-3.57,0.0,3.35,r=0.16,mat="trim")
    s.column(14.67,0.15,0.0,3.35,r=0.16,mat="trim")
    s.column(14.67,3.88,0.0,3.35,r=0.16,mat="trim")
    s.column(14.67,7.61,0.0,3.35,r=0.16,mat="trim")
    s.walls(13.55,14.95,-1.93,2.24,0,7.4)
    s.roof_gable(13.55,14.95,-1.93,2.24,7.4,9.2,axis="u",gable="trim")
    s.walls(13.55,14.65,3.91,8.09,0,6.6,mat="trim")
    s.box(13.55,14.65,3.91,8.09,6.6,6.95,mat="roof")
    s.chimney(-0.35,0.16,8.0,9.9,w=0.85)
    s.chimney(-8.13,0.16,8.0,9.9,w=0.85)
    s.steps(((12.72,-8.47),(12.72,8.78)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: hip-roof deck, pedimented pavilion, Ionic pilasters, modillion cornice + swag frieze, triplet-column porch, 3-sided bay, ell/rear
    s.box(4.9,9.7,-3.1,3.4,9.95,10.4,mat="trim")           # roof deck
    s.rail(((4.9,-3.1),(9.7,-3.1)),10.4,11.15,n=9); s.rail(((4.9,3.4),(9.7,3.4)),10.4,11.15,n=9)
    s.box(12.6,15.1,-2.2,2.5,7.15,7.75,mat="trim")         # pavilion entablature
    s.roof_gable(12.6,15.1,-2.2,2.5,7.75,9.35,axis="u",gable="trim")  # central pediment
    s.win(((15.1,-1.2),(15.1,1.5)),0.5,1.35,7.95,8.9,kind="disc")
    for v in (-8.6,-4.3,0.15,4.6,8.9):                     # Ionic pilasters, front
        s.box(12.66,12.94,v-0.34,v+0.34,0,6.95,mat="trim"); s.box(12.62,12.98,v-0.46,v+0.46,6.55,6.95,mat="trim")
    s.band(1.88,12.72,-9.65,9.96,6.8,7.45,mat="trim",off=0.16)  # modillion cornice band
    s.brackets(((12.72,-9.2),(12.72,9.5)),6.85,n=16)
    for v in (-6.4,-2.1,2.4,6.7): s.win(((12.72,v-0.95),(12.72,v+0.95)),0.5,1.45,5.95,6.75,kind="disc")  # swag friezes
    s.roof_hip(12.6,15.05,-7.9,8.2,3.6,4.75,1.1)           # full-width hip porch roof
    for v in (-7.3,-3.57,0.15,3.88,7.61):                  # triplet columns
        for dv in (-0.42,0.42): s.column(14.67,v+dv,0,3.6,r=0.15,mat="trim")
    s.rail(((14.8,-7.3),(14.8,7.61)),0.15,0.95,n=16)
    s.prism([(13.5,3.85),(14.95,4.85),(14.95,7.15),(13.5,8.15)],0,6.6,mat="wall",cap="roof")  # east 3-sided bay
    for t in (0.25,0.5,0.75):
        for z0,z1 in [(0.7,3.4),(4.3,6.2)]: s.win(((14.95,4.85),(14.95,7.15)),t,0.95,z0,z1)
    for v in (-6.4,-2.1,2.4,6.7):
        for z0,z1 in [(0.7,3.5),(4.35,5.85)]: s.win(((12.72,v-1.0),(12.72,v+1.0)),0.5,1.5,z0,z1)
    for seg in [((2.75,-9.65),(11.85,-9.65)),((2.75,9.96),(11.85,9.96))]:
        for t in (0.18,0.5,0.82):
            for z0,z1 in [(0.7,3.5),(4.35,6.6)]: s.win(seg,t,1.4,z0,z1)
    for seg,rows in [(((-3.0,-4.02),(1.2,-4.02)),[(0.7,3.3)]),(((-12.6,-7.78),(-4.4,-7.78)),[(0.7,3.1),(3.7,5.0)]),(((-12.6,8.09),(-4.4,8.09)),[(0.7,3.1),(3.7,5.0)])]:
        for t in (0.2,0.5,0.8):
            for z0,z1 in rows: s.win(seg,t,1.3,z0,z1)       # ell + rear block fenestration
    s.box(-13.55,-13.3,-6.5,6.8,5.0,5.45,mat="trim")       # rear gable-front entablature
    for v in (-6.2,0.15,6.5): s.box(-13.58,-13.32,v-0.32,v+0.32,0,5.0,mat="trim")
    s.win(((-13.41,-1.6),(-13.41,1.9)),0.5,1.6,0.1,3.1,kind="door")
    s.win(((-13.41,-1.4),(-13.41,1.7)),0.5,1.3,5.7,7.2,kind="arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m, total 10.3m; Overture height 10.3; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
