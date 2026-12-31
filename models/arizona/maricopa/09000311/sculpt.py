#!/usr/bin/env python3
"""McCullough-Price House (09000311), 300 S. Chandler Village Dr., Chandler.
Evidence: 1938 Pueblo Revival one-story stuccoed brick, L plan ~77x125ft, 3308sqft, flat roof tapered parapets, raised central pavilion ~14ft with lower N/S projections ~11.5ft, offset entry with diamond-window door and cast-concrete/desert-stone surround with hieroglyph panel, paired steel casements with zigzag cast lintels, ornamental vigas along facade, rear bedroom ell, north service wing/garage recessed 25ft, small tapered chimney on south wall of bedroom wing. Text read with figures; Photos PDF not digitized.
MATCH: score37.8 dist2.2m area424m2 bbox23.4x38.9m matches documented 77x125ft (23.5x38.1m) L plan; margin 12.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000311"; NAME='McCullough-Price House'; GERS="c8a71b7c-10bd-4320-b1ba-cbf7da6dd08b"
ANG=0; EAVE=4.3; TOTAL=4.8
WALL=[0.85, 0.78, 0.64, 1]; ROOF=[0.62, 0.55, 0.46, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.90251009,33.29787342)
FOOTPRINTS=[{'gersId': 'c8a71b7c-10bd-4320-b1ba-cbf7da6dd08b', 'version': 1, 'outline': [[-111.9023936, 33.2977563], [-111.9024018, 33.2979326], [-111.902417, 33.2979321], [-111.9024183, 33.2979599], [-111.9024675, 33.2979584], [-111.9024704, 33.298023], [-111.902445, 33.2980238], [-111.9024479, 33.2980882], [-111.9025642, 33.2980845], [-111.9025614, 33.29802], [-111.9025359, 33.2980208], [-111.9025315, 33.2979233], [-111.9024916, 33.2979245], [-111.9024894, 33.2978749], [-111.9024921, 33.2978748], [-111.9024885, 33.2977965], [-111.902522, 33.2977954], [-111.9025223, 33.2978033], [-111.9025559, 33.2978022], [-111.9025556, 33.2977955], [-111.9025967, 33.2977942], [-111.9025981, 33.2978228], [-111.9026456, 33.2978212], [-111.9026425, 33.2977562], [-111.9026009, 33.2977576], [-111.9025999, 33.2977364], [-111.9024714, 33.2977406], [-111.902472, 33.2977538], [-111.9023936, 33.2977563]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001d000000a90716d1c0f95bc0c856e1e01ca6404080b67af3c0f95bc0c5b4caa722a64040af963b33c1f95bc0dcf698a322a64040f673af38c1f95bc07d02cd8c23a64040fc8c0b07c2f95bc0c4c8378023a64040ea663513c2f95bc0583a1f9e25a64040145caca8c1f95bc0ff36d5a425a640400236d6b4c1f95bc069290fc127a640409662a29cc3f95bc0e67805a227a6404072e8e390c3f95bc0e7c6f48425a64040d27def25c3f95bc08ec3aa8b25a6404007077b13c3f95bc0b31bc75922a640408bba206cc2f95bc0ad16d86322a64040257fe662c2f95bc04ee6c4c320a640407f99396ec2f95bc0ba26eec220a640400821205fc2f95bc07f2e1a321ea64040ea7aa2ebc2f95bc01af3df281ea64040499ae4ecc2f95bc00812256b1ea64040f553d279c3f95bc0a3d6ea611ea6404096349078c3f95bc0afb2b6291ea6404090fef224c4f95bc020f8ce1e1ea64040a23bd22ac4f95bc06700b90e1fa6404036f80cf2c4f95bc01a074d011fa64040b35e0ce5c4f95bc033970ae01ca64040c5b59036c4f95bc05611c9eb1ca64040ddf75e32c4f95bc0156af2391ca64040d2246717c2f95bc080d82d5d1ca640409163eb19c2f95bc03fa1e8cb1ca64040a90716d1c0f95bc0c856e1e01ca64040",-111.90251009,33.29787342)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized (~1.7m) walls on this modelled range only
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),
                  (a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def capflat(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def flat(s,u0,u1,v0,v1,h,par=0.45):
    pw(s,u0,u1,v0,v1,h,h+par); capflat(s,u0+0.3,u1-0.3,v0+0.3,v1-0.3,h+0.1)
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat='trim',off=0.05)
def gable(s,u0,u1,v0,v1,eave,ridge,axis='u',over=0.35):
    # panelized gable slopes (~1.7m along ridge), wall gable ends
    if axis=='u':
        vm=(v0+v1)/2; n=max(1,round((u1-u0)/1.7))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle('wall',P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,round((v1-v0)/1.7))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            s.B.g.triangle('wall',P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(s,u0,u1,v0,v1,eave,ridge,inset,over=0.35):
    s.roof_hip(u0,u1,v0,v1,eave,ridge,inset,over=over)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def col(s,u,v,h0,h1,r=0.12): s.column(u,v,h0,h1,r,mat='trim')
def dorm(s,u,v,face,h_base): s.dormer(u,v,face,h_base,w=1.3,h=1.25,depth=1.5)
def prismp(s,pts,h0,h1,mat='wall',cap=None):
    for i in range(len(pts)):
        a=pts[i]; b=pts[(i+1)%len(pts)]
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for k in range(n):
            s.seg((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n),
                  (a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n),h0,h1,mat)
    if cap:
        cu=sum(p[0] for p in pts)/len(pts); cv=sum(p[1] for p in pts)/len(pts)
        for i in range(len(pts)):
            a=pts[i]; b=pts[(i+1)%len(pts)]
            n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
            for k in range(n):
                p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
                q=(a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n)
                s.B.g.triangle(cap,P(s.T(cu,cv),h1),P(s.T(*p),h1),P(s.T(*q),h1))
def wing(s,cx,cy,dx,dy,length,width,h0,h1=None,mat='wall'):
    if h1 is None: h1=h0; h0=0
    px,py=-dy,dx; ex,ey=cx+dx*length,cy+dy*length; w=width/2
    pts=[(cx-px*w,cy-py*w),(ex-px*w,ey-py*w),(ex+px*w,ey+py*w),(cx+px*w,cy+py*w)]
    prismp(s,pts,h0,h1,mat,cap='trim' if mat=='wall' else None)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,2)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-13,11,-15,-6,0,3.5); flat(s,-13,11,-15,-6,3.5,0.5)
    pw(s,2,11,-6,7,0,4.3); flat(s,2,11,-6,7,4.3,0.5)
    pw(s,2,10,7,12,0,3.5); flat(s,2,10,7,12,3.5,0.45)
    pw(s,-2,4,6,17,0,3.5); flat(s,-2,4,6,17,3.5,0.45)
    pw(s,-5,6,17,24,0,3.4); flat(s,-5,6,17,24,3.4,0.45)
    # Stage 2: openings/features on modelled wall planes
    wa(s,6,-15,'x',1.15,0.15,2.7,'door')
    for x in (-10,-6,-2,1,9.5): wa(s,x,-15,'x',1.5,1.1,2.7)
    for y in (-3,1,5): wa(s,11,y,'y',1.5,1.2,3.0)
    for y in (-12,-9): wa(s,-13,y,'y',1.3,1.1,2.6)
    for x in (-3,0,3): wa(s,x,24,'x',2.2,0.3,2.6,'door')
    wa(s,1,6,'x',1.3,1.1,2.7); wa(s,-2,11,'y',1.3,1.1,2.7)
    # Stage 3: materials/refinement (candidate judged)
    s.box(4.9,7.1,-15.35,-14.95,0,3.6,mat='trim')
    wa(s,6,-15.4,'x',0.6,2.9,3.5,'disc')
    for x in range(-12,11,2): s.box(x-0.11,x+0.11,-15.55,-14.9,3.05,3.3,mat='trim')
    for y in range(-5,7,2): s.box(10.9,11.55,y-0.11,y+0.11,3.8,4.05,mat='trim')
    s.chimney(-6,-8.5,3.0,4.8,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.3m/total 4.8m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
