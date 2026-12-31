#!/usr/bin/env python3
"""Ivinson Mansion and Grounds, Laramie (72001295).
Evidence read/seen: NPS nomination Section 7 + Photos (south front and SE
views, Laramie Plains Museum sign), fetched cache-first sequentially to
shared Wyoming NPS cache 2026-12-30 (200s, no 429). Built 1892, W.E. Ware:
31x61 ft, 35.5 ft high, three floors + cellar, front porch 17x32 ft;
foundation/first level stone, above frame with pointed painted shingles;
tower toward front on each side (SE octagonal, SW cone/pyramidal in photos),
turned/Eastlake porch work, E.I.-1892 monogram, stained glass in piazza.
Block bounded University N / Ivinson S / Sixth W / Seventh E; carriage
house NE and Virginia Cottage (1924) N are separate structures, not modelled.
Match: top candidate ad8e9ac7 (point-in, rectangle NE) is a cottage/carriage
block, NOT the mansion; reassigned to candidate 5484ec31 v2 named
'Laramie Plains Museum' (score 24.3, 15.7 m, 364.2 m2, height 5.60 m),
southmost detailed outline with SE octagon + south porch/bay notches.
Identity firm by name + south frontage; envelope 21.6x25.4 m includes rear
wing/west bay vs documented 31x61 ft core, footprintProblem: one-of-several
(single value; mansion chosen from mansion+cottages complex).
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (=stage 3) + rounds/stage-1..3.gltf. No generic generator,
no photo textures, no Mapillary. PENDING-JUDGE."""
FOOTPRINTS=[
 {'gersId': '5484ec31-aa34-4a14-bb17-a435e0d26db1', 'version': 2, 'outline': [[-105.5890092, 41.3119832], [-105.58901, 41.3119981], [-105.5889896, 41.3119984], [-105.588971, 41.3119984], [-105.5889581, 41.3120028], [-105.5889511, 41.3120105], [-105.5889486, 41.3120188], [-105.5889536, 41.3120339], [-105.5889659, 41.3120395], [-105.5889623, 41.3121023], [-105.5889583, 41.3121166], [-105.5889666, 41.3121299], [-105.5889425, 41.3121299], [-105.5889378, 41.3121798], [-105.5889679, 41.3121808], [-105.5889675, 41.3121873], [-105.5890815, 41.3121927], [-105.5890882, 41.312127], [-105.5891506, 41.312129], [-105.5891535, 41.3120768], [-105.5891901, 41.3120786], [-105.5891953, 41.3120211], [-105.5891416, 41.3120181], [-105.5891424, 41.3120069], [-105.5891349, 41.3119894], [-105.5891059, 41.311967], [-105.5890397, 41.3119639], [-105.5890092, 41.3119832]]},
]
import math, sys
from pathlib import Path
REF="72001295"; NAME="Ivinson Mansion and Grounds"
GERS="5484ec31-aa34-4a14-bb17-a435e0d26db1"
ANG=0; EAVE=7.2; TOTAL=10.8
WALL=[0.92,0.90,0.84,1]; ROOF=[0.30,0.29,0.30,1]; ACCENT=[0.14,0.13,0.14,1]; TEXTURE="clapboard"
ANCHOR=(-105.5890327,41.3120622)
WKB="0103000000010000001c000000c3c2a453b2655ac06273c410efa7444016c1ff56b2655ac002f5c18defa74440c96b6f01b2655ac0c1334690efa74440b7d26bb3b1655ac0c1334690efa74440b78d507db1655ac056212fb5efa744405e5cf45fb1655ac01ac1c6f5efa7444099017855b1655ac05bde663bf0a7444022b7706ab1655ac026df11baf0a7444064bd079eb1655ac0b4c70be9f0a74440ed44ee8eb1655ac0d1c0d9f7f2a744404c4d277eb1655ac0f5c4ce6ff3a74440ed5bf7a0b1655ac0484d60dff3a744405e2ee23bb1655ac0484d60dff3a7444034982b28b1655ac065bcf781f5a7444034396ba6b1655ac035385b8af5a744400ababda4b1655ac0ffdce1c0f5a744406f4be482b3655ac064462eeef5a74440695dfe9eb3655ac06b990cc7f3a74440cddab7a4b4655ac00c91d3d7f3a74440bbb4e1b0b4655ac090ebf021f2a7444020a8644ab5655ac007640a31f2a744403e1d3460b5655ac0bb14b24ef0a74440a42df87eb4655ac04aa18735f0a74440f72b5382b4655ac02cd093d7efa74440aa1bde62b4655ac06ed9c644efa744405d983be9b3655ac03337df88eea74440ece291d3b2655ac02d04de6eeea74440c3c2a453b2655ac06273c410efa74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local u east / v north; south front (Ivinson Ave) at v~-7, porch to -10.6.
# Main core, west square tower, east octagonal tower, west round bay, rear wing.
MX0,MX1,MY0,MY1=-9.5,6.5,-7.0,7.5
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: stone ground floor (trim), shingled upper (wall)
    s.walls(MX0,MX1,MY0,MY1,0,3.0,mat="trim")
    s.walls(MX0,MX1,MY0,MY1,3.0,EAVE,mat="wall")
    s.roof_gable(MX0,MX1,MY0,MY1,EAVE,9.3,axis="u",over=0.45)
    # Stage 5 (judge fix 1): towers lowered to documented 35.5 ft = 10.8 m
    # overall. SW square tower + pyramidal cap; SE octagonal + cone, lower.
    s.walls(-9.5,-5.3,-7.0,-2.8,0,3.0,mat="trim")
    s.walls(-9.5,-5.3,-7.0,-2.8,3.0,7.9,mat="wall")
    s.pyramid(-7.4,-4.9,2.25,2.25,7.9,10.6)
    s.cyl(-7.4,-4.9,0.08,10.6,10.8,mat="accent",seg=6)
    # East (SE) octagonal tower + cone
    s.cyl(4.9,-5.1,2.55,0,3.0,mat="trim",seg=8)
    s.cyl(4.9,-5.1,2.55,3.0,8.0,mat="wall",seg=8)
    s.cone(4.9,-5.1,2.72,8.0,10.45,seg=8)
    s.cyl(4.9,-5.1,0.08,10.45,10.65,mat="accent",seg=6)
    # West round bay + conical cap; central south bay (2nd floor, photo)
    s.cyl(-10.2,-0.6,1.9,0,3.0,mat="trim",seg=12)
    s.cyl(-10.2,-0.6,1.9,3.0,5.6,mat="wall",seg=12)
    s.cone(-10.2,-0.6,2.15,5.6,6.5,seg=12)
    s.cyl(-0.6,-7.0,1.85,3.0,6.1,mat="wall",seg=12)
    s.cone(-0.6,-7.0,1.95,6.1,6.45,seg=12)  # curved-bay cap under dormer
    # North rear wing inside outline envelope
    s.walls(-4.2,7.6,7.5,13.6,0,3.0,mat="trim")
    s.walls(-4.2,7.6,7.5,13.6,3.0,6.0,mat="wall")
    s.roof_hip(-4.2,7.6,7.5,13.6,6.0,8.1,inset=2.6,over=0.4)
    s.chimney(5.8,4.5,8.2,10.3,w=0.85,mat="trim")
    s.chimney(-3.5,10.5,7.0,9.0,w=0.8,mat="trim")
    if stage<2: return s
    # Stage 2 openings/features: south front rhythm from photos
    south=((MX1,MY0),(MX0,MY0)); east=((MX1,MY0),(MX1,MY1))
    west=((MX0,MY1),(MX0,MY0)); north=((MX0,MY1),(MX1,MY1))
    for t in (0.18,0.38,0.62,0.82):
        s.win(south,t,1.05,3.7,5.7)
    s.win(south,0.5,1.15,3.7,5.8)  # bay centre (approx on wall line)
    for t in (0.12,0.88):
        s.win(south,t,1.0,0.8,2.6)
    # Paired arched windows, west tower south face; tower windows
    tw=(( -5.3,-7.0),(-9.5,-7.0))
    for t in (0.38,0.62): s.win(tw,t,0.72,6.3,7.9,kind="arch")
    s.win(tw,0.5,0.95,3.8,5.7)
    # Stage 5 (judge fix 2): SE octagon windows ON the tower faces. The old
    # segment midpoint sat at r=1.8 inside the r=2.55 tower (black tab).
    # SE diagonal face centre (6.70,-6.90); S face v=-7.65; E face u=7.45.
    te=((6.01,-7.59),(7.39,-6.21))
    ts=((2.35,-7.65),(7.45,-7.65)); tee=((7.45,-7.65),(7.45,-2.55))
    for seg in (te,ts,tee):
        s.win(seg,0.5,0.9,6.05,7.3); s.win(seg,0.5,0.95,3.8,5.6)
    s.win(te,0.5,0.9,0.8,2.6); s.win(tee,0.5,0.9,0.8,2.6)
    # Diamond ornaments between floors on SE/S/E tower faces (photos)
    for seg in (te,ts,tee):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.72,
                 [(-.5,5.92),(0,6.28),(.5,5.92),(0,5.56)],"accent",0.10)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.40,
                 [(-.5,5.92),(0,6.12),(.5,5.92),(0,5.72)],"trim",0.13)
    # Central curved bay fenestrated on its own curved surface (fix 4):
    # S tangent + SW/SE angled faces, not the flat wall line behind it.
    bay_s=((-2.45,-8.85),(1.25,-8.85))
    bay_sw=((-2.45,-8.85),(-1.91,-8.31)); bay_se=((0.71,-8.31),(1.25,-8.85))
    s.win(bay_s,0.5,1.05,3.7,5.7)
    s.win(((-2.2,-8.55),(-1.55,-8.75)),0.5,0.7,3.7,5.7)
    s.win(((0.35,-8.75),(1.0,-8.55)),0.5,0.7,3.7,5.7)
    # Third-floor south rhythm under eave
    for t in (0.18,0.82): s.win(south,t,0.85,6.05,6.95)
    for seg in (east,west):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,3.8,5.7); s.win(seg,t,0.95,0.8,2.6)
    for t in (0.25,0.5,0.75): s.win(north,t,1.0,3.8,5.7)
    # Rear wing windows
    rn=((-4.2,13.6),(7.6,13.6)); re=((7.6,7.5),(7.6,13.6))
    for t in (0.2,0.45,0.7,0.9): s.win(rn,t,1.0,3.6,5.4); s.win(rn,t,0.95,0.8,2.6)
    for t in (0.35,0.7): s.win(re,t,1.0,3.6,5.4); s.win(re,t,0.95,0.8,2.6)
    rw=((-4.2,13.6),(-4.2,7.5))
    for t in (0.35,0.7): s.win(rw,t,1.0,3.6,5.4); s.win(rw,t,0.95,0.8,2.6)
    # Central south gable dormer with paired window (photo)
    s.dormer(-0.6,-6.2,"S",6.55,w=3.4,h=2.1,depth=2.2)
    # Front porch 17x32 ft: deck, hip roof, turned posts, pediment, steps
    s.box(-5.4,3.9,-10.7,-6.9,0,0.45,mat="trim")
    # Stage 5 (judge fix 3): steeper, shorter-inset hip so porch roof reads
    # as a hip, not a flat slab; turned posts get collars (Eastlake class).
    s.roof_hip(-5.4,3.9,-10.7,-6.9,3.45,5.3,inset=1.3,over=0.45)
    for u in (-5.1,-2.8,-0.6,1.6,3.6):
        s.column(u,-10.35,0.45,3.45,r=0.15,mat="wall")
        s.cyl(u,-10.35,0.23,1.75,1.95,mat="accent",seg=10)
        s.cyl(u,-10.35,0.23,3.05,3.28,mat="accent",seg=10)
    for v in (-9.2,-7.8):
        s.column(-5.1,v,0.45,3.45,r=0.15,mat="wall")
        s.column(3.6,v,0.45,3.45,r=0.15,mat="wall")
    s.rail(((-5.1,-10.35),(3.6,-10.35)),0.45,1.35,n=22)
    s.brackets(((-5.1,-10.5),(3.6,-10.5)),3.42,n=9)
    s.win(south,0.30,1.25,0.45,2.95,kind="door")
    s.win(south,0.62,1.5,0.8,2.8)  # stained-glass piazza window class
    s.steps(((-5.4,-10.95),(3.9,-10.95)),0.30,w=2.2,top=0.45,n=3)
    if stage<3: return s
    # Stage 3 materials: dark trim bands (photo), stone coursing, diamond
    # ornaments on SE tower, eave/frieze bands. Clapboard texture carries
    # the pale painted-shingle wall colour.
    for z0,z1 in ((2.85,3.18),(5.85,6.25),(6.95,7.25)):
        s.band(MX0,MX1,MY0,MY1,z0,z1,mat="accent",off=0.09)
    s.band(-9.5,-5.3,-7.0,-2.8,7.55,7.92,mat="accent",off=0.12)
    s.band(-9.5,-5.3,-7.0,-2.8,5.85,6.25,mat="accent",off=0.09)
    s.cyl(4.9,-5.1,2.66,7.65,8.02,mat="accent",seg=8)
    s.cyl(4.9,-5.1,2.66,2.85,3.18,mat="accent",seg=8)
    s.cyl(-0.6,-7.0,1.96,5.82,6.12,mat="accent",seg=12)
    s.cyl(-0.6,-7.0,1.96,3.0,3.28,mat="accent",seg=12)
    s.cyl(-10.2,-0.6,2.0,5.35,5.65,mat="accent",seg=12)
    for z in (0.75,1.5,2.25):
        s.band(MX0,MX1,MY0,MY1,z,z+0.10,mat="accent",off=0.05)
    s.band(-4.2,7.6,7.5,13.6,2.85,3.18,mat="accent",off=0.09)
    s.band(-4.2,7.6,7.5,13.6,5.75,6.05,mat="accent",off=0.10)
    # Rear-wing corner boards so it is not a plain grey slab (fix 4)
    for x in (-4.2,7.6):
        for y in (7.5,13.6):
            s.box(x-0.13,x+0.13,y-0.13,y+0.13,0,6.0,mat="accent")
    # Porch frieze (light trim) + pediment panel carrying monogram disc
    # with cross bars (E.I.-1892 class; lettering not modelled as texture)
    s.box(-5.55,4.05,-10.85,-10.55,3.08,3.45,mat="trim")
    s.box(-1.35,0.15,-10.92,-10.68,3.45,4.55,mat="trim")
    s.win(((-1.35,-10.92),(0.15,-10.92)),0.5,0.72,3.68,4.40,kind="disc")
    s.box(-0.68,-0.52,-10.98,-10.90,3.72,4.36,mat="trim")
    s.box(-0.92,-0.28,-10.98,-10.90,3.97,4.11,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 31x61 ft, 35.5 ft (10.8 m) high, 3 floors; stage 5 towers lowered to 10.8 m overall (SW pyramid 10.6, SE octagon cone 10.15), eave 7.2 m, main ridge 9.3 m; named mansion footprint, one-of-several complex. Pending re-judge.")
if __name__=="__main__":
    import shutil
    # Stage 5 fix round: stages 1-3 retained untouched on disk;
    # candidate == rounds/stage-5.gltf. Pending re-judge.
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"one-of-several","status":"pending-re-judge",
                "heldReason":"Stage-5 fix of HELD 3.40: towers to documented 10.8 m, SE octagon windows+diamonds on-face (tab removed), hipped porch + turned collars + monogram disc, curved bay fenestrated, rear wing regularised; mansion one-of-several complex; pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
