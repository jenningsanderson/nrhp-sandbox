#!/usr/bin/env python3
"""Stone House Inn (08000255), Little Compton, Newport County, RI.
Evidence: 1854 Italianate uncoursed-fieldstone L-plan, slate hip roofs; main block '60 x 30, three-story', south-facing seven-bay facade, off-center entrance third bay from west in one-story turned-column flat-roof porch; two-story rear ell, stuccoed one-story additions at re-entrant angle/north; three brick chimneys, paired gabled dormers south/north main slopes, octagonal balustrade at ridge crest (cupola lost 1938), granite lintels, six-over-one sash.
Match: ZERO candidates at NRHP point (-71.1975,41.4660, ~930 m west of building). Rematch in pool at published coordinates 41.46611,-71.18639 / place 41.466259,-71.185908: reassigned provisional to 0f5aab99 v2 area626m2, the only large L-shaped footprint containing the place point; documented main+ell+additions inset/centred in merged footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="08000255"; NAME="Stone House Inn"; GERS="0f5aab99-2a05-4132-a5f1-8fc890e96e53"
ANG=0; EAVE=9.6; TOTAL=13.2
WALL=[0.52,0.48,0.43]; ROOF=[0.25,0.31,0.37]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.78,0.75,0.68]; TEXTURE="stone"
ANCHOR=(-71.18582025, 41.46629988)
FOOTPRINTS=[
 {'gersId': '0f5aab99-2a05-4132-a5f1-8fc890e96e53', 'version': 2, 'outline': [[-71.185693, 41.466113], [-71.185695, 41.466368], [-71.185756, 41.466368], [-71.185757, 41.466424], [-71.185883, 41.466424], [-71.185882, 41.466295], [-71.185949, 41.466295], [-71.185947, 41.466112], [-71.185693, 41.466113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000090000002786e464e2cb51c0c79e3d97a9bb4440f701486de2cb51c052f355f2b1bb44404a42226de3cb51c052f355f2b1bb444032005471e3cb51c0e60819c8b3bb44407978cf81e5cb51c0e60819c8b3bb444091ba9d7de5cb51c0e8a4f78dafbb4440546ea296e6cb51c0e8a4f78dafbb444084f23e8ee6cb51c0f722da8ea9bb44402786e464e2cb51c0c79e3d97a9bb4440",-71.18582025,41.46629988)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east, v north; main block south, ell north-east, stucco additions north
    s.walls(-9,9,-20,-11,0,9.6); s.roof_hip(-9,9,-20,-11,9.6,12.6,4.2)
    s.walls(0,9,-11,2,0,6.4); s.roof_hip(0,9,-11,2,6.4,8.8,3.4)
    s.walls(-6,5,2,12,0,3.4,mat="trim"); s.roof_hip(-6,5,2,12,3.4,5.0,3.0)
    s.walls(-9,0,-11,-4,0,3.2,mat="trim"); s.box(-9.2,0.2,-11.2,-3.8,3.2,3.45,mat="roof")
    # ==IDENT==
    for u in (-7.5,-5,-2.5,0,2.5,5,7.5):
        for h0,h1 in ((1.3,3.4),(4.4,6.3),(7.3,9.0)):
            if not (u==-2.5 and h0<2): s.win(((-9,-20),(9,-20)),(u+9)/18,1.05,h0,h1,mat="roof")
    s.win(((-9,-20),(9,-20)),6.5/18,1.5,0.5,3.3,"door",mat="roof")
    # documented porch: turned columns, spindle balustrade at porch level, side steps
    s.box(-6.3,-0.7,-22.8,-19.9,0.45,0.72,mat="trim")
    for u in (-6.0,-4.5,-2.5,-1.0):  # turned columns at porch front edge, clear of roof slab
        s.column(u,-22.58,0.72,3.92,r=0.17); s.cyl(u,-22.58,0.23,1.85,2.15,mat="trim",seg=10)
        s.cyl(u,-22.58,0.22,3.55,3.78,mat="trim",seg=10)
    s.box(-6.4,-0.6,-22.9,-19.9,3.92,4.06,mat="roof")  # thin flat porch roof, raised
    s.box(-6.45,-0.55,-22.95,-22.78,3.78,3.94,mat="trim")  # slim front fascia only
    s.rail(((-6.15,-22.62),(-4.0,-22.62)),0.72,1.6,n=11); s.rail(((-3.0,-22.62),(-0.85,-22.62)),0.72,1.6,n=11)
    s.rail(((-6.15,-22.62),(-6.15,-20.2)),0.72,1.6,n=11); s.rail(((-0.85,-22.62),(-0.85,-20.2)),0.72,1.6,n=11)
    s.steps(((-6.3,-19.9),(-6.3,-22.8)),0.5,w=1.8,top=0.65,n=3); s.steps(((-0.7,-22.8),(-0.7,-19.9)),0.5,w=1.8,top=0.65,n=3)
    for v in (-17.5,-14):
        for h0,h1 in ((1.3,3.4),(4.4,6.3),(7.3,9.0)):
            s.win(((-9,-11),(-9,-20)),(-11-v)/9,1.05,h0,h1,mat="roof")
            s.win(((9,-20),(9,-11)),(v+20)/9,1.05,h0,h1,mat="roof")
    for v in (-8,-4,0):
        for h0,h1 in ((1.2,3.2),(4.2,5.9)): s.win(((9,-11),(9,2)),(v+11)/13,1.05,h0,h1,mat="roof")
    def dorm(u,v,face,hb):
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*1.6
            s.walls(u-0.55,u+0.55,min(v,v1),max(v,v1),hb,hb+1.4,sides="EW"+face)
            s.roof_gable(u-0.55,u+0.55,min(v,v1),max(v,v1),hb+1.4,hb+2.0,axis="v",over=0.12)
            s.win(((u-0.55,v),(u+0.55,v)),0.5,0.68,hb+0.25,hb+1.25,mat="roof")
        else:
            sgn=1 if face=="W" else -1; u1=u+sgn*1.4
            s.walls(min(u,u1),max(u,u1),v-0.5,v+0.5,hb,hb+1.25,sides="NS"+face)
            s.roof_gable(min(u,u1),max(u,u1),v-0.5,v+0.5,hb+1.25,hb+1.8,axis="u",over=0.12)
            s.win(((u,v-0.5),(u,v+0.5)),0.5,0.62,hb+0.22,hb+1.1,mat="roof")
    for u in (-4.5,4.5): dorm(u,-19.2,"S",9.9); dorm(u,-11.8,"N",9.9)
    for v in (-7,-2): dorm(8.3,v,"E",6.7); dorm(0.7,v,"W",6.7)
    # exposed north main wall, truly fenestrated: proud framed glazing boxes
    # (win() poly outward flips here vs footprint centroid, burying openings)
    for u in (-7.5,-5,-2.5,0):
        for h0,h1 in ((4.4,6.3),(7.3,9.0)):
            s.box(u-0.62,u+0.62,-11.04,-10.80,h0-0.08,h1+0.08,mat="trim")
            s.box(u-0.5,u+0.5,-10.86,-10.68,h0,h1,mat="roof")
            s.box(u-0.72,u+0.72,-11.06,-10.78,h1+0.08,h1+0.3,mat="trim")  # granite lintel
    for u in (2.5,5,7.5):  # 3rd floor above ell roof
        s.box(u-0.62,u+0.62,-11.04,-10.80,7.22,9.08,mat="trim")
        s.box(u-0.5,u+0.5,-10.86,-10.68,7.3,9.0,mat="roof")
        s.box(u-0.72,u+0.72,-11.06,-10.78,9.08,9.3,mat="trim")
    # open octagonal Chippendale ridge balustrade (no cupola: lost 1938)
    import math as _m
    _pts=[(_m.cos(_m.pi/8+_m.pi*i/4)*1.35,-15.5+_m.sin(_m.pi/8+_m.pi*i/4)*1.35) for i in range(8)]
    for i in range(8):
        a,b=_pts[i],_pts[(i+1)%8]; s.rail((a,b),12.55,13.3,n=4); s.column(a[0],a[1],12.5,13.35,r=0.07)
        s.B.poly(s.T(*a),s.T(*b),0.5,1.04,[(-.45,12.62),(-.32,12.62),(.45,13.22),(.32,13.22)],"trim",0.05)
        s.B.poly(s.T(*a),s.T(*b),0.5,1.04,[(-.45,13.22),(-.32,13.22),(.45,12.62),(.32,12.62)],"trim",0.05)
    for u,v,h in ((-4,-15.5,13.0),(4,-15.5,13.0),(4.5,0.5,9.6)): s.chimney(u,v,7,h,w=0.85,mat="accent")
    # fenestrate ell west/north, stucco additions, re-entrant + secondary doors
    for v in (-8,-4,0):  # ell west wall: proud boxes (outward ambiguous at centroid)
        for h0,h1 in ((1.2,3.2),(4.2,5.9)):
            s.box(-0.26,-0.02,v-0.62,v+0.62,h0-0.08,h1+0.08,mat="trim")
            s.box(-0.34,-0.14,v-0.5,v+0.5,h0,h1,mat="roof")
    for u in (2.5,6.5):
        for h0,h1 in ((1.2,3.2),(4.2,5.9)): s.win(((9,2),(0,2)),(9-u)/9,1.05,h0,h1,mat="roof")
    for u in (-3.5,0,3.5): s.win(((-6,12),(5,12)),(u+6)/11,1.1,1.1,2.9,mat="roof")
    for v in (5,9): s.win(((-6,12),(-6,2)),(12-v)/10,1.1,1.1,2.9,mat="roof"); s.win(((5,2),(5,12)),(v-2)/10,1.1,1.1,2.9,mat="roof")
    for u in (-7,-4.5,-2):  # re-entrant addition north wall: proud boxes
        s.box(u-0.62,u+0.62,-4.04,-3.80,0.92,2.78,mat="trim")
        s.box(u-0.5,u+0.5,-3.86,-3.68,1.0,2.7,mat="roof")
    s.win(((9,-11),(9,2)),2/13,1.25,0.4,3.1,"door",mat="roof"); s.win(((-9,-11),(-9,-20)),1.5/9,1.2,0.4,3.1,"door",mat="roof")
    s.box(8.9,10.1,-10.3,-7.7,3.15,3.4,mat="roof")
    # granite quoins + lintels
    for u in (-9,9):
        for k in range(6): s.box(u-0.34,u+0.34,-20.16,-19.86,0.8+k*1.45,1.45+k*1.45,mat="trim")
    for u in (-7.5,-5,-2.5,0,2.5,5,7.5):
        for hh in (3.45,6.35,9.05): s.box(u-0.72,u+0.72,-20.22,-19.95,hh,hh+0.22,mat="trim")
    # ==MAT==
    s.band(-9,9,-20,-11,0,0.8,mat="trim",off=0.14); s.band(-9,9,-20,-11,9.35,9.65,mat="trim",off=0.12)
    s.band(0,9,-11,2,6.15,6.45,mat="trim",off=0.12)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/total 13.2m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
