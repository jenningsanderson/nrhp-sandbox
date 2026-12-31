#!/usr/bin/env python3
"""Kingston Railroad Station (78000018), South Kingstown, Washington County, RI.
Evidence: 1875 Victorian station: small frame structure, seven bays long x three deep (76x30 ft), one-and-a-half-storey gabled with raised flat-roofed central section reading as a tower, ridge not above flanker ridges (photo 1 from west across tracks).
Evidence: Smooth horizontal boarding to eaves, clapboard above; generous frieze + wide overhanging cornice interrupted by tower capping cornice on large curved brackets. Segmental-head windows, heavy dentilled cornices, 2/2 sash; tower upper windows paired.
Evidence: Four symmetrically placed doorways (two east, two west); semi-hexagonal oriel centred at each end between two windows. Shed canopy full length of track (east in text) side on slim square chamfered piers over 15.5ft platform; concave canopies at ends on Stick brackets. Contrasting repaint colours.
Match: Chosen candidate 0 (852d7ad8) score 29.4 dist 26.0m area 324.9m2, Overture name 'Kingston Station and Museum': named identity; rotated rectangle 27.0x12.2m vs documented 23.2x9.1m building — excess width modelled as track-side canopy/platform, building walls inset. Mapillary panorama search 300m: 0 panoramas, no imagery used, no attribution owed. Rejected 42.6m2 neighbour and Kingston Tower 131m.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 38.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="78000018"; NAME="Kingston Railroad Station"; GERS="852d7ad8-899a-433c-9b67-e1781830a14e"
ANG=38.1; EAVE=4.4; TOTAL=7.0
WALL=[0.44, 0.51, 0.55]; ROOF=[0.58, 0.58, 0.56]; ACCENT=[0.14, 0.17, 0.20]; TEXTURE="clapboard"
TRIM=[0.93, 0.90, 0.81, 1]
ANCHOR=(-71.560650525, 41.4840322)
FOOTPRINTS=[
 {'gersId': '852d7ad8-899a-433c-9b67-e1781830a14e', 'version': 3, 'outline': [[-71.5605696, 41.4841506], [-71.5608229, 41.4840005], [-71.5607315, 41.4839138], [-71.5604781, 41.4840639], [-71.5605696, 41.4841506]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006fc8505fe0e351c05dab98a5f8bd44404496bb85e4e351c0b35f77baf3bd444092955f06e3e351c0a38a2ce3f0bd4440f36789dfdee351c04dd64dcef5bd44406fc8505fe0e351c05dab98a5f8bd4440",-71.560650525,41.4840322)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW",off=0.0):
    # Stage-5: panelized wall quads (<=1.6 m) so centroid-sorted renders
    # do not let one large wall triangle occlude openings/features.
    def seg(p,q):
        n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.6)); m=max(1,math.ceil(abs(h1-h0)/1.8))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat,off)
    if "N" in sides: seg((u0,v1),(u1,v1))
    if "S" in sides: seg((u1,v0),(u0,v0))
    if "E" in sides: seg((u1,v0),(u1,v1))
    if "W" in sides: seg((u0,v1),(u0,v0))
def pg(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
    # Panelized gable roof + subdivided gable triangles (same reason).
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
            s.B.roof_quad(mat,(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad(mat,(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            m=max(2,math.ceil((v1-v0)/1.4))
            for i in range(m):
                va=v0+(v1-v0)*i/m; vb=v0+(v1-v0)*(i+1)/m
                ha=ridge-(ridge-eave)*abs(va-vm)/((v1-v0)/2); hb=ridge-(ridge-eave)*abs(vb-vm)/((v1-v0)/2)
                s.B.g.triangle(gable,P(s.T(u,va),eave),P(s.T(u,vb),eave),P(s.T(u,vb),hb))
                s.B.g.triangle(gable,P(s.T(u,va),eave),P(s.T(u,vb),hb),P(s.T(u,va),ha))
    else:
        um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
            s.B.roof_quad(mat,(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad(mat,(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            m=max(2,math.ceil((u1-u0)/1.4))
            for i in range(m):
                ua=u0+(u1-u0)*i/m; ub=u0+(u1-u0)*(i+1)/m
                ha=ridge-(ridge-eave)*abs(ua-um)/((u1-u0)/2); hb=ridge-(ridge-eave)*abs(ub-um)/((u1-u0)/2)
                s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),eave),P(s.T(ub,v),hb))
                s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),hb),P(s.T(ua,v),ha))
def pshed(s,u0,u1,v0,v1,ha,hb,along="v",over=0.25,mat="roof"):
    # Panelized shed roof; along="v": height ha at v0 -> hb at v1;
    # along="u": height ha at u0 -> hb at u1.
    if along=="v":
        n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            aa=a-over if i==0 else a; bb=b+over if i==n-1 else b
            s.B.roof_quad(mat,(s.T(aa,v0-over),ha),(s.T(bb,v0-over),ha),(s.T(bb,v1+over),hb),(s.T(aa,v1+over),hb))
    else:
        n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            aa=a-over if i==0 else a; bb=b+over if i==n-1 else b
            s.B.roof_quad(mat,(s.T(u0-over,bb),ha),(s.T(u0-over,aa),ha),(s.T(u1+over,aa),hb),(s.T(u1+over,bb),hb))
def pbox(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    n=max(1,math.ceil(max(u1-u0,v1-v0)/1.8))
    for i in range(n):
        if (u1-u0)>=(v1-v0): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h0,h1,mat=mat)
        else: s.box(u0,u1,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix round (judge): walls inset to documented 23.2x9.1 m
    # (u -11.6..11.6, v -3.0..6.1) inside the 27.0x12.2 m footprint;
    # excess depth/length is the full-length track-side shed canopy on
    # slim square piers over the platform (-v/east side), concave end
    # canopies, flat central roof at/below flanker ridges, seven-bay
    # rhythm with four symmetric doorways, contrasting trim.
    for (a,b) in [(-11.6,-3.5),(3.5,11.6)]:
        pw(s,a,b,-3.0,6.1,0,4.4); pg(s,a,b,-3.0,6.1,4.4,7.0,axis="u",gable="trim")
    # stage-7: ONE documented flat central roof below the 7.0 m flanker
    # ridges -- single thin capping cornice, no stacked slabs/bracket
    # bands (Section 7: flat-roofed, roofline not above flankers).
    pw(s,-3.5,3.5,-3.0,6.1,0,6.6)
    pw(s,-3.5,3.5,-3.0,6.1,4.4,6.6,mat="trim",sides="NS",off=0.03)
    # stage-9: thin flat slab in two halves, inset from the flanker
    # ridges -- no panelized pbox stripes, no heavy mass crowding
    # them; pale trim cornice line separates it from the walls.
    s.band(-3.62,3.62,-3.12,6.22,6.6,6.70,mat="trim",off=0.0)  # cornice band
    for (va,vb) in ((-2.95,1.55),(1.55,6.05)):
        s.box(-3.45,3.45,va,vb,6.70,6.79,mat="roof")  # flat roof, < ridge
    s.box(1.95,2.45,4.3,4.8,6.79,7.45,mat="accent")     # small chimney, photo 1
    s.box(1.88,2.52,4.23,4.87,7.32,7.45,mat="trim")
    # canopy + platform, full length, on slim square piers
    pbox(s,-12.8,12.8,-6.1,-3.0,0,0.38,mat="trim")
    pbox(s,-12.8,12.8,-6.12,-5.95,0.38,0.55,mat="accent")
    # stage-9: canopy segmented into one panel per bay, gaps at the
    # bay divisions, each panel a single quad with its own trim
    # fascia -- the seven-bay rhythm reads through/under it.
    for (a,b) in ((-12.8,-8.48),(-8.02,-5.18),(-4.72,-1.88),(-1.42,1.42),
                  (1.88,4.72),(5.18,8.02),(8.48,12.8)):
        s.B.roof_quad("roof",(s.T(a,-6.1),3.35),(s.T(b,-6.1),3.35),
                      (s.T(b,-3.0),4.05),(s.T(a,-3.0),4.05))
        s.box(a,b,-6.14,-5.96,3.16,3.37,mat="trim")  # panel fascia
    pbox(s,-12.8,12.8,-5.98,-5.78,3.02,3.32,mat="trim")  # canopy beam
    for u in (-12.4,-9.3,-6.2,-3.1,0.0,3.1,6.2,9.3,12.4):
        s.box(u-0.1,u+0.1,-5.98,-5.78,0.38,3.32,mat="accent")  # square pier
        s.box(u-0.32,u+0.32,-6.02,-5.74,2.9,3.32,mat="trim")   # flared bracket cap
        for sgn in (-1,1):  # Stick/arch spandrel brackets
            s.B.g.triangle("trim",P(s.T(u,-5.88),3.02),P(s.T(u+sgn*1.05,-5.88),3.02),P(s.T(u,-5.88),2.25))
    # concave end canopies on brackets, over the oriels
    for sgn in (-1,1):
        ua,ub=(11.6,13.25) if sgn>0 else (-13.25,-11.6)
        for (va,vb,ha,hb) in [(-2.1,-0.3,3.55,3.95),(-0.3,1.55,3.95,4.1),(1.55,3.4,4.1,3.95),(3.4,5.2,3.95,3.55)]:
            pshed(s,ua,ub,va,vb,ha,hb,along="v",over=0.06)
        # stage-7: token end-canopy bracket posts removed (invented caps)
    s.cyl(-11.6,1.55,1.5,0.55,3.65,seg=6); s.cyl(11.6,1.55,1.5,0.55,3.65,seg=6)
    # seven bays each long side: windows + two symmetric doorways
    for v in (-3.0,6.1):
        for u in (-9.9,-6.6,0.0,6.6,9.9):
            s.win(((u-0.9,v),(u+0.9,v)),0.5,1.28,1.1,3.4,"arch")  # stage-7 wider
        for u in (-3.3,3.3):
            s.win(((u-0.8,v),(u+0.8,v)),0.5,1.15,0.15,3.1,"door")
        for u in (-1.15,1.15):  # paired tower upper windows
            s.win(((u-0.7,v),(u+0.7,v)),0.5,0.9,4.85,6.4,"arch")
    # stage-9: trim pilasters at the bay divisions and proud trim
    # surrounds on the lower openings, so doors/windows read as a
    # regular seven-bay rhythm beneath the segmented canopy.
    for (v,sgn) in ((-3.0,-1),(6.1,1)):
        for u in (-8.25,-4.95,-1.65,1.65,4.95,8.25):
            s.box(u-0.09,u+0.09,v,v+sgn*0.12,0.4,3.95,mat="trim")
        for u in (-9.9,-6.6,0.0,6.6,9.9):
            for du in (-0.72,0.60):
                s.box(u+du,u+du+0.12,v,v+sgn*0.14,1.02,3.48,mat="trim")
            s.box(u-0.72,u+0.72,v,v+sgn*0.14,3.40,3.56,mat="trim")
            s.box(u-0.72,u+0.72,v,v+sgn*0.16,0.94,1.10,mat="trim")
        for u in (-3.3,3.3):
            for du in (-0.68,0.56):
                s.box(u+du,u+du+0.12,v,v+sgn*0.14,0.08,3.18,mat="trim")
            s.box(u-0.68,u+0.68,v,v+sgn*0.14,3.10,3.26,mat="trim")
    # stage-7: shallow segmental dormers as in photo 1, replacing the
    # pointed dormer roofs that read as invented turret caps at the ends.
    for u in (-8.5,8.5):
        for (vf,sgn) in ((-3.0,-1),(6.1,1)):
            s.box(u-0.68,u+0.68,min(vf,vf-sgn*1.35),max(vf,vf-sgn*1.35),4.5,5.68,mat="trim")
            pshed(s,u-0.8,u+0.8,min(vf+sgn*0.12,vf-sgn*1.45),max(vf+sgn*0.12,vf-sgn*1.45),
                  5.66 if sgn<0 else 5.86,5.86 if sgn<0 else 5.66,along="v",over=0.05)
            s.win(((u-0.62,vf),(u+0.62,vf)),0.5,0.92,4.62,5.62,"arch")
    for u,sgn in ((-11.6,-1),(11.6,1)):  # end oriel + flanking windows
        s.win(((u+sgn*1.45,0.75),(u+sgn*1.45,2.35)),0.5,1.0,1.2,3.2,"arch")
        for v in (-1.5,4.6):
            s.win(((u,v-0.8),(u,v+0.8)),0.5,1.0,1.15,3.35,"arch")
    s.band(-11.6,11.6,-3.0,6.1,3.95,4.4,mat="trim",off=0.1)
    s.band(-11.6,11.6,-3.0,6.1,0,0.4,mat="roof",off=0.08)
    for u in (-3.3,3.3): s.steps(((u-0.8,6.1),(u+0.8,6.1)),0.5,w=1.9,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/total 7.0m from documented storeys/form and nomination photos; Overture height 3.823753833770752.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: near-white wall texture + explicit wall/trim colours so
    # documented white/shingle/contrasting colours read in renders too.
    r=write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,r)
if __name__=="__main__":
    main()
