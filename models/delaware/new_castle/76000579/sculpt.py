#!/usr/bin/env python3
"""Rockwood (610 Shipley Rd., Wilmington).
Evidence: Section 7: 'two-and-a-half-story mansion is made of rough, dark, Brandywine granite, with finished, gray granite quoins, window and door surrounds. Wooden bargeboards, finials and pendants... roof is gabled, covered with tin, and surmounted by clustered, red brick chimneys'; entrance (north) front 'Two large, projecting, gabled bays frame the two-bayed center section... projecting entrance porch is supported by slender Gothic columns'; 'glass-enclosed conservatory projects in an easterly direction'; garden front 'single-story veranda spans the entire front and the seven bays are organized into a 3:1:3 grouping... small gables top the side sections and echo... large gable of the central pavilion'; west/servant wing includes 1856 and 1895 additions. Porter's house, gardener's cottage, stable/carriage house are separate (carriage house candidate 4ad7155b, NOT modelled). Photos pp.1 (garden front, veranda, central/side gables, chimneys) and 3 (west wing) viewed.
MATCH: Top candidate chosen: exact Overture name 'Rockwood', point-in-footprint, polygon-overlap 1.00, score 145.0, dist 0.0 m, area 762.2 m2. Identity confident. Footprint merges mansion + west wing + conservatory (64 m long); decomposed by Section 7. Complex outbuildings flagged, not modelled.
Frame u at 3.6 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000579"; NAME="Rockwood"; GERS="6bb55ce9-89fc-4a9b-9d12-a3bc109b334e"
ANG=3.6; EAVE=8.2; TOTAL=12.9
WALL=[0.38, 0.36, 0.34, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.14, 0.18, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-75.52075685581396, 39.77249071162791)
FOOTPRINTS=[
 {'gersId': '6bb55ce9-89fc-4a9b-9d12-a3bc109b334e', 'version': 2, 'outline': [[-75.5212939, 39.7725174], [-75.5212856, 39.7724132], [-75.5210163, 39.7724258], [-75.521016, 39.7724452], [-75.5209194, 39.7724452], [-75.5209158, 39.7724174], [-75.520822, 39.7724236], [-75.5208225, 39.7724134], [-75.5207686, 39.7724161], [-75.5207694, 39.7724267], [-75.5206673, 39.7724318], [-75.5206687, 39.7724483], [-75.5206324, 39.7724534], [-75.5206298, 39.7724431], [-75.5205989, 39.7724441], [-75.5205989, 39.7724503], [-75.520564, 39.7724503], [-75.5205654, 39.7724617], [-75.5205506, 39.7724617], [-75.5205426, 39.7724751], [-75.5205442, 39.7724854], [-75.5205506, 39.7724936], [-75.520564, 39.7724957], [-75.5205667, 39.7725039], [-75.5206029, 39.7725029], [-75.5206032, 39.7725132], [-75.5206418, 39.7725111], [-75.5206418, 39.7724998], [-75.5206794, 39.7724988], [-75.5206821, 39.7725204], [-75.5206499, 39.7725214], [-75.5206515, 39.7725534], [-75.5206861, 39.7725524], [-75.5206861, 39.7725678], [-75.5207826, 39.7725678], [-75.5207843, 39.7725844], [-75.5208285, 39.7725833], [-75.5208285, 39.7725658], [-75.5208899, 39.7725637], [-75.5208886, 39.7725524], [-75.5209264, 39.7725504], [-75.5209237, 39.7725318], [-75.5212939, 39.7725174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002b000000ad0617e15ce152c0a44ba4d9e1e243400cf846be5ce152c0d67f8c6fdee24340b54bc05458e152c017cb3ed9dee24340562c7e5358e152c0e1f9fb7bdfe2434086b652be56e152c0e1f9fb7bdfe243400f3e39af56e152c041eec792dee243406342cc2555e152c04d54cac6dee243405721e52755e152c0fffe3971dee243402872d24554e152c0b233e087dee243407c702d4954e152c05287cbe0dee243402f66f09c52e152c0f9b1930bdfe2434041a3cfa252e152c0e72cfd95dfe243403bcf8e0a52e152c08e57c5c0dfe24340ac14a7ff51e152c0ab425e6adfe2434059750c7e51e152c07cbec172dfe2434059750c7e51e152c08824c4a6dfe2434065deaaeb50e152c08824c4a6dfe24340771b8af150e152c0cf746506e0e2434072ba76b350e152c0cf746506e0e2434030cbe89150e152c0b7bccd76e0e24340d7c79e9850e152c099d134cde0e2434072ba76b350e152c0452ffe11e1e2434065deaaeb50e152c07be69b23e1e24340bff8fdf650e152c027446568e1e24340fa6cd38e51e152c057c80160e1e24340598c159051e152c039dd68b6e1e243408ffbfb3152e152c00426cba4e1e243408ffbfb3152e152c051950046e1e24340dcacb0cf52e152c081199d3de1e2434035c703db52e152c015bfcef2e1e243409a4af55352e152c0e63a32fbe1e243404147ab5a52e152c0f1b4a107e3e24340d6becaeb52e152c021393effe2e24340d6becaeb52e152c0a9786d80e3e24340dbd48a8054e152c0a9786d80e3e243404c31ac8754e152c02cb3ad0be4e24340c8940f4155e152c0c7777302e4e24340c8940f4155e152c00981a66fe3e243404554974256e152c0d3c9085ee3e24340fe76233d56e152c021393effe2e24340dfe7aedb56e152c0804177eee2e2434086cd5bd056e152c05d0f7052e2e24340ad0617e15ce152c0a44ba4d9e1e24340",-75.52075685581396,39.77249071162791)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-45.9,18.4,-8.4,10.8,0,0.35,mat='trim')
    # mansion raised / west wing lowered so the mansion dominates the long
    # wing as in Photos pp.1/3
    s.walls(-14.0,13.2,-7.0,8.8,0,8.2); s.roof_gable(-14.0,13.2,-7.0,8.8,8.2,12.2,axis="u",over=0.45)
    s.walls(-28.0,-14.0,-5.8,5.8,0,6.2); s.roof_gable(-28.0,-14.0,-5.8,5.8,6.2,8.8,axis="u",over=0.4)
    s.walls(-45.7,-28.0,-5.8,5.8,0,5.6); s.roof_gable(-45.7,-28.0,-5.8,5.8,5.6,8.0,axis="u",over=0.4)
    s.walls(13.2,18.2,-5.5,1.7,0.3,3.9,mat='accent'); s.roof_hip(13.2,18.2,-5.5,1.7,3.9,5.4,inset=1.8,over=0.25)
    s.walls(-3.2,3.2,-8.2,-7.0,0,8.2); s.roof_gable(-3.2,3.2,-8.2,0.9,8.2,11.7,axis="v",over=0.35)
    # garden (south) side sections are projecting gabled bays echoing the
    # central pavilion (Section 7, Photo p.1), not flat facade triangles
    for u0,u1 in ((-12.0,-5.0),(5.0,12.0)):
        s.walls(u0,u1,-8.0,-7.0,0,8.2); s.roof_gable(u0,u1,-8.0,0.9,8.2,10.8,axis="v",over=0.35)
    # north entrance front: two large projecting gabled bays framing the
    # two-bayed centre section (Section 7)
    for u0,u1 in ((-12.0,-5.5),(5.5,12.0)):
        s.walls(u0,u1,8.8,10.6,0,8.2); s.roof_gable(u0,u1,0.9,10.6,8.2,11.4,axis="v",over=0.35)

def openings(s):
    # garden front 3:1:3 -- three windows on each projecting side bay front
    for u in (-10.5,-8.5,-6.5,6.5,8.5,10.5):
        s.win(((u-0.85,-8.0),(u+0.85,-8.0)),0.5,1.25,0.5,3.5); s.win(((u-0.85,-8.0),(u+0.85,-8.0)),0.5,1.15,4.8,7.6)
    s.win(((-0.95,-8.2),(0.95,-8.2)),0.5,1.7,0.4,3.6,"door"); s.win(((-0.85,-8.2),(0.85,-8.2)),0.5,1.3,4.8,7.6)
    # north projecting bays: paired regular windows per floor + gable window
    for uc in (-8.75,8.75):
        for du in (-1.6,1.6):
            s.win(((uc+du-0.8,10.6),(uc+du+0.8,10.6)),0.5,1.25,0.6,3.6); s.win(((uc+du-0.8,10.6),(uc+du+0.8,10.6)),0.5,1.15,4.8,7.6)
        s.win(((uc-0.55,10.6),(uc+0.55,10.6)),0.5,0.85,8.7,10.1)
    # two-bayed centre between the north bays, porch centred over it
    s.win(((-2.3,8.8),(-0.7,8.8)),0.5,1.4,0.15,3.5,"door"); s.win(((0.9,8.8),(2.5,8.8)),0.5,1.25,0.6,3.6)
    s.win(((-2.3,8.8),(-0.7,8.8)),0.5,1.25,4.8,7.6); s.win(((0.9,8.8),(2.5,8.8)),0.5,1.15,4.8,7.6)
    for u,top in ((-40,5.0),(-34,5.0),(-24,5.5),(-19,5.5)):
        s.win(((u-0.8,-5.8),(u+0.8,-5.8)),0.5,1.15,0.8,3.2); s.win(((u-0.8,-5.8),(u+0.8,-5.8)),0.5,1.1,3.9,top)
        s.win(((u+0.8,5.8),(u-0.8,5.8)),0.5,1.1,0.9,3.2)
    for v in (-4.0,0.0,4.5): s.win(((13.2,v-0.8),(13.2,v+0.8)),0.5,1.1,4.8,7.6)
    s.win(((15.0,-5.5),(17.4,-5.5)),0.5,1.8,0.6,3.5)

def refine(s):
    # garden veranda full width of main front + north entrance porch
    s.box(-14.2,13.4,-8.75,-6.95,3.55,3.8,mat='roof')
    for u in range(-14,14,4): s.column(float(u),-8.45,0.3,3.55,0.11)
    s.box(-2.7,2.7,8.8,10.7,0,0.3,mat='trim'); s.roof_gable(-2.9,2.9,8.75,10.85,3.7,5.0,axis="v",over=0.15)
    for u in (-2.45,-0.85,0.85,2.45): s.column(u,10.45,0.3,3.7,0.09)
    # finials on the projecting garden bay gables + central pavilion
    for uc in (-8.5,8.5): s.cyl(uc,-8.1,0.07,10.75,11.4,mat='accent',seg=6)
    s.cyl(0.0,-8.35,0.08,11.65,12.35,mat='accent',seg=6)
    # clustered chimneys (granite-toned; red brick not a separate material)
    for u,v,h in ((-12.5,0.9,12.9),(-1.0,0.9,12.9),(11.5,0.9,12.9),(-21.0,0.0,9.6),(-37.0,0.0,8.8)):
        s.chimney(u-0.45,v,9.8,h,w=0.72); s.chimney(u+0.45,v,9.8,h,w=0.72)
    # west-wing south balcony (1895 wing, Photo p.3)
    s.box(-44.5,-29.5,-7.6,-5.75,3.35,3.55,mat='roof'); s.box(-44.5,-29.5,-7.6,-5.75,5.35,5.55,mat='roof')
    for u in range(-44,-29,3): s.column(float(u),-7.35,0.3,5.35,0.11)
    s.band(-14.0,13.2,-7.0,8.8,7.85,8.2,mat='trim',off=0.1)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-and-a-half-story mansion eave 8.2 m, gable ridge 12.2 m, clustered chimneys to 12.9 m, west wing lowered (eaves 6.2/5.6 m) so the mansion dominates, from Photos pp.1,3; Overture height 5.32 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
