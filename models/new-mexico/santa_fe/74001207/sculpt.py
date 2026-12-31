#!/usr/bin/env python3
"""Federal Building (74001207), Cathedral Pl. at Palace St., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1922 Pueblo Revival federal building/post office, 187ft main facade x 96ft deep, partial basement, ground+second floor, one-story main facade with 9ft covered walkways around two 38ft-square open courts flanking a two-story central wing, one-story projecting side wings, symmetrical plan, main facade east, stucco over brick/concrete frame, wood casements, projecting round vigas, rounded parapets, blunt angles, small towers. Photos: east/north facades with twin tower-like masses, rear postal dock.
MATCH: point-in-footprint score 90, Overture name Museum of Contemporary Native Arts (present occupant of the former Federal Building); 1389m2 footprint bbox 56.6x31.5m in frame fits 187x96ft (57x29m) nomination dims. Courtyards are inside the footprint outline, modelled as front walkway/court recesses rather than solid slab. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 73.5deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74001207'; NAME='Federal Building'; GERS='77191b14-633c-44bb-b63c-f38fb80c7154'
ANG=73.5; EAVE=7.5; TOTAL=11.0
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.60, 0.48, 0.36, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.93708601,35.68705886)
FOOTPRINTS=[
 {'gersId': '77191b14-633c-44bb-b63c-f38fb80c7154', 'version': 3, 'outline': [[-105.9371857, 35.6868174], [-105.9370927, 35.6867951], [-105.9370915, 35.6867984], [-105.9369951, 35.6867753], [-105.9369937, 35.6867792], [-105.936973, 35.6867743], [-105.9368876, 35.6870093], [-105.9368006, 35.6872488], [-105.9368253, 35.6872548], [-105.9368238, 35.687259], [-105.936913, 35.6872803], [-105.9369112, 35.6872852], [-105.9370303, 35.6873137], [-105.9370319, 35.6873094], [-105.9371243, 35.6873316], [-105.937127, 35.6873241], [-105.9371442, 35.6872769], [-105.9371027, 35.687267], [-105.9371325, 35.6871849], [-105.9371825, 35.6871969], [-105.9371985, 35.6871528], [-105.9371919, 35.6871512], [-105.9372409, 35.6870168], [-105.9371956, 35.6870059], [-105.9372015, 35.6869897], [-105.9371466, 35.6869765], [-105.9371845, 35.6868724], [-105.9372752, 35.6868942], [-105.9372927, 35.6868461], [-105.9371847, 35.6868202], [-105.9371857, 35.6868174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, P, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PANEL=[True,2.6]; install_panelization(Builder,PANEL)
def flat_cap(s,u0,u1,v0,v1,h0,h1,mat='roof'):
    nu=max(1,round(abs(u1-u0)/3.0)); nv=max(1,round(abs(v1-v0)/3.0))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h0,h1,mat=mat)
PTS=footprint_from_wkb('0103000000030000001f000000d9f1bad9fa7b5ac071a9efa1e9d7414080f4a853f97b5ac0cac6dee6e8d741400377a04ef97b5ac0fa788d02e9d74140c9c04bbaf77b5ac0ad99c640e8d74140b7836cb4f77b5ac059c97d61e8d741400a0f9a5df77b5ac0dd1d6338e8d74140ca8168f7f57b5ac020c6b5ebefd74140e2f7808af47b5ac08d1bc8c4f7d741402f641af2f47b5ac06f021df7f7d7414053c7cfebf47b5ac0da70581af8d74140a08cf161f67b5ac0b0d705cdf8d7414064d0645af67b5ac02d8320f6f8d741401c77ef4df87b5ac0dfcb33e5f9d74140c273a554f87b5ac0df9d21c1f9d741405c3233d8f97b5ac0f1c05b7bfad74140b64c86e3f97b5ac056a0713cfad74140b6a8aa2bfa7b5ac0ec6580b0f8d74140925f9a7df97b5ac05d4f745df8d7414033e197faf97b5ac00be7bfacf5d741408cf84eccfa7b5ac0d0b46911f6d741400ed76a0ffb7b5ac06bad799ff4d74140df24bcf3fa7b5ac01eb40d92f4d74140507e41c1fb7b5ac0bbe69f2af0d7414020fd4003fb7b5ac05c5430cfefd74140c710001cfb7b5ac02c184b47efd74140b0a3bb35fa7b5ac06e4f90d8eed741405c74b2d4fa7b5ac034434f6febd7414085d61e51fc7b5ac0f2672e26ecd74140e451859afc7b5ac04c71b092ead74140f13389d5fa7b5ac0b89d6cb9e9d74140d9f1bad9fa7b5ac071a9efa1e9d74140050000000b6e5adff67b5ac0922bab9fedd7414093c49272f77b5ac04d439e6eead741408cb96b09f97b5ac09a226530ebd741403903c875f87b5ac0df0a7261eed741400b6e5adff67b5ac0922bab9fedd7414005000000d5e4cef1f67b5ac09ab51490f6d74140fa4dbc5ef57b5ac00b15d2d0f5d741402385b2f0f57b5ac001e951a7f2d74140fe1bc583f77b5ac024496b67f3d74140d5e4cef1f67b5ac09ab51490f6d74140',-105.93708601,35.68705886)
T,_th=uv_transform(ANG)

def hip_cap(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat='roof'):
    # roof_hip geometry with eave/ridge edges subdivided ~2.6m (regular roof planes)
    u0-=over; u1+=over; v0-=over; v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,round((u1-u0)/2.6)); m=max(1,round((v1-v0)/2.6))
        for i in range(n):
            ea,eb=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n; ra,rb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(ea,v0),eave),(s.T(eb,v0),eave),(s.T(rb,vm),ridge),(s.T(ra,vm),ridge))
            s.B.roof_quad(mat,(s.T(eb,v1),eave),(s.T(ea,v1),eave),(s.T(ra,vm),ridge),(s.T(rb,vm),ridge))
        for j in range(m):
            va,vb=v0+(v1-v0)*j/m,v0+(v1-v0)*(j+1)/m
            s.B.g.triangle(mat,P(s.T(u1,va),eave),P(s.T(u1,vb),eave),P(s.T(b,vm),ridge))
            s.B.g.triangle(mat,P(s.T(u0,vb),eave),P(s.T(u0,va),eave),P(s.T(a,vm),ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,round((v1-v0)/2.6)); m=max(1,round((u1-u0)/2.6))
        for i in range(n):
            ea,eb=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n; ra,rb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(u1,ea),eave),(s.T(u1,eb),eave),(s.T(um,rb),ridge),(s.T(um,ra),ridge))
            s.B.roof_quad(mat,(s.T(u0,eb),eave),(s.T(u0,ea),eave),(s.T(um,ra),ridge),(s.T(um,rb),ridge))
        for j in range(m):
            ua,ub=u0+(u1-u0)*j/m,u0+(u1-u0)*(j+1)/m
            s.B.g.triangle(mat,P(s.T(ub,v1),eave),P(s.T(ua,v1),eave),P(s.T(um,b),ridge))
            s.B.g.triangle(mat,P(s.T(ua,v0),eave),P(s.T(ub,v0),eave),P(s.T(um,a),ridge))
def gable_v_cap(s,u0,u1,v0,v1,eave,ridge,axis='v',over=0.3,mat='roof',gable='wall'):
    # axis-v gable with slope planes subdivided along v; gable ends fanned in panels
    u0-=over; u1+=over; v0-=over; v1+=over; um=(u0+u1)/2; n=max(1,round((v1-v0)/2.6)); m=max(1,round((u1-u0)/2.6))
    for i in range(n):
        va,vb=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
        s.B.roof_quad(mat,(s.T(u1,va),eave),(s.T(u1,vb),eave),(s.T(um,vb),ridge),(s.T(um,va),ridge))
        s.B.roof_quad(mat,(s.T(u0,vb),eave),(s.T(u0,va),eave),(s.T(um,va),ridge),(s.T(um,vb),ridge))
    for v in (v0+over,v1-over):
        for j in range(m):
            ua,ub=(u0+over)+(u1-u0-2*over)*j/m,(u0+over)+(u1-u0-2*over)*(j+1)/m
            s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),eave),P(s.T(um,v),ridge))
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    for a,b,c,d in ((-28,-11,-13,-6.3),(-28,-11,5.3,12),(-28,-25.3,-6.3,5.3),(-13.7,-11,-6.3,5.3)):  # west court wings
        s.walls(a,b,c,d,0,4.6); flat_cap(s,a,b,c,d,4.48,4.74)
    s.walls(-11,12,-13,12,0,7.5)
    flat_cap(s,-11,12,-13,12,7.38,7.64)
    for a,b,c,d in ((12,28,-13,-6.3),(12,28,5.3,12),(25.3,28,-6.3,5.3),(12,14.7,-6.3,5.3)):  # east court wings
        s.walls(a,b,c,d,0,4.6); flat_cap(s,a,b,c,d,4.48,4.74)
    s.walls(-8,-3.5,-18,-12,0,10.5)
    flat_cap(s,-8,-3.5,-18,-12,10.38,10.64)
    s.walls(3.5,8,-18,-12,0,10.5)
    flat_cap(s,3.5,8,-18,-12,10.38,10.64)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.18, 0.35, 0.65, 0.82): s.win(((12, -13), (-11, -13)),t,1.6,3.4,6.6,'rect')
    for t in (0.5,): s.win(((12, -13), (-11, -13)),t,2.2,0.2,3.2,'door')
    for t in (0.15, 0.35, 0.55, 0.75, 0.92): s.win(((-11, -13), (-28, -13)),t,1.3,1.0,3.4,'rect')
    for t in (0.08, 0.25, 0.45, 0.65, 0.85): s.win(((28, -13), (12, -13)),t,1.3,1.0,3.4,'rect')
    for t in (0.5,): s.win(((-3.5, -18), (-8, -18)),t,0.9,7.6,9.6,'arch')
    for t in (0.5,): s.win(((8, -18), (3.5, -18)),t,0.9,7.6,9.6,'arch')
    for t in (0.25, 0.5, 0.75): s.win(((-28, -13), (-28, 12)),t,1.2,1.0,3.2,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((28, 12), (28, -13)),t,1.2,1.0,3.2,'rect')
    for t in (0.15, 0.3, 0.45, 0.6, 0.75, 0.9): s.win(((-11, 12), (12, 12)),t,1.3,1.0,3.2,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(((-11, 12), (12, 12)),t,1.3,4.2,6.6,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    pass  # stage5: detached post line removed, arcade screens below
    for u in range(-24,25,6): s.box(u-0.14,u+0.14,-13.7,-12.9,4.15,4.43,mat='accent')  # vigas
    s.band(-11,12,-13,12,7.15,7.5,mat='trim',off=0.08)
def stage5(s):
# Stage 5: flat parapets (not pyramids), twin court arcades, vigas, regular casements
    for a,b,c,d,h in ((-11,12,-13,12,7.5),(-8,-3.5,-18,-12,10.5),(3.5,8,-18,-12,10.5)):
        s.band(a,b,c,d,h-0.35,h+0.18,mat='wall',off=0.16)
    for a,b in ((-28,-9),(9,28)):  # covered walkways before the two open courts
        s.walls(a,b,-17.2,-16.6,0,3.7,sides='S')
        for t in (0.12,0.32,0.52,0.72,0.9): s.win(((b,-17.2),(a,-17.2)),t,1.7,0.1,3.1,'arch')
        flat_cap(s,a,b,-17.6,-13.0,3.7,4.0,mat='trim')
        for u in range(int(a)+2,int(b),4): s.box(u-0.16,u+0.16,-13.8,-12.8,4.05,4.35,mat='accent')
    for t in (0.2,0.4,0.6,0.8):
        s.win(((-11,-13),(12,-13)),t,1.5,1.0,3.6); s.win(((-11,-13),(12,-13)),t,1.5,4.3,6.9)
    s.win(((12,-13),(-11,-13)),0.5,2.6,0.1,3.8,'arch')
    for seg in (((-28,-13),(-11,-13)),((28,-13),(12,-13))):
        for t in (0.15,0.38,0.62,0.85): s.win(seg,t,1.4,1.0,3.6)
def stage6(s):
# Stage 6: open courts legible, flat parapets, larger regular casements, towers at scale
    for a,b in ((-25.3,-13.7),(14.7,25.3)):  # court floors + inner arcade openings
        flat_cap(s,a,b,-6.3,5.3,0,0.12,mat='trim')
        for t in (0.2,0.4,0.6,0.8):
            s.win(((a,-6.3),(b,-6.3)),t,1.6,0.1,3.4,'arch'); s.win(((b,5.3),(a,5.3)),t,1.6,0.1,3.4,'arch')
        for a2,b2,c2,d2 in ((a-2.7,b+2.7,-13,-6.3),(a-2.7,b+2.7,5.3,12)):
            s.band(a2,b2,c2,d2,4.25,4.78,mat='wall',off=0.16)
    for seg in (((-28,-13),(-11,-13)),((28,-13),(12,-13)),((-11,12),(12,12))):
        for t in (0.12,0.3,0.5,0.7,0.88): s.win(seg,t,1.5,0.95,3.65)
    for t in (0.14,0.3,0.7,0.86):
        s.win(((-11,-13),(12,-13)),t,1.6,0.95,3.7); s.win(((-11,-13),(12,-13)),t,1.6,4.25,7.0)
    s.win(((12,-13),(-11,-13)),0.5,2.8,0.05,4.1,'arch'); s.steps(((-2, -13),(2,-13)),0.5,w=3.4,top=0.5,n=3)
    for u in (-5.75,5.75): s.win(((u+1.6,-18),(u-1.6,-18)),0.5,1.25,7.4,10.0,'arch')
    for u in range(-25,26,5): s.box(u-0.17,u+0.17,-13.9,-12.7,3.95,4.3,mat='accent')  # vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m/total 11.0m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
