#!/usr/bin/env python3
"""Buffalo Bill Boyhood Home, 720 Sheridan Ave., Cody (75001906).
Evidence read/seen: NPS nomination Section 7 + Photos (1971 photo, view
directly west: east front, centre door, 2 windows up / 2 down, white picket
fence, Buffalo Bill Historical Center out of view to the right/north),
fetched cache-first to shared Wyoming NPS cache 2026-12-30. 1841 Isaac Cody
house from LeClaire, Iowa: two-story frame, two rooms up/down, rectangular
about 25 ft long x 18 ft wide x 20 ft high at gable peak, newly shingled
roof, blue paint trimmed in white (nomination), lean-to kitchen not moved.
Match: top candidate 3788933c (score 20.2, 19.8 m, 1186 m2) is the Buffalo
Bill Center complex mass, not the 42 m2 house; no separate house footprint
exists in the local Overture extract (searched overture-wy-00039.json bbox
around 720 Sheridan) because the house was moved in 2004 into the Center's
Cashman Greever Garden inside the complex grounds (Center of the West).
footprintProblem: too-big (single value). Model is the documented
7.6 x 5.5 x 6.1 m house placed in the eastern/southern garden side of the
merged footprint, front east per 1971 photo; exact garden inset inferred.
Anchor = merged footprint ring vertex-mean, never the NRHP point.
No arguments; writes candidate.gltf (=stage 3) + rounds/stage-1..3.gltf.
No generic generator, no photo textures, no Mapillary. PENDING-JUDGE (stage 3); stage 5 fix below, pending-rejudge."""
FOOTPRINTS=[
 {'gersId': '3788933c-9db5-4bff-8f87-6ae787db8426', 'version': 2, 'outline': [[-109.0745931, 44.5197685], [-109.0746484, 44.5197694], [-109.074657, 44.5194885], [-109.0745408, 44.5194867], [-109.0745413, 44.5194706], [-109.0744539, 44.5194693], [-109.0744548, 44.5194391], [-109.0742972, 44.5194367], [-109.0742964, 44.5194622], [-109.0742694, 44.5194618], [-109.0742643, 44.5196273], [-109.0741718, 44.5196258], [-109.0741709, 44.5196547], [-109.0740814, 44.5196533], [-109.0740801, 44.5196948], [-109.0741793, 44.5196963], [-109.0741782, 44.5197351], [-109.0743219, 44.5197374], [-109.074321, 44.5197672], [-109.0744339, 44.5197689], [-109.0744348, 44.5197402], [-109.0744944, 44.5197411], [-109.0744935, 44.5197696], [-109.0745273, 44.5197701], [-109.0745251, 44.5198437], [-109.0745907, 44.5198447], [-109.0745931, 44.5197685]]},
]
import math, sys
from pathlib import Path
REF="75001906"; NAME="Buffalo Bill Boyhood Home"
GERS="3788933c-9db5-4bff-8f87-6ae787db8426"
ANG=0; EAVE=4.6; TOTAL=6.1
WALL=[0.30,0.42,0.55,1]; ROOF=[0.36,0.33,0.30,1]; ACCENT=[0.14,0.16,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-109.0743854,44.5196509)
WKB="0103000000010000001b00000077402322c6445bc0d87e32c687424640b82c150ac7445bc0143bbfcd87424640b85a272ec7445bc0f51263997e424640ee8dc646c5445bc07e9a498a7e424640e36cdf48c5445bc0e31d3b037e424640d1634adac3445bc0546353f87d424640efc110dec3445bc0c061fdfa7c424640cd0b0b49c1445bc0cc6bdbe67c424640790db045c1445bc00d41c4bc7d424640fd0571d4c0445bc0ba4269b97d424640a9f00cbfc0445bc0edcdb9258342464045d2133bbf445bc0349424198342464027744d37bf445bc039db920b844246407b8fe9bfbd445bc01661d4ff8342464034b275babd445bc05df3f45b8542464092e2885abf445bc0152d8a6885424640e0c4eb55bf445bc0a98a04ae864246401a78a4b0c1445bc008c14fc186424640fc19deacc1445bc049c44abb87424640ae8d6786c3445bc02c7d8dc987424640cceb2d8ac3445bc050b5ccd8864246400def2884c4445bc08b7159e086424640ef906280c4445bc03dba6ccf87424640300a270ec5445bc026789ed387424640cbceec04c5445bc00d44053d8a4246407d451218c6445bc0ddbf68458a42464077402322c6445bc0d87e32c687424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented house 25x18 ft inside merged Center footprint; long axis N-S,
# east front (1971 photo view west). Local u east / v north about anchor.
X0,X1,Y0,Y1=11.2,16.7,-2.8,4.8
def build_legacy(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: two-story frame block, steep shingled gable, chimneys
    s.walls(X0,X1,Y0,Y1,0,EAVE)
    s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis="v",over=0.35)
    s.chimney((X0+X1)/2,Y0+0.9,5.2,6.7,w=0.55,mat="accent")
    s.chimney((X0+X1)/2,Y1-0.9,5.2,6.7,w=0.55,mat="accent")
    if stage<2: return s
    # Stage 2 openings: east front centre door, 2 up / 2 down (photo)
    east=((X1,Y0),(X1,Y1)); west=((X0,Y1),(X0,Y0))
    north=((X1,Y1),(X0,Y1)); south=((X0,Y0),(X1,Y0))
    s.win(east,0.5,1.0,0.25,2.35,"door")
    for t in (0.22,0.78):
        s.win(east,t,0.95,0.95,2.45); s.win(east,t,0.95,3.05,4.35)
        s.win(west,t,0.95,0.95,2.45); s.win(west,t,0.95,3.05,4.35)
    # Gable ends: one window each floor (inferred, undocumented)
    for seg in (north,south):
        s.win(seg,0.5,0.85,0.95,2.35); s.win(seg,0.5,0.8,3.1,4.3)
    s.steps(((X1+0.1,Y0),(X1+0.1,Y1)),0.5,w=1.6,top=0.25,n=2)
    # White picket fence east yard (photo/nomination), gate at door axis
    fy0,fy1=Y0-1.6,Y1+1.6
    for i in range(34):
        v=fy0+(fy1-fy0)*i/33
        if abs(v-1.0)<0.75: continue
        s.box(X1+2.55,X1+2.67,v-0.055,v+0.055,0,1.05,"trim")
    s.box(X1+2.57,X1+2.65,fy0,0.2,0.78,0.9,"trim")
    s.box(X1+2.57,X1+2.65,1.8,fy1,0.78,0.9,"trim")
    if stage<3: return s
    # Stage 3 materials: white corner boards, eave/foundation bands, sills
    s.band(X0,X1,Y0,Y1,4.32,4.6,mat="trim",off=0.1)
    s.band(X0,X1,Y0,Y1,0,0.35,mat="trim",off=0.07)
    for x in (X0,X1):
        for y in (Y0,Y1):
            s.box(x-0.11,x+0.11,y-0.11,y+0.11,0.35,4.32,"trim")
    for t in (0.22,0.78):
        v=Y0+(Y1-Y0)*t
        for z in (0.82,2.92):
            s.box(X1,X1+0.16,v-0.62,v+0.62,z,z+0.13,"trim")
            s.box(X1,X1+0.14,v-0.62,v+0.62,z+1.63,z+1.76,"trim")
    s.box(X1,X1+0.18,0.28,1.72,2.35,2.52,"trim")  # door head trim
    return s
