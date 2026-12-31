#!/usr/bin/env python3
"""79000633 Glynrich (New Castle County, Delaware).
Evidence: NPS Text Sec.7 + Photos 1-6 viewed. MATCHED building is the Richard Richardson House (Overture name exact for that house): two-story five-bay center-hall double-pile stone main block, lower single-pile two-story wing at east end, gable roofs, modillion cornice, three oversized dormers front and rear, blank end walls (1765 datestone west, 3-over-3 gable windows), 9-over-9 sash with panelled shutters, five-bay hipped-roof porch c.1900 on a dozen posts with central cross-gable pediment, three stuccoed brick interior-end chimneys. The Brick Mill House, second contributing building c.200 ft southeast, is NOT modelled (flagged in README).
Footprint UV (ang 53): main u-12.7..2.64 v-7.04..6.93, wing u2.61..10.12 v0.11..6.93, facade v+; porch projects beyond footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Bespoke
sculpt.py, no procedural generator; explicit dimensions from evidence.
Stages: massing / openings / refine (stage-1/2/3 in rounds/)."""
import sys
from pathlib import Path
REF="79000633"; NAME="Glynrich"; GERS="e6731bbf-91a0-4e1a-8b37-88118b4b1803"
ANG=53; EAVE=7.0; TOTAL=10.6
WALL=[0.36, 0.33, 0.3, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.12, 0.14, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-75.58270251666666, 39.73204475)
FOOTPRINTS=[
 {'gersId': 'e6731bbf-91a0-4e1a-8b37-88118b4b1803', 'version': 2, 'outline': [[-75.5826957, 39.7321551], [-75.5828569, 39.7319902], [-75.5827265, 39.7319149], [-75.5826183, 39.7320255], [-75.5826853, 39.7320643], [-75.5826324, 39.7321185], [-75.5826957, 39.7321551]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000045c1e7e24ae552c0c00c2142b7dd4340deef06874de552c00affd8dab1dd4340ce0017644be552c0417a2f63afdd43404523449e49e552c0452bf702b3dd434009d748b74ae552c0d9887148b4dd4340c2e567d949e552c0f6251b0fb6dd434045c1e7e24ae552c0c00c2142b7dd4340",-75.58270251666666,39.73204475)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-12.85,2.8,-7.2,7.1,0,0.35,mat='trim'); s.box(2.45,10.3,-0.05,7.1,0,0.35,mat='trim')
    s.walls(-12.7,2.64,-7.04,6.93,0,7.0)  # stone main block
    s.roof_gable(-12.7,2.64,-7.04,6.93,7.0,10.2,axis="u",over=0.4)
    s.walls(2.64,10.12,0.11,6.93,0,5.6)  # lower east wing, facade flush
    s.roof_gable(2.64,10.12,0.11,6.93,5.6,8.0,axis="u",over=0.35)
    # five-bay hipped porch across main facade (projects beyond footprint)
    s.box(-12.4,2.4,6.93,9.0,0,0.3,mat='trim')
    s.roof_hip(-12.4,2.4,6.93,9.0,3.55,4.35,inset=1.6,over=0.25)
    s.roof_gable(-7.3,-2.8,6.9,9.05,4.15,5.15,axis="v",over=0.15)  # central cross-gable pediment
def openings(s):
    bays=[-11.0,-8.0,-5.03,-2.0,1.0]  # five bays, door centre
    for u in bays:
        if abs(u+5.03)>0.1:
            s.win(((u-0.55,6.93),(u+0.55,6.93)),0.5,1.05,1.0,2.85)  # 9/9 first
            s.win(((u-0.55,6.93),(u+0.55,6.93)),0.5,1.05,4.15,5.95)  # 9/9 second
        s.win(((u-0.55,-7.04),(u+0.55,-7.04)),0.5,1.05,1.0,2.85)
        s.win(((u-0.55,-7.04),(u+0.55,-7.04)),0.5,1.05,4.15,5.95)
    s.win(((-5.75,6.93),(-4.3,6.93)),0.5,1.25,0.3,3.0,"door")  # frontispiece entrance
    s.win(((-5.75,-7.04),(-4.3,-7.04)),0.5,1.1,0.3,2.8,"door")
    for u in (4.6,8.2):  # wing 6/6 sash, two bays
        s.win(((u-0.5,6.93),(u+0.5,6.93)),0.5,0.95,1.0,2.6)
        s.win(((u-0.5,6.93),(u+0.5,6.93)),0.5,0.95,3.7,5.1)
        s.win(((u+0.5,0.11),(u-0.5,0.11)),0.5,0.95,1.0,2.6)
        s.win(((u+0.5,0.11),(u-0.5,0.11)),0.5,0.95,3.7,5.1)
    s.win(((10.12,2.9),(10.12,4.1)),0.5,0.8,6.1,7.2)  # wing gable 3/3
    s.win(((-12.7,-0.6),(-12.7,0.6)),0.5,0.8,7.6,8.8)  # main west gable 3/3, end walls otherwise blank
def refine(s):
    s.band(-12.7,2.64,-7.04,6.93,6.72,7.02,mat='trim',off=0.13)  # modillion cornice line
    s.band(2.64,10.12,0.11,6.93,5.35,5.6,mat='trim',off=0.1)  # boxed cornice, wing
    for u in (-11.9,-9.5,-7.1,-3.0,-0.6,1.8):  # porch posts, bunched at entrance
        s.column(u,8.82,0.3,3.55,0.11)
    for u in (-6.35,-3.7): s.column(u,8.82,0.3,4.15,0.11)
    for u in (-9.6,-5.03,-0.5):  # three oversized dormers, front and rear
        s.dormer(u,5.6,"N",7.3,w=1.5,h=1.7,depth=2.2)
        s.dormer(u,-5.7,"S",7.3,w=1.5,h=1.7,depth=2.2)
    for u in (4.6,8.2): s.dormer(u,5.65,"N",5.75,w=1.15,h=1.35,depth=1.9)  # wing dormers, Photo 2
    s.chimney(-12.15,-0.05,8.6,10.6,w=1.5,mat='trim')  # stuccoed interior-end chimneys
    s.chimney(2.1,-0.05,8.6,10.6,w=1.5,mat='trim')
    s.chimney(9.55,3.52,6.9,8.9,w=1.15,mat='trim')
    for u in (-11.0,-8.0,-2.0,1.0):  # panelled shutters flanking facade windows
        for du in (-0.82,0.82):
            s.box(u+du-0.22,u+du+0.22,6.93,7.02,1.0,2.85,mat='accent')
            s.box(u+du-0.22,u+du+0.22,6.93,7.02,4.15,5.95,mat='accent')
    s.steps(((-5.75,9.0),(-4.3,9.0)),0.5,w=1.8,top=0.32,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.0/ridge 10.2 m, wing eave 5.6/ridge 8.0 m, chimneys 10.6 m from two-story proportions in Photos 2-4; Overture height 6.0 m is below ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
