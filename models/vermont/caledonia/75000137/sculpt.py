#!/usr/bin/env python3
"""McIndoes Academy (75000137), McIndoe Falls, Caledonia County, VT.
Evidence: 2-story Greek Revival clapboard academy, rectangular 45x56ft, rough-cut stone foundation, standing-seam metal gable roof (nomination description).
Evidence: Full two-story projecting entrance portico framing two central bays of west front, pediment with scrolled brackets on fluted tapered Doric columns; pilasters separate centre from side bays.
Evidence: Double-door pedimented entrance with sidelights; large 12/12 window above with pedimented hood. Photos show portico front.
Match: assumptive-nearest (9.5m; footprint L-shape 19.1m long vs documented 56ft/17.1m, portico projection included). Chosen bd398365-077c-41f1-928e-bb8880847acc score 30.5 dist 9.5m.
Footprint problem: footprint includes portico/ell projection east; main block modelled at documented scale rooted in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -55.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="75000137"; NAME='McIndoes Academy'; GERS="bd398365-077c-41f1-928e-bb8880847acc"
ANG=-55.3; EAVE=7.0; TOTAL=14.6
WALL=[0.96, 0.95, 0.92]; ROOF=[0.5, 0.52, 0.54]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.06402515714286, 44.26417882142857)
FOOTPRINTS=[
 {'gersId': 'bd398365-077c-41f1-928e-bb8880847acc', 'version': 1, 'outline': [[-72.063966, 44.264074], [-72.063924, 44.264094], [-72.063964, 44.264135], [-72.063891, 44.264171], [-72.063987, 44.264271], [-72.0640144, 44.2642577], [-72.0640218, 44.2642541], [-72.0640219, 44.264254], [-72.0640328, 44.2642487], [-72.0640392, 44.2642456], [-72.0640548, 44.264238], [-72.0640621, 44.2642344], [-72.0640823, 44.2642246], [-72.064102, 44.264215], [-72.0640983, 44.2642112], [-72.0640974, 44.2642102], [-72.0640796, 44.2641917], [-72.064075, 44.264187], [-72.0640599, 44.2641713], [-72.0640526, 44.2641638], [-72.0640425, 44.2641533], [-72.0640377, 44.2641483], [-72.0640239, 44.264134], [-72.0640154, 44.2641251], [-72.0640043, 44.2641137], [-72.063993, 44.2641019], [-72.0639886, 44.2640973], [-72.0639729, 44.2640811], [-72.063966, 44.264074]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d0000009483d904180452c0a9dc442dcd2146407d5bb054170452c0f0880ad5cd214640c40776fc170452c04f5df92ccf2146408fe046ca160452c09bc6f65ad0214640a017ee5c180452c0ff23d3a1d3214640479edacf180452c0ac9b4132d3214640ca4ee4ee180452c0beaa0e14d321464094ae4fef180452c029eb3713d3214640c477071d190452c05941c2e6d22146405e6adf37190452c0530ec1ccd2214640b7c94d79190452c0232e008dd2214640701aec97190452c0353dcd6ed221464028b0a5ec190452c03be6971cd2214640ed66463f1a0452c06b0e10ccd1214640ab8ec12f1a0452c0539e2facd12146408d30fb2b1a0452c08322cca3d1214640cf9552e1190452c0f4af9b08d1214640705f07ce190452c0a1832ee1d02146400bdfb18e190452c05a057b5dd0214640528e1370190452c0bfe4901ed021464076c3b645190452c0b3507cc6cf21464082cd9431190452c0a2e58a9ccf214640642ab3f7180452c07ee19524cf2146402f5c0cd4180452c0c046edd9ce2146406ad37da5180452c079f64b7ace214640118b1876180452c0dea74f17ce2146404714a463180452c0203bb9f0cd2146402355ca21180452c0f0fed368cd2146409483d904180452c0a9dc442dcd214640",-72.06402515714286,44.26417882142857)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: documented 45x56ft, triangular pediment, two-tier cupola, 3-bay sides + peak, rear doors
    s.walls(-6.85,6.85,-5.5,11.6,0,7.0); s.roof_gable(-6.85,6.85,-5.5,11.6,7.0,10.4,axis='v')
    s.box(-7.0,7.0,-5.65,11.75,0,0.55,mat='roof')  # rough-cut stone foundation
    front=((-6.85,-5.5),(6.85,-5.5)); rear=((6.85,11.6),(-6.85,11.6))
    W(front,[0.125,0.875],1.15,1.1,3.4); W(front,[0.125,0.375,0.625,0.875],1.15,4.4,6.6)
    s.win(front,0.5,1.7,0.2,3.0,'door')                              # double-door entrance
    for t in (0.405,0.595): s.win(front,t,0.4,0.35,3.0)              # sidelights
    P(front,0.5,2.3,3.05,3.32,mat='trim')
    TRI([(-1.25,-5.68,3.32),(1.25,-5.68,3.32),(0,-5.68,3.95)],mat='trim')  # pedimented door hood
    s.win(front,0.5,1.5,4.3,6.7)                                    # large 12/12 above
    P(front,0.5,1.95,6.72,6.95,mat='trim')
    TRI([(-1.05,-5.68,6.95),(1.05,-5.68,6.95),(0,-5.68,7.5)],mat='trim')
    for u in (-3.45,3.45): s.box(u-0.26,u+0.26,-5.78,-5.45,0,7.0,mat='trim')  # bay pilasters
    for seg in [((-6.85,11.6),(-6.85,-5.5)),((6.85,-5.5),(6.85,11.6))]:       # 3-bay sides + peak
        W(seg,[0.2,0.5,0.8],1.1,1.1,3.4); W(seg,[0.2,0.5,0.8],1.1,4.4,6.6)
        s.win(seg,0.5,0.85,7.5,8.9)
    W(rear,[0.125,0.375,0.625,0.875],1.1,4.4,6.6)
    W(rear,[0.125,0.875],1.1,1.1,3.4)
    for t in (0.375,0.625): s.win(rear,t,1.1,0.2,2.9,'door')         # rear exit doors
    s.win(rear,0.5,0.85,7.6,9.0)
    # full two-story portico: Doric columns, entablature, triangular pediment, brackets
    s.box(-3.9,3.9,-7.85,-5.45,0,0.4,mat='trim')
    for u in (-3.35,-1.15,1.15,3.35):
        s.column(u,-7.45,0.4,6.75,r=0.23)
        s.box(u-0.34,u+0.34,-7.79,-7.11,6.25,6.75,mat='trim'); s.box(u-0.32,u+0.32,-7.77,-7.13,0.4,0.85,mat='trim')
    s.box(-3.95,3.95,-7.9,-5.4,6.75,7.3,mat='trim')
    s.brackets(((-3.8,-7.85),(3.8,-7.85)),6.72,n=11)                # scrolled brackets
    TRI([(-3.95,-7.88,7.3),(3.95,-7.88,7.3),(0,-7.88,9.35)],mat='trim')
    QUAD([(-3.95,-7.88,7.3),(0,-7.88,9.35),(0,-5.3,9.35),(-3.95,-5.3,7.3)],mat='roof')
    QUAD([(3.95,-7.88,7.3),(3.95,-5.3,7.3),(0,-5.3,9.35),(0,-7.88,9.35)],mat='roof')
    # two-tiered cupola, louvered openings, Mansard dome, at ridge junction
    s.box(-1.25,1.25,-4.45,-1.95,9.9,11.7,mat='wall')
    for seg in [((-1.25,-4.45),(1.25,-4.45)),((1.25,-1.95),(-1.25,-1.95)),
                ((-1.25,-1.95),(-1.25,-4.45)),((1.25,-4.45),(1.25,-1.95))]:
        s.win(seg,0.5,1.15,10.25,11.4,'arch')
    s.band(-1.25,1.25,-4.45,-1.95,11.55,11.9,mat='trim',off=0.14)
    s.box(-0.85,0.85,-4.05,-2.35,11.9,13.15,mat='wall')
    for seg in [((-0.85,-4.05),(0.85,-4.05)),((0.85,-2.35),(-0.85,-2.35))]:
        s.win(seg,0.5,0.8,12.15,12.95,'arch')
    s.cone(0,-3.2,1.35,13.15,14.35,seg=8)                            # Mansard dome
    s.column(0,-3.2,14.3,14.6,r=0.06,mat='accent')
    s.chimney(0,8.6,9.6,11.3,w=0.85,mat='roof')                      # brick chimney, north ridge
    s.band(-6.85,6.85,-5.5,11.6,6.55,7.0,mat='trim',off=0.11)
    s.brackets(((-6.8,-5.55),(6.8,-5.55)),6.5,n=12)
    s.steps(front,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m from 2 stories; Overture height 10.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