# ---- Stage 5 fix round (2026-12-30, pending-rejudge) ----
# Judge stage 3: 3.40 HELD, footprintProblem too-big. Placement pin
# attempted: Buffalo Bill Center of the West boyhood-home page
# (centerofthewest.org/explore/buffalo-bill/research/boyhood-home/)
# confirms Cashman Greever Garden, just outside the Buffalo Bill
# Museum, moved there 2004, but gives no garden plan or coordinates;
# no separate house footprint in overture-wy-00039 extract. Placement
# therefore stays provisional/flagged (too-big, held) -- not pinned on
# a weak aggregator GPS or the stale pre-move coordinate. Fixes:
# blue lightened, chimneys masonry tone (roof material) with trim caps
# + dark flues, invented west/gable fenestration de-emphasised (west
# one centred window per floor, gable ends one small attic window,
# lower gable windows dropped). Sign not modelled: current form
# undocumented.
WALL5=[0.50,0.64,0.78,1]; ROOF5=[0.40,0.36,0.32,1]; ACCENT5=[0.16,0.18,0.22,1]
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.walls(X0,X1,Y0,Y1,0,EAVE)
    s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis="v",over=0.35)
    for v in (Y0+0.9,Y1-0.9):  # masonry chimneys + caps + flues
        u=(X0+X1)/2
        s.box(u-0.30,u+0.30,v-0.30,v+0.30,5.0,6.55,"roof")
        s.box(u-0.40,u+0.40,v-0.40,v+0.40,6.55,6.70,"trim")
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,6.70,6.85,"accent")
    east=((X1,Y0),(X1,Y1)); west=((X0,Y1),(X0,Y0))
    north=((X1,Y1),(X0,Y1)); south=((X0,Y0),(X1,Y0))
    s.win(east,0.5,1.0,0.25,2.35,"door")          # photo east front
    for t in (0.22,0.78):
        s.win(east,t,0.95,0.95,2.45); s.win(east,t,0.95,3.05,4.35)
    s.win(west,0.5,0.85,1.05,2.35)                # west: de-emphasised
    s.win(west,0.5,0.85,3.15,4.30)
    for seg in (north,south):                     # gable attic only
        s.win(seg,0.5,0.70,3.35,4.35)
    s.steps(((X1+0.1,Y0),(X1+0.1,Y1)),0.5,w=1.6,top=0.25,n=2)
    fy0,fy1=Y0-1.6,Y1+1.6                          # picket fence (photo)
    for i in range(34):
        v=fy0+(fy1-fy0)*i/33
        if abs(v-1.0)<0.75: continue
        s.box(X1+2.55,X1+2.67,v-0.055,v+0.055,0,1.05,"trim")
    s.box(X1+2.57,X1+2.65,fy0,0.2,0.78,0.9,"trim")
    s.box(X1+2.57,X1+2.65,1.8,fy1,0.78,0.9,"trim")
    s.band(X0,X1,Y0,Y1,4.32,4.6,mat="trim",off=0.1)
    s.band(X0,X1,Y0,Y1,0,0.35,mat="trim",off=0.07)
    for x in (X0,X1):
        for y in (Y0,Y1):
            s.box(x-0.11,x+0.11,y-0.11,y+0.11,0.35,4.32,"trim")
    for t in (0.22,0.78):
        v=Y0+(Y1-Y0)*t
        for z in (0.82,2.92):
            s.box(X1,X1+0.16,v-0.62,v+0.62,z,z+0.13,"trim")
            s.box(X1,X1+0.14,v-0.62,v+0.62,z+1.63,z+1.76,"trim")
    s.box(X1,X1+0.18,0.28,1.72,2.35,2.52,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 25x18 ft, 20 ft (6.1 m) to gable peak; eave 4.6 m photo-estimated; blue paint, white trim (nomination); merged Center footprint too-big, house modelled at documented size in garden side.")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE,TOTAL,"Stage 5: documented 25x18 ft, 20 ft (6.1 m) to gable peak; eave 4.6 m; lightened blue, white trim; merged Center footprint too-big, garden placement provisional (see README).")
def build(stage=5):
    """Stage-parameterized: stages 1-3 legacy (unchanged), stage 5 fix."""
    return build5() if stage>=5 else build_legacy(stage)
if __name__=="__main__":
    # No-arg: writes rounds/stage-5.gltf + candidate.gltf == stage 5.
    # Stages 1-3 files are NOT rewritten (unchanged).
    import hashlib, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE/"rounds","stage-5",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big",
                "status":"pending-rejudge","heldReason":"pending-rejudge after stage-5 fix; house merged into Buffalo Bill Center footprint (Greever Garden 2004), placement provisional -- no citable garden plan/coords found, not pinned"}))
    import json as _json
    _p=HERE/'rounds'/'stage-5.gltf'; _d=_json.loads(_p.read_text())
    for _m in _d['materials']:
        if _m['name']=='trim': _m['pbrMetallicRoughness']['baseColorFactor']=[0.96,0.95,0.92,1]
    _p.write_text(_json.dumps(_d,separators=(',',':')))
    shutil.copyfile(HERE/"rounds"/"stage-5.gltf",HERE/"candidate.gltf")
    print("candidate==stage5",
          hashlib.sha256((HERE/"candidate.gltf").read_bytes()).hexdigest() ==
          hashlib.sha256((HERE/"rounds"/"stage-5.gltf").read_bytes()).hexdigest())
