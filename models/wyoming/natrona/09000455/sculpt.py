#!/usr/bin/env python3
"""Odd Fellows Building, 136 S. Wolcott St., Casper (09000455).
Evidence read/seen: NPS nomination Section 7 (cached Text PDF, exterior
photos embedded pp.21/23 viewed: east facade with north entrance pylon,
south alley + west rear walls) + cached Wikimedia SE view. 1952
three-story Post-WWII Commercial mixed-use building, documented 90 ft
wide (N-S) x 140 ft deep (E-W), west side of S. Wolcott just off Second
St., alley on south, one-story commercial neighbour on north, immediately
north of the previous Odd Fellows building. Steel frame/concrete floors;
finely honed limestone + gold/tan Roman brick facade and south return
bays, red common brick side/rear walls, unarticulated parapet concealing
roof, elevator shaft rising above parapet at north. East facade: Kawneer
aluminum/glass angled storefronts over limestone kickplates, aluminum
canopy on tie rods, horizontal brick bands between limestone piers,
industrial steel sash (hopper below awning sash) on floors 2-3, applied
'ODD FELLOW BUILDING' letters between floors, projecting sign. North
entrance bay is a limestone pylon: recessed paired aluminum doors under
transom, inset display windows, two-story limestone pier, spandrel with
three-link symbol, 'Casper Lodge No. 22' lettering, limestone to parapet
top. South alley wall: service doors/narrow windows at ground, four large
tripartite ballroom windows above, fire escape west of facade return.
West rear: small 2nd-floor kitchen windows, larger 3rd-floor windows.
Match scrutiny: wyoming-matches.json named candidate d8516e3a v1 is
146 m from the NRHP point and 3728 m2 because the OSM outline merges
this building with the block to its north; its southern sub-rectangle
measures 42.8x27.3 m = 140.5x89.5 ft, exactly the documented
140x90 ft, with east edge on S. Wolcott, south edge on the alley, and
the NRHP point falling north of Second St. (point error, not building
error). Identity firm by name + address/form convergence; only the
southern documented block is sculpted, northern merged mass excluded.
footprintProblem too-big. Origin = full footprint ring vertex-mean
(never NRHP point); local coords are metres E/N of that anchor, so the
sculpted block sits at x -15.5..27.4, y -38.9..-11.6. No arguments;
writes candidate.gltf + rounds/stage-N beside itself. No generic
generator, no photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[
 {'gersId': 'd8516e3a-2a9d-42ca-90cb-2d22e9acd9e9', 'version': 1, 'outline': [[-106.3242111, 42.8494148], [-106.3244422, 42.8494145], [-106.3244415, 42.849168], [-106.3239173, 42.8491688], [-106.3239196, 42.8499952], [-106.324439, 42.8499944], [-106.3244376, 42.8495011], [-106.3242113, 42.8495015], [-106.3242111, 42.8494148]]},
]
import base64, json, math, struct, sys
from pathlib import Path
REF="09000455"; NAME="Odd Fellows Building"
GERS="d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9"
ANG=0; EAVE=12.2; TOTAL=14.0
WALL=[0.70,0.56,0.38,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.17,0.20,0.24,1]
TEXTURE="brick"
ANCHOR=(-106.3242525,42.8495198)
WKB="0103000000010000000900000003e0e9dfbf945ac0835ec99fb96c45404e9c37a9c3945ac0c51f459db96c4540c6fd47a6c3945ac0a5677a89b16c4540f486a00fbb945ac04c643090b16c454023224619bb945ac0e5e088a4cc6c454001a3cb9bc3945ac03ee4d29dcc6c4540ef65ec95c3945ac04035b973bc6c4540989fc0e0bf945ac094331477bc6c454003e0e9dfbf945ac0835ec99fb96c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented southern block of the merged outline (see docstring).
X0,X1,Y0,Y1=-15.49,27.35,-38.89,-11.61
EAST=((X1,Y0),(X1,Y1)); WEST=((X0,Y1),(X0,Y0))
SOUTH=((X0,Y0),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1))
PYLON_Y=-17.4     # limestone entrance pylon occupies north facade bay

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(6,0)
    # Stage 1 massing: 3-story block, flat roof behind parapet, pylon bay,
    # elevator shaft above parapet near NE corner.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,EAVE,mat="wall")
    s.box(X0+0.3,X1-0.3,Y0+0.3,Y1-0.3,EAVE-0.25,EAVE+0.05,"roof")
    s.box(X1-0.25,X1+0.28,PYLON_Y,Y1,0,EAVE,"trim")        # limestone pylon
    s.box(19.5,24.0,-16.2,-12.4,EAVE,14.0,"wall")          # elevator shaft
    s.box(19.35,24.15,-16.35,-12.25,13.82,14.0,"trim")     # clay-tile coping
    if stage<2: return s
    # Stage 2 openings/features. East facade upper windows: six bays south
    # of pylon, floors 2 and 3 (industrial sash, photo-counted).
    bay_y=[-35.6,-32.3,-29.0,-25.7,-22.4,-19.4]
    for y in bay_y:
        for h0,h1 in ((5.1,7.3),(8.7,10.9)):
            s.win(((X1,y-1.05),(X1,y+1.05)),0.5,2.0,h0,h1,"rect")
            if fix:  # steel-sash subdivision: hopper rail + verticals
                s.box(X1+0.02,X1+0.15,y-1.0,y+1.0,h0+0.72,h0+0.82,"trim")
                for dy in (-0.34,0.34):
                    s.box(X1+0.02,X1+0.15,y+dy-0.04,y+dy+0.04,h0,h1,"trim")
    for y in (-15.9,-13.5):                                # pylon windows
        for h0,h1 in ((5.1,7.3),(8.7,10.9)):
            s.win(((X1+0.28,y-0.55),(X1+0.28,y+0.55)),0.5,1.0,h0,h1,"rect")
    # Ground storefronts: glazed angled bays + limestone piers + canopy.
    if fix:
        # Kawneer bays angled to the building line (recessed V glazing
        # between piers), transom bar across each angled pair.
        for y in (-36.2,-31.8,-27.4,-23.0,-19.6):
            s.seg((X1,y-1.9),(X1-0.65,y),0.45,3.75,"accent",0.03)
            s.seg((X1-0.65,y),(X1,y+1.9),0.45,3.75,"accent",0.03)
            s.seg((X1,y-1.9),(X1-0.65,y),2.88,2.98,"trim",0.06)
            s.seg((X1-0.65,y),(X1,y+1.9),2.88,2.98,"trim",0.06)
            s.box(X1-0.72,X1-0.55,y-0.06,y+0.06,0.45,3.75,"trim")
    else:
        for y in (-36.2,-31.8,-27.4,-23.0,-19.6):
            s.win(((X1,y-1.9),(X1,y+1.9)),0.5,3.6,0.45,3.75,"rect")
    for y in (-38.3,-34.0,-29.6,-25.2,-21.2,-17.9):
        s.box(X1-0.05,X1+0.30,y-0.42,y+0.42,0,4.05,"trim")
    s.box(X1,X1+1.35,Y0+0.6,PYLON_Y-0.3,3.88,4.04,"trim")  # aluminum canopy
    if fix:  # canopy tie rods up to the facade at each pier
        for y in (-38.3,-34.0,-29.6,-25.2,-21.2,-17.9):
            s.B.roof_quad("accent",(s.T(X1,y-0.03),5.0),(s.T(X1,y+0.03),5.0),
                          (s.T(X1+1.35,y+0.03),4.04),(s.T(X1+1.35,y-0.03),4.04))
    # Pylon entrance: recessed paired doors, transom, display windows.
    s.win(((X1+0.28,-15.55),(X1+0.28,-13.85)),0.5,1.65,0.05,2.7,"door")
    s.win(((X1+0.28,-15.55),(X1+0.28,-13.85)),0.5,1.65,2.7,3.25,"rect")
    s.win(((X1+0.28,-17.15),(X1+0.28,-16.15)),0.5,0.9,0.5,3.1,"rect")
    s.win(((X1+0.28,-13.25),(X1+0.28,-12.25)),0.5,0.9,0.5,3.1,"rect")
    if fix:
        # Three-link spandrel: three ring discs between transom and
        # second-floor pylon windows.
        for t in (0.34,0.5,0.66):
            s.win(((X1+0.28,-16.6),(X1+0.28,-13.0)),t,0.62,3.82,4.44,"disc")
    # South alley wall: four large ballroom windows, ground doors/windows,
    # fire escape west of the facade return (near east end).
    for x in (-9.0,-1.5,6.0,13.5):
        s.win(((x-1.5,Y0),(x+1.5,Y0)),0.5,2.9,5.6,10.2,"rect")
        if fix:  # tripartite subdivision
            for dx in (-0.5,0.5):
                s.box(x+dx-0.05,x+dx+0.05,Y0-0.15,Y0,5.6,10.2,"trim")
            s.box(x-1.45,x+1.45,Y0-0.15,Y0,8.55,8.68,"trim")
    if fix:
        # Alley ground floor in red brick (material split in _finish);
        # east end is the limestone/Roman-brick return with storefronts.
        for x in (-12.0,-5.0,2.5,10.0):
            s.win(((x-0.55,Y0),(x+0.55,Y0)),0.5,1.0,0.9,2.6,"rect")
        for x in (-8.5,6.5):
            s.win(((x-0.55,Y0),(x+0.55,Y0)),0.5,1.05,0.05,2.5,"door")
        for x in (22.7,25.7):  # return storefront glazing + upper bays
            s.win(((x-1.1,Y0),(x+1.1,Y0)),0.5,2.0,0.45,3.75,"rect")
            for h0,h1 in ((5.1,7.3),(8.7,10.9)):
                s.win(((x-1.05,Y0),(x+1.05,Y0)),0.5,2.0,h0,h1,"rect")
                s.box(x-1.0,x+1.0,Y0-0.15,Y0-0.02,h0+0.72,h0+0.82,"trim")
        # Fire escape west of the return, decks + stair flight + rails.
        for h in (4.6,8.2):
            s.box(16.8,20.4,Y0-1.05,Y0,h,h+0.14,"accent")
            s.rail(((16.8,Y0-1.0),(20.4,Y0-1.0)),h+0.14,h+1.05,n=7)
        for i in range(9):  # treads deck1 -> deck2, ascending eastward
            x=17.0+i*0.40; h=4.85+i*0.40
            s.box(x,x+0.42,Y0-1.0,Y0-0.15,h,h+0.08,"accent")
        s.B.roof_quad("accent",(s.T(16.9,Y0-1.02),4.75),(s.T(20.5,Y0-1.02),8.35),
                      (s.T(20.5,Y0-1.02),8.55),(s.T(16.9,Y0-1.02),4.95))
        for x in (20.15,20.35):  # ground ladder rails to deck 1
            s.box(x,x+0.07,Y0-0.95,Y0-0.88,0,4.6,"accent")
        for i in range(8):
            s.box(20.15,20.42,Y0-0.95,Y0-0.88,0.5+i*0.55,0.57+i*0.55,"accent")
    else:
        for x in (-12.0,-5.0,2.5,10.0,17.0):
            s.win(((x-0.55,Y0),(x+0.55,Y0)),0.5,1.0,0.9,2.6,"rect")
        for x in (-8.5,6.5,21.0):
            s.win(((x-0.55,Y0),(x+0.55,Y0)),0.5,1.05,0.05,2.5,"door")
        for h in (4.6,8.2):
            s.box(22.6,26.2,Y0-1.05,Y0,h,h+0.14,"accent")      # fire-escape decks
            s.rail(((22.6,Y0-1.0),(26.2,Y0-1.0)),h+0.14,h+1.05,n=7)
    # West rear: small kitchen windows floor 2, larger floor 3, rear door.
    for y in (-34.0,-29.0,-24.0,-19.0):
        s.win(((X0,y+0.6),(X0,y-0.6)),0.5,1.1,5.5,7.1,"rect")
        s.win(((X0,y+0.75),(X0,y-0.75)),0.5,1.4,8.8,10.8,"rect")
    s.win(WEST,0.5,1.1,0.05,2.5,"door")
    # North wall (red brick, no limestone return): sparse windows.
    for x in (-8.0,2.0,12.0):
        s.win(((x+0.7,Y1),(x-0.7,Y1)),0.5,1.3,5.4,7.2,"rect")
        s.win(((x+0.7,Y1),(x-0.7,Y1)),0.5,1.3,8.9,10.8,"rect")
    if stage<3: return s
    # Stage 3 materials/refinement: brick spandrel bands, limestone piers
    # between facade windows, sign band, kickplates, painted alley base.
    for h0,h1 in ((4.05,5.1),(7.3,8.7),(10.9,12.2)):
        s.box(X1-0.04,X1+0.16,Y0,PYLON_Y,h0,h1,"wall")     # brick bands
    for y in (-37.25,-33.95,-30.65,-27.35,-24.05,-20.9,-17.9):
        s.box(X1-0.02,X1+0.20,y-0.55,y+0.55,4.05,12.2,"trim")  # limestone piers
    s.box(X1+0.16,X1+0.34,-34.5,-20.5,7.75,8.25,"trim")    # sign-letter band
    if fix:
        # Dark incised ticks on the sign band -- not claimed as lettering.
        y=-33.9
        while y<-21.0:
            s.box(X1+0.34,X1+0.42,y,y+0.42,7.88,8.12,"accent"); y+=0.78
        # Limestone/Roman-brick return along south wall, east ~6.5 m
        # (storefront depth + two facade bays): piers, bands, kickplate.
        for h0,h1 in ((4.05,5.1),(7.3,8.7),(10.9,12.2)):
            s.box(20.9,X1,Y0-0.16,Y0,h0,h1,"wall")
        for x in (21.3,24.2,26.95):
            s.box(x-0.42,x+0.42,Y0-0.20,Y0,0,12.2,"trim")
        s.box(20.9,X1,Y0-0.18,Y0,0,0.45,"trim")            # return kickplate
    s.box(X1-0.02,X1+0.18,Y0,PYLON_Y,0,0.45,"trim")        # limestone kickplate
    if not fix:
        s.box(X0,X1,Y0-0.10,Y0,0,3.1,"trim")                   # painted alley base
        s.box(X0-0.10,X0,Y0,Y1,0,3.1,"trim")                   # painted rear base
    s.box(X1+0.28,X1+0.46,PYLON_Y,Y1,11.95,12.2,"trim")    # pylon parapet cap
    s.box(X1+0.9,X1+1.15,-21.3,-20.9,5.6,8.6,"accent")     # projecting sign
    return s

def _finish(path):
    """Stage-5 material split by triangle centroid (glTF x=east,y=h,
    z=-north): wall on south alley (west of the x>=20.9 return), north
    and west walls -> red common brick; east facade + south return stay
    gold/tan Roman brick (wall slot)."""
    d=json.loads(Path(path).read_text())
    buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
    def acc_data(ai):
        a=d["accessors"][ai]; v=d["bufferViews"][a["bufferView"]]
        fmt={5126:"f",5123:"H",5125:"I"}[a["componentType"]]
        n=a["count"]*{"SCALAR":1,"VEC2":2,"VEC3":3}[a["type"]]
        return list(struct.unpack_from(f"<{n}{fmt}",buf,v.get("byteOffset",0)))
    def add_indices(idxs):
        while len(buf)%4: buf.append(0)
        off=len(buf); buf.extend(struct.pack(f"<{len(idxs)}I",*idxs))
        d["bufferViews"].append({"buffer":0,"byteOffset":off,"byteLength":len(idxs)*4,"target":34963})
        d["accessors"].append({"bufferView":len(d["bufferViews"])-1,"componentType":5125,
                               "count":len(idxs),"type":"SCALAR"})
        return len(d["accessors"])-1
    def is_common(x,y,z):
        return (z>38.5 and x<20.9) or z<12.0 or x<-15.1
    names={m["name"]:i for i,m in enumerate(d["materials"])}
    d["materials"].append({"name":"common-brick","doubleSided":True,"pbrMetallicRoughness":
        {"baseColorFactor":[0.55,0.26,0.20,1],"roughnessFactor":0.92,"metallicFactor":0}})
    new_i=len(d["materials"])-1
    for prim in list(d["meshes"][0]["primitives"]):
        if prim["material"]!=names["wall"]: continue
        pos=acc_data(prim["attributes"]["POSITION"]); idx=acc_data(prim["indices"])
        keep=[]; move=[]
        for i in range(0,len(idx),3):
            tri=idx[i:i+3]
            cx=sum(pos[t*3] for t in tri)/3; cy=sum(pos[t*3+1] for t in tri)/3
            cz=sum(pos[t*3+2] for t in tri)/3
            (move if is_common(cx,cy,cz) else keep).extend(tri)
        if not move: continue
        if not keep:
            prim["material"]=new_i; continue
        prim["indices"]=add_indices(keep)
        np=dict(prim); np["indices"]=add_indices(move); np["material"]=new_i
        d["meshes"][0]["primitives"].append(np)
    d["buffers"][0]["byteLength"]=len(buf)
    d["buffers"][0]["uri"]="data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()
    Path(path).write_text(json.dumps(d,separators=(",",":")))

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "3-story parapet height photo-estimated 12.2 m, elevator shaft 14.0 m; documented 90x140 ft block is southern sub-rectangle of merged 3728 m2 outline (too-big).")
if __name__=="__main__":
    import shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"held-stage5-fix","footprintProblem":"too-big",
                "heldReason":"stage-5 fix awaiting re-judge (judge stage3 mean 3.20 HELD); merged footprint too-big, documented southern block only, anchor ring vertex-mean unverified"}))
    _finish(HERE/"candidate.gltf")
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
