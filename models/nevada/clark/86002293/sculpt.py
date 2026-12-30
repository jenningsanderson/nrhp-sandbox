#!/usr/bin/env python3
"""Las Vegas High School Academic Building and Gymnasium (315 S. Seventh St., Las Vegas).
Evidence: Las Vegas High School Academic Building and Gymnasium (1930-31, 315 S Seventh St). NPS Text + Photos 1-2 viewed: Academic Building two-story (basement+2) reinforced concrete, NE-SW longitudinal axis fronting Seventh, 208x82 ft, sixteen-by-five bay symmetrical, flat roof, five-part design central three-bay entrance pavilion linked to projecting corner towers, abbreviated buttresses, ornamented entry with relief, basement 3/3 sash, upper double nine-light triple sash. Gymnasium is separate symmetrical building; modelled ONLY matched Academic Building footprint, gymnasium flagged not modelled.
MATCH: ACCEPT top: score 90.0, point-in-footprint, named Main Building, 1376.2 m2, margin 72.8. Footprint 63.2x26.3 m converges with documented 208x82 ft (63.4x25.0 m).
Frame u at 63 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002293"; NAME='Las Vegas High School Academic Building and Gymnasium'; GERS="fb70e0ed-c6b6-4856-b55d-83f71f02757c"
ANG=63; EAVE=10.8; TOTAL=12.6
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.5, 0.47, 0.43, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-115.1398487409091, 36.165300540909094)
FOOTPRINTS=[
 {'gersId': 'fb70e0ed-c6b6-4856-b55d-83f71f02757c', 'version': 2, 'outline': [[-115.1400973, 36.1651474], [-115.1401371, 36.165094], [-115.1398871, 36.1649859], [-115.1398539, 36.1650404], [-115.1398876, 36.1650556], [-115.1398615, 36.1651052], [-115.1398133, 36.1650886], [-115.1396265, 36.1653895], [-115.1396605, 36.1654092], [-115.1396302, 36.1654545], [-115.1395952, 36.1654392], [-115.1395633, 36.1654896], [-115.1398069, 36.1655939], [-115.1398378, 36.1655445], [-115.1398011, 36.1655309], [-115.1398975, 36.1653839], [-115.1398896, 36.1653777], [-115.1399017, 36.1653686], [-115.1399264, 36.1653818], [-115.1399831, 36.1653049], [-115.1399539, 36.1652964], [-115.1400608, 36.1651302], [-115.1400973, 36.1651474]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000008170aa5af7c85cc07d02cd8c23154240345d9901f8c85cc00762d9cc2115424077e805e9f3c85cc08b660a421e154240f5adc55df3c85cc06742380b201542406bc71eebf3c85cc0c602ba8a201542400c1ea67df3c85cc02433cd2a22154240efc27bb3f2c85cc0a1f88c9f21154240ebc9fca3efc85cc008cdae7b2b154240c1029832f0c85cc0903af0202c1542402ca281b3efc85cc0ef3cf19c2d1542406eabb420efc85cc0fbbc981c2d154240334ee89aeec85cc000ea61c32e15424054d0a398f2c85cc06375502e32154240a76f3e1af3c85cc02fc4ea8f30154240781c5080f2c85cc01dfdd41d30154240b3d2a414f4c85cc079e4b44c2b1542403c4382f3f3c85cc06d7eb2182b154240e8894226f4c85cc085645ccc2a15424035f6db8df4c85cc0432d173b2b154240881fad7bf5c85cc02daf01b628154240a6dc3301f5c85cc0c212b46e28154240e7dc92c1f6c85cc07d4a84fc221542408170aa5af7c85cc07d02cd8c23154240",-115.1398487409091,36.165300540909094)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-31.8,31.8,-13.2,13.2,0,1.2,mat='trim')
    s.walls(-31.5,31.5,-12.6,12.6,1.2,10.8)
    s.box(-32.0,32.0,-13.1,13.1,10.8,11.25,mat='trim')  # cornice/parapet cap
    s.box(-31.2,31.2,-12.3,12.3,11.2,11.4,mat='roof')
    s.walls(-6.0,6.0,-14.2,-12.6,1.2,12.2,sides='NESW')  # central entrance pavilion NW
    s.walls(-31.5,-25.5,-14.0,-12.6,1.2,12.0,sides='NESW')  # corner tower W
    s.walls(25.5,31.5,-14.0,-12.6,1.2,12.0,sides='NESW')  # corner tower E
    for h0,h1 in [(2.0,3.6),(5.0,7.6),(8.4,10.4)]:
        W((-31.5,-12.6),(31.5,-12.6),[0.06,0.13,0.2,0.27,0.34,0.66,0.73,0.8,0.87,0.94],2.0,h0,h1)
        W((-31.5,12.6),(31.5,12.6),[0.08,0.18,0.28,0.38,0.5,0.62,0.72,0.82,0.92],2.0,h0,h1)
    W((-6.0,-14.2),(6.0,-14.2),[0.5],2.4,1.2,4.6,'door')
    W((-6.0,-14.2),(6.0,-14.2),[0.2,0.5,0.8],1.8,5.6,8.2); W((-6.0,-14.2),(6.0,-14.2),[0.2,0.5,0.8],1.8,8.8,10.6)
    W((-31.5,-14.0),(-25.5,-14.0),[0.5],1.8,5.0,7.6); W((25.5,-14.0),(31.5,-14.0),[0.5],1.8,5.0,7.6)
    W((31.5,-12.6),(31.5,12.6),[0.25,0.5,0.75],1.8,5.0,7.6)
    W((-31.5,12.6),(-31.5,-12.6),[0.25,0.5,0.75],1.8,5.0,7.6)
    for i in range(15):
        u=-28.0+i*4.0; s.box(u-0.35,u+0.35,-13.05,-12.55,1.2,10.8,mat='trim')  # buttress piers
    s.band(-31.5,31.5,-12.6,12.6,4.55,4.9,mat='accent',off=0.07)  # chevron frieze band approx
    s.steps(((-6.0,-14.2),(6.0,-14.2)),0.5,w=4.5,top=1.2,n=5)

    # Stage-5 fix: basement+2 reading, flat parapet, five-part pavilion/towers,
    # sixteen-bay rhythm with triple-sash mullions. Gymnasium remains a
    # separate building, flagged not modelled (matched Academic Building only).
    s.walls(-31.5,31.5,-12.6,12.6,11.25,11.75,sides='NESW')  # flat-roof parapet
    s.band(-31.5,31.5,-12.6,12.6,7.85,8.15,mat='trim',off=0.08)  # floor band
    s.band(-31.5,31.5,-12.6,12.6,1.2,1.65,mat='accent',off=0.08)  # basement band
    s.box(-6.3,6.3,-14.5,-12.3,12.2,12.6,mat='trim')  # pavilion parapet cap
    s.box(-31.8,-25.2,-14.3,-12.3,12.0,12.4,mat='trim')  # corner tower caps
    s.box(25.2,31.8,-14.3,-12.3,12.0,12.4,mat='trim')
    s.box(-2.2,2.2,-14.42,-14.18,4.75,5.45,mat='trim')  # ornamented entry relief panel
    W((-31.5,-14.0),(-25.5,-14.0),[0.5],1.8,8.4,10.4); W((25.5,-14.0),(31.5,-14.0),[0.5],1.8,8.4,10.4)
    W((-31.5,-14.0),(-25.5,-14.0),[0.5],1.5,2.0,3.6); W((25.5,-14.0),(31.5,-14.0),[0.5],1.5,2.0,3.6)
    for i in range(16):
        u=-29.55+i*3.94
        if -7.0 < u < 7.0: continue  # central pavilion carries its three bays
        for (h0,h1) in [(5.0,7.6),(8.4,10.4)]:
            s.box(u-0.05,u+0.05,-12.78,-12.55,h0,h1,mat='trim')  # triple-sash mullion
            s.box(u-0.68,u-0.58,-12.78,-12.55,h0,h1,mat='trim')
            s.box(u+0.58,u+0.68,-12.78,-12.55,h0,h1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8 m, pavilion/tower parapet 12.6 m (basement + two tall stories); Overture height 11.22 m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
