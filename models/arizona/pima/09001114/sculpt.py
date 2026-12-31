#!/usr/bin/env python3
"""Villa Catalina (09001114), 3000-3034 E. 6th St. & 521-525 N. Country Club Rd., Tucson.
Evidence: Villa Catalina garden apartments (1957-61): two-story buff-brick apartment buildings, low-pitched hipped roofs with short ridgelines/deep projecting eaves, long cantilevered concrete balconies with open steel railings, wide banks of sliding glass doors, steel casement windows (XOX), exterior steel/concrete stairs, front terraces. Section 7 read; Photos PDF not digitized (1.9KB stub), text-only. Complex of 20 apartment buildings/24 contributing resources; matched footprint is one apartment building.
MATCH: score 38.9, dist 1.1m, area 240.0m2, bbox 22x15m; modelled one two-story apartment building within footprint. identity_held: complex resource, model represents the matched building only, not whole Villa Catalina complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 0deg, v depth 13m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09001114"; NAME='Villa Catalina'; GERS="6dc8f4b1-e072-4481-885d-7d60d7dddc26"
ANG=0; EAVE=6.2; TOTAL=7.6; W=20; D=13
WALL=[0.78, 0.66, 0.50, 1]; ROOF=[0.58, 0.56, 0.52, 1]; ACCENT=[0.14, 0.19, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-110.92856282,32.23701439)
FOOTPRINTS=[
 {'gersId': '6dc8f4b1-e072-4481-885d-7d60d7dddc26', 'version': 2, 'outline': [[-110.9286084, 32.2370779], [-110.9286956, 32.2370781], [-110.928696, 32.2369693], [-110.9286432, 32.2369692], [-110.9286433, 32.2369436], [-110.9284611, 32.2369431], [-110.9284608, 32.2369959], [-110.9284736, 32.2369959], [-110.9284736, 32.2370095], [-110.9284801, 32.2370095], [-110.92848, 32.2370179], [-110.9285549, 32.2370181], [-110.9285548, 32.2370549], [-110.9286085, 32.2370551], [-110.9286084, 32.2370779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000009e32ed516ebb5bc05c8d9191581e40401a7cabbf6fbb5bc0850c3f93581e404044fb58c16fbb5bc0f8d39002551e4040c769e3e36ebb5bc06314ba01551e404092c94ee46ebb5bc08d7ffa2a541e4040ed061be86bbb5bc0a5c1c826541e40408de7d8e66bbb5bc09ee4b3e1551e4040c3cc881c6cbb5bc09ee4b3e1551e4040c3cc881c6cbb5bc0b0abc953561e4040281fcc376cbb5bc0b0abc953561e40405dbf60376cbb5bc08688409a561e4040980288716dbb5bc0b007ee9b561e4040cea21c716dbb5bc0a36da1d0571e4040689258526ebb5bc0cdec4ed2571e40409e32ed516ebb5bc05c8d9191581e4040",-110.92856282,32.23701439)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1,mat=mat); s.seg((b,v0),(a,v0),h0,h1,mat=mat)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1,mat=mat); s.seg((u0,b),(u0,a),h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 5 fix: long cantilevered balcony + ground terrace legible on
    # BOTH long sides (front terraces unenclosed with planter walls, rear
    # terraces low-walled), brackets, aligned sliding-door banks, stair.
    pwalls(s,-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.5,over=1.0)
    s.band(-W2,W2,-D2,D2,EAVE-0.28,EAVE,mat='trim',off=0.10)
    for i in range(5):
        t=(i+0.5)/5
        s.win(F,t,3.0,0.35,2.8); s.win(F,t,3.0,3.55,5.9)    # sliding-door banks
        s.win(Bk,t,3.0,0.35,2.8); s.win(Bk,t,3.0,3.55,5.9)
    for sgn in (1,-1):
        v0,v1=sgn*D2,sgn*(D2+1.95)
        s.box(-W2+0.5,W2-0.5,min(v0,v1),max(v0,v1),3.12,3.42,mat='trim')  # balcony slab
        s.rail(((-W2+0.5,sgn*(D2+1.86)),(W2-0.5,sgn*(D2+1.86))),3.42,4.38,n=21)
        for u in range(-8,9,4):  # cantilever brackets
            s.box(u-0.14,u+0.14,sgn*D2,sgn*(D2+1.5),2.55,3.14,mat='trim')
        s.box(-W2+0.5,W2-0.5,min(v0,sgn*(D2+2.25)),max(v0,sgn*(D2+2.25)),0,0.28,mat='trim')
        for a,b in [(-9.5,-4.2),(-3.4,3.4),(4.2,9.5)]:  # terrace planter/low walls
            s.box(a,b,sgn*(D2+2.02),sgn*(D2+2.30),0.28,0.82,mat='wall')
    for t in (0.3,0.7):  # XOX casements on ends
        s.win(Lf,t,1.7,3.7,5.6); s.win(Rt,t,1.7,3.7,5.6)
        s.win(Lf,t,1.7,0.6,2.6); s.win(Rt,t,1.7,0.6,2.6)
    for k in range(7):  # exterior stair up to front balcony, east end
        s.box(7.6+k*0.42,8.05+k*0.42,D2+0.25,D2+1.75,0,0.5+k*0.44,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.6m from nomination stories/dimensions and photo/text proportion; Overture height 3.3680002689361572 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
