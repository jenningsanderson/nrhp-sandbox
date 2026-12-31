""" Bennington Railroad Station (88001301), Bennington, Bennington County, VT.
1897-98 Richardsonian Romanesque station, 1 story + attic, apsidal plan with semicircular south elevation/semiconical roof, rock-faced blue marble ashlar, 112.5ft long (Sec.7).
Eaves 13.5ft with 6ft overhang, ridge ~15ft above eaves, gray slate hip roof, marble gabled dormers each slope, enclosed porte-cochere east, single-light windows with diamond-paned transoms, platform canopy west.
Match: matched score 63.8, 1.2m, exact name. Footprint problem: footprint merges porte-cochere/platform canopy and squares the semicircular apse.
Frame u at -74.0 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='88001301'; NAME='Bennington Railroad Station'; GERS='2ff9aa70-3da5-4687-a6ef-471617a0b4ed'
ANG=-74.0; EAVE=4.4; TOTAL=9.6
WALL=[0.55, 0.58, 0.62, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='ashlar'
ANCHOR=(-73.1989923,42.881645873684214)
FOOTPRINTS=[{"gersId":'2ff9aa70-3da5-4687-a6ef-471617a0b4ed',"version":1,"outline":[[-73.1990428, 42.8819722], [-73.1992444, 42.88193], [-73.1990207, 42.8813555], [-73.1989548, 42.8813693], [-73.1989846, 42.881446], [-73.198912, 42.8814612], [-73.1989613, 42.8815879], [-73.1990422, 42.881571], [-73.1990658, 42.8816318], [-73.1990526, 42.8816232], [-73.1990279, 42.8816202], [-73.1989996, 42.8816222], [-73.1989544, 42.8816423], [-73.1989395, 42.8816591], [-73.1989336, 42.881686], [-73.1989503, 42.8817291], [-73.1988807, 42.8817437], [-73.1989094, 42.8818175], [-73.1989771, 42.8818034], [-73.1990428, 42.8819722]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000140000004620031ebd4c52c0977d0d77e4704540507a956bc04c52c03eae0d15e3704540886e51c1bc4c52c02a53cc41d070454076d8e9acbb4c52c066998fb5d0704540175ae729bc4c52c05298f738d37045400cb265f9ba4c52c0b15879b8d3704540db2a2dc8bb4c52c050864fdfd770454087e17e1bbd4c52c00f0d8b51d770454022307b7ebd4c52c08b0e924fd9704540c3cb1d47bd4c52c08bb26d07d9704540765f84dfbc4c52c01a3f43eed8704540b17ad168bc4c52c0bb360affd87045404d593cabbb4c52c097a2a6a7d97045407c98bd6cbb4c52c0435c9434da704540d684fe53bb4c52c0a8ab3b16db704540e2010a9abb4c52c03c37c87fdc7045408f931d76ba4c52c01e7a41fadc7045407df77deeba4c52c02ec55565df704540c949720abc4c52c035400eefde7045404620031ebd4c52c0977d0d77e4704540',-73.1989923,42.881645873684214)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: documented 112.5ft (34.3m) length, semicircular apse + semiconical roof
    s.walls(-14.0,17.3,-6.0,6.0,0,4.4,mat='wall')
    s.roof_hip(-14.0,17.3,-6.0,6.0,4.4,8.9,4.6)
    s.cyl(-14.0,0.0,6.0,0,4.4,mat="wall",seg=16)  # semicircular south apse
    s.cone(-14.0,0.0,6.5,4.4,8.9,mat="roof",seg=16)  # semiconical apse roof
    s.band(-14.0,17.3,-6.0,6.0,0,0.55,mat="accent",off=0.06)
    s.band(-14.0,17.3,-6.0,6.0,3.95,4.4,mat="trim",off=0.14)  # wide eaves band
    s.box(-16.5,18.5,-7.6,7.6,4.35,4.55,mat="roof")  # 6ft eaves overhang slab (thin, at eave line)
    # enclosed porte-cochere, east end
    s.walls(17.3,21.3,-3.4,3.4,0,3.9,mat="wall"); s.roof_hip(17.3,21.3,-3.4,3.4,3.9,5.6,1.6)
    s.win(((21.3,-2.6),(21.3,2.6)),0.5,2.6,0.2,3.3,kind="arch")
    # platform canopy, west/long side
    s.box(-13.0,16.0,6.0,9.2,3.5,3.75,mat="trim")
    for u in range(-12,17,4): s.column(u,8.9,0,3.5,r=0.17,mat="trim")
    s.rail(((-13.0,9.05),(16.0,9.05)),3.75,4.25,n=21)
    # windows with diamond-paned transoms, both long faces + apse
    for u in range(-11,16,3):
        for v in (-6.0,6.0):
            s.win(((u-1.1,v),(u+1.1,v)),0.5,1.05,0.8,3.5,kind="arch")
            s.win(((u-0.7,v),(u+0.7,v)),0.5,0.8,3.55,4.15,kind="arch")  # diamond transom
            s.box(u-0.06,u+0.06,v-0.08,v+0.08,3.55,4.15,mat="trim")
    for v in (-3.6,0.0,3.6): s.win(((-19.6,v-1.0),(-19.6,v+1.0)),0.5,1.0,0.8,3.5,kind="arch")
    s.win(((-2.0,6.0),(2.0,6.0)),0.5,1.6,0.1,3.4,kind="door")
    s.dormer(-7.0,5.2,"N",4.2); s.dormer(8.0,5.2,"N",4.2); s.dormer(-7.0,-5.2,"S",4.2); s.dormer(8.0,-5.2,"S",4.2)
    s.chimney(0.0,0.0,5.2,9.6,w=0.9); s.chimney(-10.0,0.0,5.2,9.2,w=0.9)
    s.steps(((-2.0,6.0),(2.0,6.0)),0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m, total 9.6m; Overture height 8.1; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
