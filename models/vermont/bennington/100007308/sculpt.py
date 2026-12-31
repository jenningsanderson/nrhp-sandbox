""" Sheldon Store (100007308), Rupert, Bennington County, VT.
c.1890 farmers' exchange/Grange hall, later Sheldon General Store: 2-story frame store with front porch, store below and hall above (substitute: Rupert Village Trust/Preservation Trust; NPS pdfhost not digitized).
Original characteristics/fixtures largely intact; porch and roof repairs documented in Bruhn grant.
Match: matched score 90, point-in-footprint at VT 153/Rupert Mountain Rd junction. Footprint problem: none.
Frame u at -44.8 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='100007308'; NAME='Sheldon Store'; GERS='06c46e51-507a-4184-8b7d-4fc6d860ba6a'
ANG=-44.8; EAVE=6.6; TOTAL=8.9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.2243355,43.258480000000006)
FOOTPRINTS=[{"gersId":'06c46e51-507a-4184-8b7d-4fc6d860ba6a',"version":2,"outline":[[-73.224392, 43.258571], [-73.22446, 43.258521], [-73.224279, 43.258389], [-73.224211, 43.258439], [-73.224392, 43.258571]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000005000000fa5e43705c4e52c0d658c2da18a14540a6d0798d5d4e52c0242a543717a145407e8b4e965a4e52c0b55208e412a14540d2191879594e52c06781768714a14540fa5e43705c4e52c0d658c2da18a14540',-73.2243355,43.258480000000006)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-9.73,9.73,-3.43,3.43,0,6.6,mat='wall')
    s.roof_gable(-9.73,9.73,-3.43,3.43,6.6,8.9,axis="u")
def _stage2(s):
    s.win(((-8.17,3.43),(8.17,3.43)),0.1,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.3,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.5,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.7,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.9,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.1,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.3,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.5,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.7,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,3.43),(8.17,3.43)),0.9,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.167,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.5,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.833,1.05,0.5,3.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.167,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.5,1.05,4.2,6.4,kind='rect')
    s.win(((-8.17,-3.43),(8.17,-3.43)),0.833,1.05,4.2,6.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.167,1.05,0.5,3.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.5,1.05,0.5,3.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.833,1.05,0.5,3.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.167,1.05,4.2,6.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.5,1.05,4.2,6.4,kind='rect')
    s.win(((-9.73,-2.88),(-9.73,2.88)),0.833,1.05,4.2,6.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.167,1.05,0.5,3.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.5,1.05,0.5,3.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.833,1.05,0.5,3.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.167,1.05,4.2,6.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.5,1.05,4.2,6.4,kind='rect')
    s.win(((9.73,-2.88),(9.73,2.88)),0.833,1.05,4.2,6.4,kind='rect')
    s.win(((-8.56,3.43),(8.56,3.43)),0.18,2.4,0.5,3.6)
    s.win(((-8.56,3.43),(8.56,3.43)),0.38,2.4,0.5,3.6)
    s.win(((-8.56,3.43),(8.56,3.43)),0.62,2.4,0.5,3.6)
    s.win(((-8.56,3.43),(8.56,3.43)),0.82,2.4,0.5,3.6)
    s.win(((-8.56,3.43),(8.56,3.43)),0.5,1.6,0.1,3.4,kind="door")
def _stage3(s):
    s.band(-9.73,9.73,-3.43,3.43,0,0.55,mat="accent",off=0.06)
    s.band(-9.73,9.73,-3.43,3.43,6.15,6.6,mat="trim",off=0.10)
    s.box(-7.78,7.78,3.43,5.63,3.35,3.6,mat="trim")
    s.column(-7.39,5.38,0.0,3.35,r=0.16,mat="trim")
    s.column(-3.7,5.38,0.0,3.35,r=0.16,mat="trim")
    s.column(0.0,5.38,0.0,3.35,r=0.16,mat="trim")
    s.column(3.7,5.38,0.0,3.35,r=0.16,mat="trim")
    s.column(7.39,5.38,0.0,3.35,r=0.16,mat="trim")
    s.steps(((-8.56,3.43),(8.56,3.43)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: substantial front porch (shed roof, fascia, square posts, rails), sign band, storefront + hall fenestration
    s.roof_shed_v(-7.95,7.95,3.35,5.8,4.45,3.7)
    s.box(-7.95,7.95,5.45,5.82,3.35,3.85,mat="trim")       # porch fascia/entablature
    for u in (-7.39,-3.7,0.0,3.7,7.39): s.box(u-0.19,u+0.19,5.19,5.57,0,3.5,mat="trim")
    s.rail(((-7.39,5.55),(7.39,5.55)),0.15,0.95,n=16)
    s.rail(((-7.7,3.6),(-7.7,5.55)),0.15,0.95,n=4); s.rail(((7.7,3.6),(7.7,5.55)),0.15,0.95,n=4)
    s.box(-8.6,8.6,3.38,3.62,3.7,4.25,mat="accent")        # sign band
    for u in (-6.2,-2.6,2.6,6.2): s.win(((u-1.5,3.43),(u+1.5,3.43)),0.5,2.65,0.45,3.45)  # storefront
    s.win(((-1.0,3.43),(1.0,3.43)),0.5,1.7,0.1,3.35,kind="door")
    for u in (-7.2,-3.6,0.0,3.6,7.2): s.win(((u-0.95,3.43),(u+0.95,3.43)),0.5,1.45,4.35,6.35)  # hall above
    for u in (-9.45,9.45): s.box(u-0.28,u+0.28,3.2,3.68,0,6.6,mat="trim")  # corner pilasters
    s.band(-9.73,9.73,-3.43,3.43,6.15,6.65,mat="trim",off=0.14)
    for seg in [((-8.17,-3.43),(8.17,-3.43)),((-9.73,-2.88),(-9.73,2.88)),((9.73,-2.88),(9.73,2.88))]:
        for t in (0.18,0.5,0.82):
            for z0,z1 in [(0.6,3.2),(4.35,6.35)]: s.win(seg,t,1.35,z0,z1)  # side/rear rhythm
    s.win(((-1.6,3.43),(1.6,3.43)),0.5,1.5,6.75,8.15,kind="arch")  # gable hall window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, total 8.9m; Overture height 8.9; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
