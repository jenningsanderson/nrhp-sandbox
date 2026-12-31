#!/usr/bin/env python3
"""Newport Artillery Company Armory (72000029), Newport, Newport County, RI.
Evidence: Nomination: 1835 Alexander MacGregor, random ashlar native stone, 'modest gable... simple, but relatively heavy, temple form. He rusticated the corners and the main doorway. A long lintel over the double, panelled doors reads 1741 Artillery Company'; 'narrow lot... with 28 feet of frontage; structure originally no more than 50 feet deep. In 1873 addition to rear, increasing east-west bays from four to eight'; between Second Congregational Church right and Robert Stevens house left; 1906 gable raised for second story, 'five windows across the upper facade', granite belt course along sides, iron bars front windows, iron shutters side windows; 'large, relief-carved wooden eagle applied to the gable or tympanum in 1860... set against a red-painted wooden semicircular background. Two triangular panels with embedded cannonballs flank the eagle'. Photo 1 east gable front confirms eagle, 5 barred windows, double doors, rusticated quoins. Eagle modelled as light relief disc/wing blocks on dark semicircle (red noted, palette-limited).
Match: REASSIGNED from pool, provisional: top point-in candidate d1907ab0 (score 90.0, area 530m2, named JPT Film & Events Center) REJECTED - that is the adjacent Clarke Street Meeting House (71000020, 15 Clarke St, same candidate/point); chosen 4d2dd75a v3 named 'Artillery Company of Newport Military Museum', area 329m2, 36x12m, ~54m south, long east-west hall form matching 8 east-west bays. Model inset to documented 28ft (8.5m) frontage within wider footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: eagle relief (spread wings, body, head, tail fan) on RED semicircular ground (accent = signature red) flanked by triangular cannonball panels; frontage inset to documented 28 ft (8.53 m); quoins toned, iron bars/shutters added, lintel lettering not modelled. No GERS/footprint/anchor change.
Stage-5 judge fix: eagle relief (spread wings, body, head, tail fan) on RED semicircular ground (accent = signature red) flanked by triangular cannonball panels; frontage inset to documented 28 ft (8.53 m); quoins toned, iron bars/shutters added, lintel lettering not modelled. No GERS/footprint/anchor change.
Stage-5 judge fix: eagle relief (spread wings, body, head, tail fan) on RED semicircular ground (accent = signature red) flanked by triangular cannonball panels; frontage inset to documented 28 ft (8.53 m); quoins toned, iron bars/shutters added, lintel lettering not modelled. No GERS/footprint/anchor change.
Stage-9: eagle enlarged to facade scale on a 5.2m red semicircle over a stone (not dark-roof) tympanum with reduced roof overhang so nothing obscures it; solid swept wings with two thin red feather grooves each, larger head/beak, shield breast, wide tail fan; cannonball panels enlarged with pale borders and bigger proud balls. No GERS/footprint/anchor change.
Stage-10: eagle rebuilt as a relief-carved silhouette -- raised wings of overlapping tapered feather blades with red grooves over a covert mass, tapered body/shield, turned head with hooked beak and eye, talons, grooved tail fan, dark shadow silhouette behind the pale carving on the red semicircle; cannonball panels kept. No GERS/footprint/anchor change.
Stage-7: eagle rebuilt from convex relief pieces (raised spread wings with feather grooves, tapered body, disc head + beak, grooved tail fan) on an enlarged red semicircle -- legible eagle, not star shards; cannonball panels enlarged with bigger balls. Frontage is the documented 28ft (8.54m) across the gable (v extent); axis-aligned bbox width is inflated by the 30m depth at -5deg rotation, documented in README. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000029"; NAME="Newport Artillery Company Armory"; GERS="4d2dd75a-0379-499e-ad8e-0a1ce3499fd0"
ANG=-5; EAVE=7.6; TOTAL=10.6
WALL=[0.54,0.48,0.42]; ROOF=[0.28,0.28,0.30]; ACCENT=[0.62,0.16,0.12]; TRIM=[0.74,0.68,0.60]; TEXTURE="stone"
ANCHOR=(-71.31379795, 41.48909905)
FOOTPRINTS=[
 {'gersId': '4d2dd75a-0379-499e-ad8e-0a1ce3499fd0', 'version': 3, 'outline': [[-71.3135807, 41.4891272], [-71.3140058, 41.4891539], [-71.3140152, 41.4890709], [-71.3135901, 41.4890442], [-71.3135807, 41.4891272]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000009cac8b411d451c0c2ca57b89bbe44404770c8ab18d451c0fd9a51989cbe44409a9c35d318d451c0707610e099be44405cf635dc11d451c035a6160099be444009cac8b411d451c0c2ca57b89bbe4440",-71.31379795,41.48909905)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    import math as _m
    def mansard(u0,u1,v0,v1,h0,h1,inset,mat="roof",flare=0.0):
        # decked/angular mansard: steep panelized slopes to a flat deck (not a hip)
        prof=[(h0,-flare),(h0+0.55*(h1-h0),inset*0.42),(h1,inset)] if flare else [(h0,0.0),(h1,inset)]
        for (ha,ia),(hb,ib) in zip(prof,prof[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                p,q=A[k],A[(k+1)%4]; r,t=B[(k+1)%4],B[k]
                n=max(1,int(_m.hypot(q[0]-p[0],q[1]-p[1])/1.1))
                for i in range(n):
                    f0,f1=i/n,(i+1)/n
                    s.B.roof_quad(mat,(s.T(p[0]+(q[0]-p[0])*f0,p[1]+(q[1]-p[1])*f0),ha),
                        (s.T(p[0]+(q[0]-p[0])*f1,p[1]+(q[1]-p[1])*f1),ha),
                        (s.T(r[0]+(t[0]-r[0])*(1-f1),r[1]+(t[1]-r[1])*(1-f1)),hb),
                        (s.T(r[0]+(t[0]-r[0])*(1-f0),r[1]+(t[1]-r[1])*(1-f0)),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.09,h1,mat=mat)  # flat deck
    def polyface(seg,t,width,outline,mat,off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,width,outline,mat,off)

    def dormer2(u,v,face,hb,w=1.3,h=1.6,depth=1.4,mat="roof"):
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*depth
            s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),hb,hb+h,sides="EW"+("S" if face=="S" else "N"))
            s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),hb+h,hb+h+w*0.55,axis="v",over=0.12)
            seg=((u-w/2,v),(u+w/2,v))
        else:
            sgn=1 if face=="W" else -1; u1=u+sgn*depth
            s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,hb,hb+h,sides="NS"+("W" if face=="W" else "E"))
            s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,hb+h,hb+h+w*0.55,axis="u",over=0.12)
            seg=((u,v-w/2),(u,v+w/2))
        s.win(seg,0.5,w*0.62,hb+0.25,hb+h-0.15,mat=mat)
    def door2(seg,t,w,h0,h1,mat="roof"):
        polyface(seg,t,w+0.2,[(-.5,h0-0.04),(.5,h0-0.04),(.5,h1+0.08),(-.5,h1+0.08)],"trim",off=0.07)
        polyface(seg,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off=0.11)
        polyface(seg,t,0.08,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",off=0.14)

    # stage-7: eagle from CONVEX relief pieces (no fan-triangulated concave
    # outline = no star shards) on enlarged red semicircle; frontage 8.54m
    # = documented 28ft across gable; bbox width is rotation-inflated.
    s.walls(-14,16,-4.27,4.27,0,7.6); s.roof_gable(-14,16,-4.27,4.27,7.6,10.6,axis="u",over=0.08)
    polyface(((16,-4.27),(16,4.27)),0.5,8.54,[(-0.5,7.6),(0.5,7.6),(0,10.6)],"wall",off=0.08)
    door2(((16,-4.27),(16,4.27)),0.5,2.0,0.15,3.1)
    s.box(15.92,16.16,-1.7,1.7,3.25,3.68,mat="trim")  # rusticated lintel, lettering not modelled
    for v in (-3.2,-1.15,0,1.15,3.2):
        s.win(((16,-4.27),(16,4.27)),(v+4.27)/8.54,0.95,4.6,7.0,mat="roof")
        for dv in (-0.28,0,0.28): s.box(16.09,16.17,v+dv-0.035,v+dv+0.035,4.6,7.0,mat="roof")
    # red semicircular background, enlarged (4.4m wide)
    semi=[(-0.5,7.70)]+[(0.5*_m.cos(_m.pi*i/20),7.70+2.38*_m.sin(_m.pi*i/20)) for i in range(1,20)]+[(0.5,7.70)]
    polyface(((16,-4.27),(16,4.27)),0.5,5.2,semi,"accent",off=0.25)
    # Stage-10 eagle: relief-carved silhouette, not stepped bars. Raised
    # wings sweep up-out as overlapping tapered feather blades over a
    # covert mass; tapered body + shield, turned head with hooked beak,
    # talons and a grooved tail fan. Every piece is a convex extruded
    # relief prism (front fan + side walls) proud of the red semicircle,
    # with a dark shadow silhouette behind so the pale carving reads at
    # facade scale. Coordinates are (v, z) metres on the gable face.
    def _pt(u,v,z):
        x,y=s.T(u,v); return [x,z,-y]
    def relief(pts,mat,u_front,u_back=16.58):
        F=[_pt(u_front,v,z) for v,z in pts]; B=[_pt(u_back,v,z) for v,z in pts]
        for i in range(1,len(pts)-1):
            s.B.g.triangle(mat,F[0],F[i],F[i+1])
        for i in range(len(pts)):
            j=(i+1)%len(pts)
            s.B.g.quad(mat,B[i],B[j],F[j],F[i])
    def shadow(pts):
        relief([(v*1.055,8.92+(z-8.92)*1.055) for v,z in pts],"roof",16.72)
    def blade(sgn,root,tip,w_root,w_tip,mat="trim",u_front=16.92):
        # tapered feather blade root->tip, widths across the blade
        dx,dz=tip[0]-root[0],tip[1]-root[1]; L=_m.hypot(dx,dz)
        px,pz=-dz/L,dx/L
        pts=[(sgn*(root[0]+px*w_root),root[1]+pz*w_root),
             (sgn*(tip[0]+px*w_tip),tip[1]+pz*w_tip),
             (sgn*(tip[0]-px*w_tip),tip[1]-pz*w_tip),
             (sgn*(root[0]-px*w_root),root[1]-pz*w_root)]
        if sgn<0: pts=pts[::-1]
        return pts
    # wings: covert mass + four primary feather blades fanning up-out,
    # red grooves between blades, dark shadow behind the whole wing
    for sgn in (-1,1):
        covert=[(sgn*0.20,9.58),(sgn*0.95,10.02),(sgn*1.80,10.06),
                (sgn*2.05,9.70),(sgn*1.25,9.02),(sgn*0.40,8.88)]
        if sgn<0: covert=covert[::-1]
        shadow(covert); relief(covert,"trim",16.86)
        tips=[(2.34,10.00),(2.50,9.60),(2.42,9.16),(2.14,8.76)]
        for k,tip in enumerate(tips):
            pts=blade(sgn,(0.50,8.94),tip,0.30,0.10)
            shadow(pts); relief(pts,"trim",16.92)
        for k in range(3):  # feather grooves between primaries
            a=tips[k]; b=tips[k+1]
            mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
            pts=blade(sgn,(1.15,9.18),mid,0.026,0.026)
            relief(pts,"accent",16.96,16.90)
    # tail fan behind body, grooved into feathers
    tail=[(-0.34,8.34),(0.34,8.34),(0.92,7.74),(-0.92,7.74)]
    shadow(tail); relief(tail,"trim",16.92)
    for dv in (-0.48,-0.16,0.16,0.48):
        relief([(dv*0.35-0.028,8.30),(dv*0.35+0.028,8.30),
                (dv*1.15+0.028,7.78),(dv*1.15-0.028,7.78)],"accent",16.96,16.90)
    # legs + talons gripping either side of the tail
    for sgn in (-1,1):
        leg=[(sgn*0.28,8.40),(sgn*0.48,8.40),(sgn*0.62,8.08),(sgn*0.44,8.04)]
        if sgn<0: leg=leg[::-1]
        relief(leg,"trim",16.90)
        for k,ang in enumerate((-0.55,0.0,0.55)):  # three hooked toes
            cx,cz=sgn*0.60,8.06
            tip=(cx+sgn*0.26*_m.cos(ang),cz-0.18+0.14*_m.sin(ang))
            pts=[(cx-0.055,cz+0.07),(cx+0.055,cz+0.07),tip]
            relief(pts,"roof",16.96,16.88)
    # tapered body, shield breast with chief + stripes
    body=[(-0.48,9.44),(0.48,9.44),(0.38,8.30),(0.0,8.04),(-0.38,8.30)]
    shadow(body); relief(body,"trim",17.00)
    shield=[(-0.29,9.30),(0.29,9.30),(0.23,8.62),(0.0,8.44),(-0.23,8.62)]
    relief(shield,"accent",17.08,16.98)
    relief([(-0.30,9.30),(0.30,9.30),(0.28,9.08),(-0.28,9.08)],"trim",17.12,17.06)
    for dv in (-0.15,0.0,0.15):
        relief([(dv-0.045,9.06),(dv+0.045,9.06),(dv+0.035,8.58),(dv-0.035,8.58)],
               "trim",17.12,17.06)
    # neck ruff: scalloped feathers under the head
    for k in range(5):
        a=_m.pi*(0.15+0.175*k)
        cx,cz=0.10+0.42*_m.cos(a),9.48-0.30*_m.sin(a)
        relief([(cx-0.11,cz+0.10),(cx+0.11,cz+0.10),(cx,cz-0.14)],"trim",17.02,16.92)
    # head turned to viewer's right: cranium, hooked beak, dark eye
    head=[(0.02,9.52),(0.10,9.84),(0.38,10.00),(0.68,9.94),(0.80,9.70),
          (0.62,9.46),(0.30,9.38)]
    shadow(head); relief(head,"trim",17.10)
    beak=[(0.66,9.90),(1.14,9.76),(1.02,9.56),(1.10,9.40),(0.82,9.48),(0.66,9.62)]
    relief(beak,"accent",17.14,17.04)
    eye=[(0.52+0.055*_m.cos(2*_m.pi*i/10),9.78+0.055*_m.sin(2*_m.pi*i/10))
         for i in range(10)]
    relief(eye,"roof",17.16,17.10)
    for sgn in (-1,1):  # triangular cannonball panels flanking, bordered
        vc=sgn*3.35
        polyface(((16,-4.27),(16,4.27)),(vc+4.27)/8.54,1.95,[(-0.5,7.74),(0.5,7.74),(0,9.28)],"trim",off=0.22)
        polyface(((16,-4.27),(16,4.27)),(vc+4.27)/8.54,1.72,[(-0.5,7.82),(0.5,7.82),(0,9.16)],"accent",off=0.30)
        for dv,zz in ((-0.46,8.14),(0,8.14),(0.46,8.14),(-0.23,8.52),(0.23,8.52),(0,8.88)):
            polyface(((16,-4.27),(16,4.27)),(vc+dv+4.27)/8.54,0.36,[(0.5*_m.cos(2*_m.pi*i/14),zz+0.18*_m.sin(2*_m.pi*i/14)) for i in range(14)],"roof",off=0.42)  # cannonball, proud of panel
    for i in range(8):
        u=-12.25+i*3.75
        for seg,t in ((((-14,4.27),(16,4.27)),(u+14)/30),(((16,-4.27),(-14,-4.27)),(16-u)/30)):
            s.win(seg,t,1.15,1.3,3.6,mat="roof"); s.win(seg,t,1.15,4.8,7.0,mat="roof")
        for vv in (-4.38,4.38):
            s.box(u-0.95,u-0.62,vv-0.05,vv+0.05,1.3,3.6,mat="roof")
            s.box(u+0.62,u+0.95,vv-0.05,vv+0.05,1.3,3.6,mat="roof")
    s.win(((-14,4.27),(-14,-4.27)),0.5,1.3,1.3,3.6,mat="roof")
    s.band(-14,16,-4.27,4.27,4.15,4.45,mat="trim",off=0.14)
    s.band(-14,16,-4.27,4.27,7.35,7.65,mat="trim",off=0.16)
    for v in (-4.27,4.27):
        for i in range(8):
            if i%2==0: s.box(15.78,16.14,v-0.30,v+0.30,i*0.95,i*0.95+0.55,mat="trim")
    s.box(15.84,16.20,-1.32,-1.04,0,3.3,mat="trim"); s.box(15.84,16.20,1.04,1.32,0,3.3,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, ridge 10.6m, 28ft frontage; accent=red eagle ground, roof slot=glazing/shutters.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=10,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; dd=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in dd["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(dd,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
