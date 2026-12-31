#!/usr/bin/env python3
"""Townsend Hotel (Hotel Townsend), 115 N. Centre St., Casper (83004303).
Evidence read/seen: NPS nomination Section 7 + continuation + Photos (digitized
Text+Photos, fetched to shared Wyoming NPS cache 2026-12-30; photos viewed:
west front from southeast with Masonic Temple abutting south, back with
HOTEL TOWNSEND roof sign + fire escape, lobby, cast-stone close-up). 1923,
5-story fireproof hotel, 70 ft frontage x 140 ft depth, east side of Centre St,
rectangular changing to W at Level 2 (two north-facing light wells ~11 ft wide
x 56 ft deep dividing Levels 2-5 into thirds), heights L1-L2 14'8, L2/3/4 10 ft
each, L5 14 ft to roof deck, 3 ft parapet, 61'8 total; 3 brick mechanical
penthouses + elevator/stair penthouse; Masonic Temple abuts south for 100 ft to
~53 ft. West facade base/shaft/capital: cast-stone base (Levels 1-2, 3 glazing
bays, centre canopy on tie rods, 4 double Doric pilasters, frieze, cornice,
8 Level-2 windows), shaft Levels 3-5 six window rows (brick arches + cast-stone
keystones at L3-4), 3-band capital cornice. North/east/south brick infill
panels, wood double-hung windows.
Match REASSIGNED: top candidates (Rialto Theater e1f85e4e etc., ~160 m south)
are neighbours across 2nd St, rejected. Chosen ddd596ca 'Townsend Justice
Center': west edge on Centre St, E-W depth 42.1 m = documented 140 ft, south
edge abuts the Overture-named Masonic Temple exactly as Section 7 describes;
NRHP point sits ~185 m south in/near 2nd St. footprintProblem too-big: outline
is merged northward (61 m N-S vs documented 70 ft = 21.3 m frontage), so the
hotel is modelled in the southern 21.3 m strip of the footprint only.
Anchor = footprint ring vertex-mean, never the NRHP point; the anchor lies
in the merged northern remainder, ~24.6 m north of the modelled strip
centre (local strip centre x=8.29, y=-24.61 about the anchor), so any
placement MUST honour that model-origin offset and must not assume the
anchor is inside the modelled hotel. No arguments; writes candidate.gltf
beside itself and copies it to rounds/stage-5.gltf (stages 1-3 not
rewritten). Stage 5 (judge fix, mean 3.0 HELD): south windows removed
behind the 100 ft / ~53 ft Masonic abutment (eastern ~40 ft only),
invented north Level-1 windows removed, trim recoloured natural-grey cast
stone, capital bands 1/3 brick with diamond/dentil ticks and cast-stone
coping only, west windows enlarged, centre canopy thinned on tie rods,
fire-escape stairs added; brick texture carries the wall colour (no
near-white wash). Southern-strip placement re-checked against the outline
geometry (straight west/south/east edges through the strip; west notch
begins ~30 m north of the south edge) but still not independently verified
against aerial/current imagery (Mapillary panorama search 2026-12-30:
0 panoramas within 250 m of the strip centre). No generic generator, no
photo textures. Held, pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': 'ddd596ca-c922-4014-8aae-5a21aec2efa1', 'version': 2, 'outline': [[-106.3249728, 42.8506205], [-106.3250311, 42.8506206], [-106.3250315, 42.8503484], [-106.3246309, 42.8503481], [-106.3245158, 42.850348], [-106.3245151, 42.8508738], [-106.3248494, 42.850874], [-106.3248494, 42.8508976], [-106.3249725, 42.8508977], [-106.3249726, 42.850757], [-106.3250304, 42.8507571], [-106.3250305, 42.8506568], [-106.3249728, 42.8506567], [-106.3249728, 42.8506205]]},
]
import math, sys
from pathlib import Path
REF="83004303"; NAME="Townsend Hotel"
GERS="ddd596ca-c922-4014-8aae-5a21aec2efa1"
ANG=0; EAVE=17.89; TOTAL=18.8
WALL=[0.48, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16,0.20,0.26,1]; TEXTURE="brick"
ANCHOR=(-106.32487498461539, 42.850665869230774)
WKB="0103000000010000000e000000bb05b75acc945ac05167ee21e16c4540b52b3e4fcd945ac0e626c522e16c4540deaaeb50cd945ac05c1a6437d86c454059b1aec0c6945ac09ddbdf34d86c45404202ebddc4945ac0081c0934d86c4540b963fbdac4945ac0fa02c46ee96c454004482355ca945ac023827170e96c454004482355ca945ac0591f6a36ea6c45405ce67459cc945ac0edde4037ea6c45402646e059cc945ac0eaebf99ae56c45402c8d4e4ccd945ac07fabd09be56c4540f6ecb94ccd945ac05d0f7052e26c4540bb05b75acc945ac0c84f9951e26c4540bb05b75acc945ac05167ee21e16c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Footprint bounds local u east / v north (m about anchor); merged outline
# x -12.76..29.33 (42.1 m = 140 ft depth), y -35.28..25.73 (merged northward).
# Documented hotel = southern strip: 70 ft frontage north from south edge.
X0,X1=-12.76,29.33; Y0=-35.28; Y1=Y0+21.34
# Light wells (Levels 2-5): 11 ft wide slots from north face, 56 ft deep,
# dividing the 140 ft depth into thirds.
WELLS=[(-0.40,2.95),(13.63,16.98)]; WY=Y1-17.07
PRONGS=[(X0,WELLS[0][0]),(WELLS[0][1],WELLS[1][0]),(WELLS[1][1],X1)]
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T((X0+X1)/2,(Y0+Y1)/2)  # outward ref = hotel strip centre (anchor is in merged north part)
    # Stage 1 massing: Level 1 rectangular; Levels 2-5 W-plan (south bar +
    # three north prongs); flat roof deck 17.89, parapet to 18.80 (61'8).
    s.walls(X0,X1,Y0,Y1,0,4.47)
    s.walls(X0,X1,Y0,WY,4.47,17.89)                       # south bar
    for a,b in PRONGS: s.walls(a,b,WY,Y1,4.47,17.89)      # north prongs
    s.box(X0,X1,Y0,WY,17.89,18.05,"roof")
    for a,b in PRONGS: s.box(a,b,WY,Y1,17.89,18.05,"roof")
    # Parapet (3 ft) around W outline, simplified as perimeter bands
    s.band(X0,X1,Y0,WY,17.89,18.80,mat="wall",off=0.02)
    for a,b in PRONGS: s.band(a,b,WY,Y1,17.89,18.80,mat="wall",off=0.02)
    # Penthouses: 3 brick mechanical (8x6x11 ft) + elevator/stair penthouse
    for u in (-6.0,8.0,22.0): s.box(u-1.2,u+1.2,Y0+1.2,Y0+3.0,18.05,21.4,"wall")
    s.box(17.5,20.5,-24.0,-20.5,18.05,21.8,"wall")
    if stage<2: return s
    # Stage 2 openings. West facade (X0, north->south): L1 3 storefront bays,
    # L2 8 windows, shaft L3-5 six rows.
    west=((X0,Y1),(X0,Y0)); LW=Y1-Y0
    def wt(v): return (Y1-v)/LW
    # Stage 5: west base/shaft windows enlarged toward photo proportions.
    bw,bh = (5.2,(0.2,3.85)) if stage>=5 else (4.6,(0.25,3.6))
    l2 = (1.35,5.0,7.15) if stage>=5 else (1.15,5.15,7.05)
    shaft = ((1.45,(8.2,10.3),(11.25,13.35),(14.3,16.75)) if stage>=5
             else (1.2,(8.35,10.15),(11.4,13.2),(14.45,16.6)))
    for v in (Y0+3.6,Y0+10.67,Y0+17.7):
        s.win(west,wt(v),bw,bh[0],bh[1])
    for i in range(8):
        s.win(west,(i+0.5)/8,l2[0],l2[1],l2[2])
    for i in range(6):
        v=Y0+(i+0.5)*LW/6
        for h0,h1 in shaft[1:]:
            s.win(west,wt(v),shaft[0],h0,h1)
    # North faces of prongs: regular brick-infill windows, Levels 2-5
    for a,b in PRONGS:
        seg=((a,Y1),(b,Y1)); n=max(2,int((b-a)/3.4))
        for i in range(n):
            for h0 in (5.15,8.35,11.4,14.45):
                s.win(seg,(i+0.5)/n,1.15,h0,h0+1.8)
    if stage<5:  # stage 5 removes the 10 invented north Level-1 windows:
        north=((X0,Y1),(X1,Y1))  # that face abuts the unmodelled remainder
        for i in range(10): s.win(north,(i+0.5)/10,1.3,0.8,3.4)
    # East (back) face: regular columns Levels 1-5 (back photo)
    east=((X1,Y0),(X1,Y1))
    for i in range(6):
        t=(i+0.5)/6
        s.win(east,t,1.3,0.8,3.4)
        for h0 in (5.15,8.35,11.4,14.45): s.win(east,t,1.15,h0,h0+1.8)
    # South face: Masonic Temple abuts the western 100 ft (30.5 m, to
    # x=17.7) to ~53 ft (16.2 m). Stage 5: no windows behind that
    # abutment at any level; south windows only in the eastern ~40 ft
    # beyond it (x 20.5/24.0/27.5), Levels 1-5.
    south=((X1,Y0),(X0,Y0))
    if stage>=5:
        for x in (20.5,24.0,27.5):
            t=(X1-x)/(X1-X0)
            s.win(south,t,1.3,0.8,3.4)
            for h0 in (5.15,8.35,11.4,14.45): s.win(south,t,1.15,h0,h0+1.8)
    else:
        for i in range(8):
            t=(i+0.5)/8
            for h0 in (14.45,): s.win(south,t,1.15,h0,h0+1.8)
            s.win(south,t,1.15,11.4,13.2) if i%2==0 else None
    # Light-well inner faces: sparse regular windows
    for a,b in WELLS:
        for v in (WY+4.0,WY+9.0,WY+14.0):
            for h0 in (8.35,11.4,14.45):
                s.box(a-0.06,a+0.06,v-0.5,v+0.5,h0,h0+1.7,"accent")
                s.box(b-0.06,b+0.06,v-0.5,v+0.5,h0,h0+1.7,"accent")
    if stage<3: return s
    # Stage 3 materials/refinement: cast-stone west base, pilasters, canopy,
    # capital cornice bands, keystone/shield ticks, roof sign, fire escape.
    s.box(X0-0.18,X0+0.02,Y0,Y1,0,7.52,"trim")            # cast-stone base
    # re-cut base openings proud of the stone panel (stage-5 sizes above)
    for v in (Y0+3.6,Y0+10.67,Y0+17.7): s.win(west,wt(v),bw,bh[0],bh[1])
    for i in range(8): s.win(west,(i+0.5)/8,l2[0],l2[1],l2[2])
    for v in (Y0+0.6,Y0+7.1,Y0+14.2,Y0+20.7):             # 4 double pilasters
        for dv in (-0.45,0.45):
            s.box(X0-0.42,X0-0.16,v+dv-0.3,v+dv+0.3,0,4.2,"trim")
    s.box(X0-0.4,X0-0.14,Y0,Y1,4.2,4.47,"trim")           # frieze
    s.box(X0-0.52,X0-0.12,Y0,Y1,7.3,7.62,"trim")          # base cornice
    if stage>=5:
        # Capital is brick: band 1 diamond-pattern lighter brick, band 2
        # corbelled with cast-stone/brick arch ticks, band 3 dentil brick
        # with cast-stone coping only on top. Ticks in dark roof tone are
        # the pattern approximation; trim is natural-grey cast stone.
        s.box(X0-0.34,X0-0.1,Y0,Y1,16.85,17.2,"wall")     # capital band 1
        for i in range(14):                                # diamond ticks
            v=Y0+0.8+i*(LW-1.6)/13
            s.box(X0-0.42,X0-0.3,v-0.16,v+0.16,16.94,17.11,"roof")
        s.box(X0-0.48,X0-0.1,Y0,Y1,17.2,17.55,"wall")     # corbelled band 2
        for i in range(27):                                # arch/pendant ticks
            v=Y0+0.45+i*(LW-0.9)/26
            s.box(X0-0.56,X0-0.44,v-0.13,v+0.13,17.24,17.5,"trim")
        s.box(X0-0.58,X0-0.08,Y0,Y1,17.55,17.82,"wall")   # dentil brick band 3
        for i in range(27):                                # dentil ticks
            v=Y0+0.45+i*(LW-0.9)/26
            s.box(X0-0.66,X0-0.54,v-0.12,v+0.12,17.58,17.79,"roof")
        s.box(X0-0.64,X0-0.06,Y0,Y1,17.82,17.98,"trim")   # cast-stone coping
    else:
        s.box(X0-0.34,X0-0.1,Y0,Y1,16.85,17.2,"trim")     # capital band 1
        s.box(X0-0.48,X0-0.1,Y0,Y1,17.2,17.55,"wall")     # corbelled band 2
        s.box(X0-0.6,X0-0.08,Y0,Y1,17.55,17.95,"trim")    # dentil/coping band 3
    for i in range(6):                                    # shields/keystones
        v=Y0+(i+0.5)*LW/6
        s.box(X0-0.3,X0-0.05,v-0.35,v+0.35,16.45,16.85,"trim")
        for h in ((10.3,13.35) if stage>=5 else (10.15,13.2)):
            s.box(X0-0.28,X0-0.04,v-0.22,v+0.22,h,h+0.4,"trim")
    # Centre canopy over sidewalk + 3 tie rods (stage 5: thin metal canopy)
    cy=Y0+10.67
    if stage>=5:
        s.box(X0-2.2,X0,cy-2.3,cy+2.3,3.62,3.72,"accent")
        s.box(X0-2.28,X0-2.12,cy-2.3,cy+2.3,3.5,3.72,"accent")  # fascia edge
        for dv in (-1.9,0,1.9):
            s.box(X0-2.2,X0-2.12,cy+dv-0.035,cy+dv+0.035,3.72,5.6,"accent")
    else:
        s.box(X0-2.6,X0,cy-2.6,cy+2.6,3.55,3.75,"accent")
        for dv in (-2.2,0,2.2):
            s.box(X0-2.6,X0-2.45,cy+dv-0.05,cy+dv+0.05,3.75,5.4,"accent")
    # HOTEL TOWNSEND roof sign ticks on east parapet (back photo)
    for i in range(13):
        v=Y0+1.5+i*1.55
        s.box(X1-0.15,X1+0.15,v,v+0.95,18.8,19.85,"accent")
    s.box(X1-0.12,X1+0.12,Y0+1.2,Y1-1.2,19.85,20.05,"accent")
    # Fire escape on east face: platforms + rails per upper level
    for h in (4.6,7.65,10.7,13.75):
        s.box(X1,X1+1.0,Y0+8.5,Y0+12.5,h,h+0.12,"accent")
        s.rail(((X1+0.95,Y0+8.5),(X1+0.95,Y0+12.5)),h+0.12,h+1.05,n=7)
    if stage>=5:  # diagonal stair flights between fire-escape platforms
        for h in (4.6,7.65,10.7):
            for i in range(7):
                v=Y0+8.8+i*0.5; z=h+0.3+i*0.42
                s.box(X1+0.15,X1+0.85,v,v+0.42,z,z+0.09,"accent")
        s.box(X1+0.15,X1+0.85,Y0+8.8,Y0+12.2,16.7,16.8,"accent")  # top flight to roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented heights: roof deck 17.89 m, parapet top 18.80 m (61'8); penthouses/sign above.")
if __name__=="__main__":
    # Stage 5 only: candidate.gltf beside this script, copied byte-identical
    # to rounds/stage-5.gltf; earlier rounds not rewritten. Brick texture
    # carries wall colour (no near-white wash); trim = natural-grey cast stone.
    import json, shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big",
                "anchorIsFootprintRingVertexMean":True,
                "anchorInsideModelledStrip":False,
                "modelledStripCentreOffsetFromAnchorM":[8.29,-24.61],
                "placementMustHonourOriginOffset":True,
                "heldReason":"stage-5 judge fix; reassigned Townsend Justice Center footprint too-big (hotel in southern 21.3m strip, anchor in northern remainder outside modelled strip - honour origin offset); strip placement inferred, not independently verified; pending independent re-judge"}))
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":  # natural-grey cast stone, not cream
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.62,0.62,0.60,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
