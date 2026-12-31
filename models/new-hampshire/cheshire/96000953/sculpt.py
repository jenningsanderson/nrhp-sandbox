#!/usr/bin/env python3
"""Drewsville Mansion (96000953), Old Cheshire Turnpike, S end of Drewsville
Village common, Walpole. Evidence read/viewed: NPS nomination Section 7 +
Photos PDF (photos 1,3,5,7 viewed: north facade, west bays/south rear, south
wing porch, east ell from NE). 1880 Stick/Eastlake: main block 2 stories,
4x3 bays, end to turnpike, facade (north) to common, granite foundation,
clapboards, slate hip roof, iron cresting, brick corbel-cap chimney on west
slope, paired-bracket cornice. Facade: double-doored central entry + window
west under 1-story porch (chamfered posts, jigsawn frieze), 1-story 3-sided
bay east of entry, two-part window above it, projecting 3-sided second bay on
porch roof, gabled roof projection above with 3-part window and cutout gable.
West end: two 2-story 3-sided bays flanking blind openings. South rear main:
5 bays first floor, 4 above, central 1-bay porch. Two-story hip wing east of
main (irregular north fenestration, gable wall dormer with truss), two-story
gable ell of lesser height at east end (decorative trusses, north truss porch;
south wing porch on plain posts). Horse barn SE is second contributing
building, not in matched footprint, not modelled.
MATCH: candidate 7020b23e score 90.0, point-in-footprint, dist 0, area
387.1 m2, footprint plan = main+recessed wing+north-projecting ell as
described/photographed: confident. Next candidate 25.4 m S is plausibly the
barn, rejected for the mansion. Anchor = footprint ring vertex-mean.
Frame: u east at -4 deg (main -16.4..-0.1, wing -0.1..4.0, ell 4.0..12.6),
v north (main facade v=3.2, south rear v=-9.8, ell north gable v=6.17).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000953"; NAME="Drewsville Mansion"; GERS="7020b23e-121d-4683-9e88-76378bab8457"
ANG=-4.0; EAVE=7.6; TOTAL=11.6
WALL=[0.88,0.87,0.82,1]; ROOF=[0.38,0.42,0.46,1]; ACCENT=[0.30,0.32,0.34,1]; TEXTURE="clapboard"
ANCHOR=(-72.39224235,43.1269527375)
FOOTPRINTS=[
 {'gersId':'7020b23e-121d-4683-9e88-76378bab8457','version':4,'outline':[[-72.392453,43.1268751],[-72.3920966,43.1268562],[-72.3920822,43.1270003],[-72.3921878,43.1270059],[-72.392193,43.1269542],[-72.3922437,43.1269569],[-72.3922412,43.1269813],[-72.3924413,43.126992],[-72.392453,43.1268751]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e50d30f31d1952c09f967a713d904540dc77561c181952c0bd25efd23c9045400096f0df171952c0858abb8b41904540f9b8db9a191952c01473b5ba41904540172eabb0191952c0808b040940904540f8e351851a1952c033c0aa1f409045403489d57a1a1952c00e5a59ec4090454062461dc21d1952c0446d1b4641904540e50d30f31d1952c09f967a713d904540",-72.39224235,43.1269527375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.4,-0.1,-9.75,3.2,0,EAVE)          # main block 16.3x13.0
    s.roof_hip(-16.4,-0.1,-9.75,3.2,EAVE,10.2,5.0,over=0.4)
    s.walls(-0.1,4.0,-9.8,0.45,0,6.4)             # hip wing, recessed north
    s.roof_hip(-0.1,4.0,-9.8,0.45,6.4,8.4,3.2,over=0.3)
    s.walls(4.0,12.6,-9.8,6.17,0,5.4)             # gable ell, lesser height
    s.roof_gable(4.0,12.6,-9.8,6.17,5.4,8.0,axis="v",over=0.35)
    NF=((-16.4,3.2),(-0.1,3.2)); SF=((-0.1,-9.75),(-16.4,-9.75)); WF=((-16.4,-9.75),(-16.4,3.2))
    def nt(u): return (u+16.4)/16.3
    # North facade main: entry bay u=-7, window west, bay east, windows above
    s.win(NF,nt(-7),1.8,0.7,3.3,'door'); s.win(NF,nt(-10.5),0.95,1.2,3.3)
    s.win(NF,nt(-14),0.95,1.2,3.3); s.win(NF,nt(-14),0.95,4.4,6.7); s.win(NF,nt(-10.5),1.5,4.4,6.7)
    s.win(NF,nt(-2),1.5,4.4,6.7)  # two-part window above 1-story bay
    # 1-story 3-sided bay east of entry + projecting bay on porch roof
    s.prism([(-3.6,3.2),(-3.2,4.25),(-0.9,4.25),(-0.5,3.2)],0.7,3.6,cap='roof')
    s.win(((-3.2,4.25),(-0.9,4.25)),0.5,1.5,1.2,3.3)
    s.prism([(-8.6,3.2),(-8.2,4.6),(-5.8,4.6),(-5.4,3.2)],3.9,7.0,cap='roof')
    s.win(((-8.2,4.6),(-5.8,4.6)),0.5,1.3,4.5,6.7,'arch')
    # West end: two 2-story 3-sided bays flanking blind center
    for vc in (-7.4,0.9):
        s.prism([(-16.4,vc-1.7),(-17.45,vc-1.1),(-17.45,vc+1.1),(-16.4,vc+1.7)],0.6,7.0,cap='roof')
        s.win(((-17.45,vc-1.1),(-17.45,vc+1.1)),0.5,1.3,1.2,3.4)
        s.win(((-17.45,vc-1.1),(-17.45,vc+1.1)),0.5,1.3,4.5,6.7)
    s.box(-16.5,-16.38,-3.9,-2.7,1.2,3.4,mat='trim'); s.box(-16.5,-16.38,-3.9,-2.7,4.5,6.7,mat='trim')
    # South rear main: 5 below, 4 above, central door
    for u in (-14.5,-11.5,-5,-2): s.win(SF,1-nt(u),0.95,1.2,3.3)
    s.win(SF,1-nt(-8.25),1.1,0.7,3.2,'door')
    for u in (-14,-10.5,-6,-2.5): s.win(SF,1-nt(u),1.2 if u in (-10.5,-6) else 0.95,4.4,6.7)
    # Wing north irregular + dormer; wing/ell south windows and doors
    s.win((( -0.1,0.45),(4.0,0.45)),0.3,0.9,1.3,3.2); s.win(((-0.1,0.45),(4.0,0.45)),0.75,0.8,4.3,6.0)
    s.dormer(1.9,0.45,'N',5.2,w=1.3,h=1.5,depth=1.6)
    for u in (1.2,6.0,9.5): s.win(((12.6,-9.8),(-0.1,-9.8)),(12.6-u)/12.7,0.95,1.2,3.1)
    s.win(((12.6,-9.8),(-0.1,-9.8)),(12.6-2.8)/12.7,1.05,0.7,3.0,'door')
    s.win(((12.6,-9.8),(-0.1,-9.8)),(12.6-6.5)/12.7,0.9,4.2,5.9)
    # Ell north gable + east side irregular fenestration
    s.win(((4.0,6.17),(12.6,6.17)),0.5,1.05,0.7,3.0,'door')
    s.win(((4.0,6.17),(12.6,6.17)),0.22,0.9,1.4,3.2); s.win(((4.0,6.17),(12.6,6.17)),0.78,0.9,1.4,3.2)
    s.win(((4.0,6.17),(12.6,6.17)),0.5,0.9,4.3,5.9)
    for v in (-6.5,-2.0,2.5): s.win(((12.6,-9.8),(12.6,6.17)),(v+9.8)/15.97,0.9,1.3,3.1)
    s.win(((12.6,-9.8),(12.6,6.17)),0.72,0.85,4.2,5.8)
    s.band(-16.4,-0.1,-9.75,3.2,0,0.7,mat='accent',off=0.08)   # granite foundation
    s.band(-16.4,-0.1,-9.75,3.2,7.15,7.6,mat='trim',off=0.14)  # bracketed cornice
    s.brackets(((-16.4,3.55),(-0.1,3.55)),7.2,n=14)
    s.band(4.0,12.6,-9.8,6.17,0,0.55,mat='accent',off=0.07)
    # North entrance porch: deck, chamfered posts, frieze, flat roof, steps
    s.box(-10.6,-3.9,3.2,5.35,0.55,0.75,mat='trim')
    s.box(-10.75,-3.75,3.2,5.5,3.65,3.9,mat='roof')
    s.box(-10.75,-3.75,5.32,5.5,3.15,3.65,mat='trim')          # jigsawn frieze band
    for u in (-10.35,-8.6,-6.9,-5.2,-4.05): s.column(u,5.2,0.75,3.65,0.11)
    s.rail(((-10.5,5.3),(-8.3,5.3)),0.75,1.55,n=8); s.rail(((-5.7,5.3),(-4.0,5.3)),0.75,1.55,n=6)
    s.steps(((-10.6,5.35),(-3.9,5.35)),0.5,w=2.4,top=0.65,n=4)
    # Gabled projection above porch bay, 3-part window, cutout gable panel
    s.walls(-8.8,-5.2,1.2,4.45,7.2,9.9)
    s.roof_gable(-8.8,-5.2,1.2,4.45,9.9,11.6,axis="v",over=0.25)
    for u in (-7.9,-7.0,-6.1): s.win(((-8.8,4.45),(-5.2,4.45)),(u+8.8)/3.6,0.62,8.15,9.7)
    s.box(-8.0,-6.0,4.45,4.55,9.95,10.7,mat='trim')
    # South central porch (main) and south wing porch on plain posts
    s.box(-9.6,-6.9,-11.15,-9.75,3.3,3.52,mat='roof')
    for u in (-9.4,-7.1): s.column(u,-11.0,0.6,3.3,0.11)
    s.box(-0.1,8.2,-11.2,-9.8,0.45,0.65,mat='trim')
    s.box(-0.25,8.35,-11.35,-9.8,3.25,3.48,mat='roof')
    for u in (0.2,2.2,4.2,6.2,8.0): s.column(u,-11.1,0.65,3.25,0.11)
    # Ell north truss porch
    s.box(6.6,10.0,6.17,7.35,3.15,3.38,mat='roof')
    for u in (6.85,9.75): s.column(u,7.15,0.55,3.15,0.11)
    s.box(6.6,10.0,7.18,7.35,2.75,3.15,mat='trim')
    s.steps(((4.0,6.17),(12.6,6.17)),0.5,w=1.8,top=0.6,n=3)
    s.chimney(-13.2,-2.8,8.2,11.15,w=0.95,mat='accent')        # west-slope brick chimney
    s.chimney(8.3,-1.5,6.4,8.9,w=0.8,mat='accent')             # ell chimney
    s.box(-11.5,-5.0,-3.42,-3.32,10.22,10.42,mat='trim')       # iron cresting hint, ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.6m/hip ridge 10.2m, gabled facade projection to 11.6m, from two-story Stick form and photo proportions; wing eave 6.4m, ell eave 5.4m/ridge 8.0m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
