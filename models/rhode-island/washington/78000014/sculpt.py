#!/usr/bin/env python3
"""Baptist Church in Exeter (78000014), Exeter, Washington County, RI.
Evidence: 1838 Chestnut Hill Baptist Church: rectangular white wood-frame end-gable Greek Revival meetinghouse facing south, small square ridge-mounted belfry above single front entrance (photo 1).
Evidence: Pedimented facade fronted by screen of four projecting panel-fronted pilaster-like piers; double-door entrance surmounted by Greek-key fretwork panel; facade flush horizontal siding, sides/rear clapboard.
Evidence: Side walls: large square-head double-sash windows (three 12/12 each side) with black solid shutters bearing white crosses; plain windowless rear with raking cornices/cornice returns. Belfry anthemion cresting replaced after 1938. Mid-1950s one-storey clapboard Sunday school/parish house at back extending east, flank-gable with end-gable east wing.
Match: Chosen candidate 0 (4e93ad94) score 90.0 point-in-footprint dist 0 area 189.3m2, sole candidate: south church block 9.5x10.6m + wider north parish block in one merged footprint; church modelled at full height, parish lower. Identity certain, footprint merged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="78000014"; NAME="Baptist Church in Exeter"; GERS="4e93ad94-a539-4174-9637-4b7eea450244"
ANG=0; EAVE=4.6; TOTAL=9.7
WALL=[0.97, 0.96, 0.93]; ROOF=[0.25, 0.24, 0.23]; ACCENT=[0.08, 0.08, 0.09]; TEXTURE="clapboard"
TRIM=[0.98, 0.97, 0.94, 1]
ANCHOR=(-71.70960625000001, 41.577022625)
FOOTPRINTS=[
 {'gersId': '4e93ad94-a539-4174-9637-4b7eea450244', 'version': 4, 'outline': [[-71.7095473, 41.5769357], [-71.7095473, 41.5770317], [-71.7095259, 41.5770317], [-71.7095259, 41.5770914], [-71.7096898, 41.5770914], [-71.7096898, 41.5770317], [-71.709662, 41.5770317], [-71.709662, 41.5769357], [-71.7095473, 41.5769357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c41d143969ed51c08bb26d07d9c94440c41d143969ed51c0ad20bc2cdcc944408f0a52df68ed51c0ad20bc2cdcc944408f0a52df68ed51c0c4e68821dec944408253c48e6bed51c0c4e68821dec944408253c48e6bed51c0ad20bc2cdcc94440b14d2a1a6bed51c0ad20bc2cdcc94440b14d2a1a6bed51c08bb26d07d9c94440c41d143969ed51c08bb26d07d9c94440",-71.70960625000001,41.577022625)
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
    # stage-5 fix round (judge): small square ridge belfry, three equal
    # side windows with cross shutters, white flush front / clapboard
    # sides, Greek-key panel, parish house + east wing separated/lower.
    # stage-7: main roof lowered toward photo 1 (ridge 7.8->7.35)
    pw(s,-4.6,4.9,-9.6,1.0,0,4.6); pg(s,-4.6,4.9,-9.6,1.0,4.6,7.35,axis="v")
    pw(s,-4.6,4.9,-9.6,1.0,0,4.6,mat="trim",sides="S",off=0.03)  # flush front
    pw(s,-7.0,2.5,1.0,7.6,0,3.0); pg(s,-7.0,2.5,1.0,7.6,3.0,4.7,axis="u")
    pw(s,2.5,6.7,1.0,7.6,0,2.8); pg(s,2.5,6.7,1.0,7.6,2.8,4.4,axis="v")
    s.band(-7.0,2.5,1.0,7.6,2.72,3.02,mat="trim",off=0.08)
    s.band(2.5,6.7,1.0,7.6,2.52,2.82,mat="trim",off=0.08)
    # belfry: 1.7 m square on the ridge above the front entrance
    pw(s,-0.95,0.95,-9.0,-7.1,6.3,7.55)
    s.box(-1.1,1.1,-9.15,-6.95,7.55,7.78,mat="trim")
    pw(s,-0.95,0.95,-9.0,-7.1,7.78,9.0)
    s.win(((-0.55,-9.0),(0.55,-9.0)),0.5,0.8,7.95,8.9,"rect","accent")
    s.win(((-0.55,-7.1),(0.55,-7.1)),0.5,0.8,7.95,8.9,"rect","accent")
    for x in (-0.95,0.95): s.win(((x,-8.65),(x,-7.45)),0.5,0.8,7.95,8.9,"rect","accent")
    for x in (-1.02,0.88):
        for y in (-9.07,-7.17): s.box(x,x+0.14,y,y+0.14,7.78,9.0,mat="trim")
    s.box(-1.12,1.12,-9.17,-6.93,9.0,9.22,mat="roof")
    for x in (-0.8,-0.4,0.0,0.4,0.8):  # anthemion crest teeth, front+back
        s.box(x-0.09,x+0.09,-9.02,-8.86,9.22,9.5,mat="trim")
        s.box(x-0.09,x+0.09,-7.24,-7.08,9.22,9.5,mat="trim")
    # front: double door, Greek-key panel, four pilaster piers
    s.win(((-0.9,-9.6),(0.9,-9.6)),0.5,1.6,0.15,2.9,"door")
    for x in (-4.35,-1.75,1.75,4.35): s.box(x-0.32,x+0.32,-9.95,-9.55,0,4.6,mat="trim")
    s.box(-1.38,1.38,-9.84,-9.56,2.98,3.88,mat="accent")  # stage-7: larger Greek-key panel
    for x in (-0.9,-0.54,-0.18,0.18,0.54,0.9):  # Greek-key meander blocks
        s.box(x-0.11,x+0.11,-9.86,-9.78,3.42,3.64,mat="trim")
        s.box(x-0.11,x+0.11,-9.86,-9.78,3.14,3.30,mat="trim")
    # three equal 12/12 windows per side, black shutters, white crosses
    # stage-9: sash and shutters no longer merge into one dark unit.
    # Pale glazing cells (wall material) sit proud of a white backing,
    # so the gaps between the 3x4 cells of each sash read as the white
    # muntin grid; a white casing frames the sash, then a clear strip
    # of wall separates it from each black shutter. Shutters are four
    # stacked panels (short diagonals, no X) bearing a narrow white
    # PLUS whose arms stop short of the shutter edges.
    for y in (-6.8,-3.8,-0.8):
        for (xw,sgn) in ((4.9,1),(-4.6,-1)):
            def bx(d0,d1,v0,v1,h0,h1,mat,xw=xw,sgn=sgn):
                s.box(xw+sgn*d0,xw+sgn*d1,v0,v1,h0,h1,mat=mat)
            bx(0,0.10,y-0.74,y+0.74,1.36,4.14,"trim")  # white casing/backing
            for (h0,h1) in ((1.48,2.66),(2.84,4.02)):  # two 12-pane sash
                for r in range(4):
                    for c in range(3):
                        bx(0.10,0.17,y-0.62+c*0.42,y-0.26+c*0.42,
                           h0+r*(h1-h0)/4+0.025,h0+(r+1)*(h1-h0)/4-0.025,"wall")
            bx(0.10,0.21,y-0.68,y+0.68,2.66,2.84,"trim")  # meeting rail
            for sgnv in (-1,1):  # shutters, inner edge 0.88 from centre
                yc=y+sgnv*1.14
                for r in range(4):  # stacked black panels
                    bx(0,0.12,yc-0.26,yc+0.26,1.45+r*0.65,2.10+r*0.65,"accent")
                bx(0.12,0.24,yc-0.09,yc+0.09,1.62,3.88,"trim")  # plus: upright
                bx(0.12,0.24,yc-0.20,yc+0.20,2.66,2.84,"trim")  # plus: crossbar
    for x in (-5.4,-2.7,0.0): s.win(((x-0.8,7.6),(x+0.8,7.6)),0.5,1.0,0.9,2.5)
    for y in (2.8,5.6):
        s.win(((6.7,y-0.8),(6.7,y+0.8)),0.5,1.0,0.9,2.5)
        s.win(((-7.0,y+0.8),(-7.0,y-0.8)),0.5,1.0,0.9,2.5)
    s.win(((3.8,7.6),(5.4,7.6)),0.5,1.0,0.9,2.4)
    s.band(-4.6,4.9,-9.6,1.0,4.25,4.6,mat="trim",off=0.09)
    s.band(-4.6,4.9,-9.6,1.0,0,0.45,mat="roof",off=0.08)
    s.steps(((-0.9,-9.6),(0.9,-9.6)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 9.7m from documented storeys/form and nomination photos; Overture height 3.632652997970581.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
