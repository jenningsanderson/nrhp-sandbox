#!/usr/bin/env python3
"""Chandler High School (07000836), 350 N. Arizona Ave., Chandler.
Evidence: Old Main (1921-22) + 1939 gym; modelled principal Old Main only. Two-story stuccoed brick Classical Revival, E-shaped, originally ~150x300ft extended to ~425ft by 1960 Science Wing, central hipped pavilion with six Ionic columns/portico and terra-cotta frieze, auditorium gable west of centre with buttresses and tall windows, N/S classroom wings with pilasters/frieze panels, corridors set back, red clay tile roofs, light tan walls with tan/white/salmon trim, 8-light casements. Text Section 7 read; Photos PDF not digitized (1p placeholder), figures in text.
MATCH: score 90 point-in but footprint 11907m2 is merged campus (Old Main+gym+academic/arts buildings); modelled documented Old Main block offset to east/Arizona Ave side within merged footprint, shrunk to documented 46x130m. identity_held merged-footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000836"; NAME='Chandler High School'; GERS="228e67e1-6ab1-449e-90b4-d06d16e3190d"
ANG=0; EAVE=8.5; TOTAL=13.0
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.58, 0.3, 0.22, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.84238084,33.30885535)
FOOTPRINTS=[{'gersId': '228e67e1-6ab1-449e-90b4-d06d16e3190d', 'version': 2, 'outline': [[-111.8430965, 33.3095877], [-111.8430963, 33.3095688], [-111.8432326, 33.3095674], [-111.8432292, 33.3093301], [-111.8430885, 33.3093315], [-111.8430868, 33.3092087], [-111.8430013, 33.3092096], [-111.843001, 33.3091919], [-111.8429505, 33.3091925], [-111.8429481, 33.3090375], [-111.8429061, 33.309038], [-111.8429054, 33.3089915], [-111.8425115, 33.3089958], [-111.8425078, 33.3087589], [-111.8429091, 33.3087545], [-111.8429085, 33.3087163], [-111.8429518, 33.3087158], [-111.8429502, 33.308602], [-111.8429971, 33.3086015], [-111.8429967, 33.3085694], [-111.843086, 33.3085685], [-111.8430808, 33.3081943], [-111.8428631, 33.3081964], [-111.8428624, 33.3081454], [-111.8425034, 33.308148], [-111.842488, 33.3081325], [-111.8424676, 33.3081217], [-111.8424442, 33.3081167], [-111.842421, 33.3081178], [-111.8423993, 33.3081246], [-111.842381, 33.3081365], [-111.8423677, 33.3081524], [-111.8423611, 33.3081691], [-111.8423601, 33.3081867], [-111.8423648, 33.3082038], [-111.8423748, 33.3082192], [-111.8423876, 33.3082305], [-111.8424032, 33.308239], [-111.8424076, 33.308751], [-111.8424555, 33.3087508], [-111.8424562, 33.3088551], [-111.8423828, 33.3088554], [-111.8423823, 33.3087793], [-111.8422983, 33.3087798], [-111.8422984, 33.3087937], [-111.8421044, 33.3087948], [-111.8421041, 33.3087627], [-111.842095, 33.3087628], [-111.8420943, 33.3086898], [-111.8420728, 33.30869], [-111.8420717, 33.3085795], [-111.8421779, 33.3085787], [-111.8421788, 33.3086646], [-111.842268, 33.3086639], [-111.8422659, 33.3084571], [-111.8421751, 33.3084577], [-111.8421753, 33.3084792], [-111.8419854, 33.3084806], [-111.8419853, 33.3084636], [-111.8418977, 33.3084642], [-111.8419, 33.3086852], [-111.841978, 33.3086847], [-111.8419787, 33.3087525], [-111.8418996, 33.3087531], [-111.8419001, 33.3087955], [-111.8418871, 33.3087956], [-111.8418888, 33.3089687], [-111.8419071, 33.3089686], [-111.8419074, 33.3090019], [-111.8419941, 33.3090013], [-111.8419949, 33.3090822], [-111.8419151, 33.3090827], [-111.8419172, 33.3093016], [-111.8419362, 33.3093014], [-111.8419372, 33.3094044], [-111.841879, 33.3094048], [-111.8418813, 33.3096266], [-111.8423016, 33.3096236], [-111.8422993, 33.3094019], [-111.8420294, 33.3094038], [-111.8420281, 33.3092768], [-111.8421894, 33.3092756], [-111.8421896, 33.3092981], [-111.8422808, 33.3092974], [-111.8422786, 33.3090882], [-111.8421885, 33.3090889], [-111.8421889, 33.309134], [-111.8421294, 33.3091344], [-111.8421298, 33.3091699], [-111.8420842, 33.3091702], [-111.8420831, 33.3090751], [-111.8421076, 33.3090749], [-111.8421063, 33.308965], [-111.8423044, 33.3089634], [-111.8423045, 33.3089757], [-111.8423864, 33.308975], [-111.8423855, 33.3089011], [-111.8424488, 33.3089006], [-111.8424504, 33.3090346], [-111.8424105, 33.309035], [-111.8424162, 33.3094872], [-111.8424312, 33.309487], [-111.8424327, 33.3095938], [-111.8430965, 33.3095877]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000068000000d0b7054bf5f55bc0375fdb91a0a740403bf82e4af5f55bc055ee4ff39fa74040f2fadd85f7f55bc0317491e79fa7404010429b77f7f55bc08e95f32098a740408ec87729f5f55bc0b20fb22c98a740401d6c5622f5f55bc0c011932694a74040127fb9bbf3f55bc0fccd1f2e94a74040b35f77baf3f55bc01458a59993a740406669a7e6f2f55bc091d5ad9e93a740406c6e96dcf2f55bc06ade718a8ea7404054466d2cf2f55bc0529ca38e8ea74040cca77d29f2f55bc0f99e91088da7404040c05ab5ebf55bc0f9cca32c8da74040ffe7d5a5ebf55bc0aaec606985a740400d800239f2f55bc015ff774485a740404e417e36f2f55bc0fe1e060484a74040ad461becf2f55bc01661d4ff83a74040074a65e5f2f55bc077bd344580a74040ddc71baaf3f55bc08fff024180a74040b3486ea8f3f55bc0efc5bc337fa74040ca6dfb1ef5f55bc0b309302c7fa74040acf82b09f5f55bc024a82be972a7404055601278f1f55bc05a5fc9fa72a74040ccc12275f1f55bc0d8b4f74e71a7404034716193ebf55bc0f629c76471a7404070d1c952ebf55bc0d82ac1e270a74040237c39fdeaf55bc00e58288870a740401ded139beaf55bc0fcec365e70a74040ac1dc539eaf55bc06128716770a7404017ebc0dee9f55bc0ea0b7ca070a740406571ff91e9f55bc01a1a4f0471a740403bad365ae9f55bc08a17b08971a740400cfb873ee9f55bc0a211c71572a74040233d563ae9f55bc0f5c76aa972a740404dd30c4ee9f55bc060c0dc3873a740405f3efe77e9f55bc0e9ff0bba73a740409423aeade9f55bc09b90d61874a74040ee821cefe9f55bc0062d246074a74040b8f99001eaf55bc0bccd1b2785a74040763579caeaf55bc0924e6e2585a74040ffd368cdeaf55bc0f6d95c9088a74040a02d8c99e9f55bc0b418e19288a74040ac4e7397e9f55bc04497811486a740407dfe2037e8f55bc02d55b31886a74040485e8c37e8f55bc0fd5a4d8d86a740405574da09e5f55bc06296879686a74040f6549808e5f55bc0c25c418985a7404002486de2e4f55bc0561c188a85a7404079a97ddfe4f55bc0edcdb92583a7404079365085e4f55bc0164d672783a74040c718b380e4f55bc0a75b76887fa740407e7a223ee6f55bc0005fc0817fa740409cd8e841e6f55bc06a37555282a74040e99d0ab8e7f55bc058fa754c82a740404ec23bafe7f55bc0085cb2857ba740405b006432e6f55bc085d9ba8a7ba74040efbf3a33e6f55bc085bf153f7ca74040682dbb16e3f55bc0a939d44a7ca740409ecd4f16e3f55bc0d30039bc7ba74040f804e4a6e1f55bc0507e41c17ba7404027a089b0e1f55bc02e6123ff82a74040e57cb1f7e2f55bc046a3f1fa82a740406e1ba1fae2f55bc07407b13385a74040fe20dcaee1f55bc0f184b93885a74040f2fff4b0e1f55bc074d3669c86a74040275b6e7ae1f55bc009933d9d86a7404099b78f81e1f55bc06bfe4e498ca740404b3151cee1f55bc0d63e78488ca74040aa5093cfe1f55bc07073cf5f8da7404032bb383be3f55bc0f3f5c65a8da7404086b9933ee3f55bc04b636a0190a740408c20dfefe1f55bc033219c0590a7404027fcadf8e1f55bc0dc4ce03197a7404063145f48e2f55bc0b3cd323097a740404bd2904ce2f55bc0879e39909aa740401c0c7558e1f55bc0db9c94939aa740404ba71a62e1f55bc0607c2cd8a1a740409557f844e8f55bc0ef0802bfa1a7404065bc523be8f55bc0fee8407b9aa7404050d147cfe3f55bc00a21318b9aa7404008f4d3c9e3f55bc0adb4d66196a740406c825e6ee6f55bc0b3b9c55796a740400142356fe6f55bc0831b841497a740401e83baede7f55bc071dea40e97a74040b94780e4e7f55bc02d4abf3390a740404f24986ae6f55bc03f879e3990a7404078a3456ce6f55bc0740af2b391a740400200b672e5f55bc0c7084db791a740402b7f6374e5f55bc02cb418e192a740409dde20b5e4f55bc0eaf29ce392a74040eac083b0e4f55bc00441dbc58fa74040a36d4617e5f55bc0dac12dc48fa740405b90d211e5f55bc0e84d452a8ca74040b9d1b650e8f55bc09b54d91c8ca7404083312251e8f55bc01d6107848ca7404017a6a5a8e9f55bc00b24287e8ca74040fa47dfa4e9f55bc066193d128aa740407c235faeeaf55bc07e5b0b0e8aa74040232015b5eaf55bc08d2a1e728ea74040a6d3ba0deaf55bc0e12879758ea74040b827a325eaf55bc0eb43cd469da7404052488d64eaf55bc0c1c41f459da740402fe5d76aeaf55bc0ae0507c5a0a74040d0b7054bf5f55bc0375fdb91a0a74040",-111.84238084,33.30885535)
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
    s.B.c=T(23,5)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,30,46,-14,14,0,9.5); hip(s,30,46,-14,14,9.5,12.2,5)
    pw(s,2,30,-14,14,0,8.5); gable(s,2,30,-14,14,8.5,13.0,axis='u')
    pw(s,30,46,-58,-34,0,8.5); gable(s,30,46,-58,-34,8.5,11.0,axis='v')
    pw(s,30,46,34,54,0,8.5); gable(s,30,46,34,54,8.5,11.0,axis='v')
    pw(s,30,46,54,70,0,8.5); gable(s,30,46,54,70,8.5,10.6,axis='v')
    pw(s,6,30,-58,-48,0,8.0); gable(s,6,30,-58,-48,8.0,10.4,axis='u')
    pw(s,6,30,-44,-34,0,8.0); gable(s,6,30,-44,-34,8.0,10.4,axis='u')
    pw(s,6,30,34,44,0,8.0); gable(s,6,30,34,44,8.0,10.4,axis='u')
    pw(s,6,30,48,58,0,8.0); gable(s,6,30,48,58,8.0,10.4,axis='u')
    pw(s,36,46,-34,-14,0,7.5); flat(s,36,46,-34,-14,7.5,0.4)
    pw(s,36,46,14,34,0,7.5); flat(s,36,46,14,34,7.5,0.4)
    # Stage 2: openings/features on modelled wall planes
    for y in range(-54,71,6):
     if -16<y<16: continue
     wa(s,46,y,'y',1.3,1.4,3.4); wa(s,46,y,'y',1.3,5.0,7.2)
    for y in (-9,-4.5,4.5,9): wa(s,46,y,'y',1.4,5.2,7.6)
    wa(s,46,-2,'y',2.2,0.2,3.6,'door'); wa(s,46,2.5,'y',2.2,0.2,3.6,'door')
    for x in range(10,45,5):
     wa(s,x,-58,'x',1.3,1.4,3.4); wa(s,x,-58,'x',1.3,5.0,7.2)
    # stage-5: north-end windows only on the north wing end wall (u 30-46, v=70);
    # west-arm windows sit on that arm's own north wall (v=58), none floating
    for x in (33,38,43):
     wa(s,x,70,'x',1.3,1.4,3.4); wa(s,x,70,'x',1.3,5.0,7.2)
    for x in range(10,29,5):
     wa(s,x,58,'x',1.3,1.4,3.4); wa(s,x,58,'x',1.3,5.0,7.2)
    for x in range(8,29,5):
     wa(s,x,-14,'x',1.6,1.2,7.4); wa(s,x,14,'x',1.6,1.2,7.4)
    for y in (-53,-39,39,53):
     wa(s,6,y,'y',1.3,1.4,3.4); wa(s,6,y,'y',1.3,5.0,7.0)
    # Stage 3: materials/refinement (candidate judged)
    for y in (-11,-6.6,-2.2,2.2,6.6,11): col(s,47.2,y,0,9.2,0.42)
    s.box(45.8,48.0,-13,13,9.2,10.0,mat='trim')
    s.band(30,46,-58,-34,8.15,8.5,mat='trim',off=0.06); s.band(30,46,34,70,8.15,8.5,mat='trim',off=0.06); s.band(30,46,-14,14,9.15,9.5,mat='trim',off=0.06)
    for x in range(6,31,6):
     s.box(x-0.5,x+0.5,-14.7,-13.9,0,7.6,mat='wall'); s.box(x-0.5,x+0.5,13.9,14.7,0,7.6,mat='wall')
    s.steps(((46,-5),(46,5)),0.5,w=5.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.5m/total 13.0m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
