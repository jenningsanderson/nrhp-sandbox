#!/usr/bin/env python3
"""Burklyn Hall (73000191), East Burke, Caledonia County, VT.
Evidence: 3-story neo-Georgian country house, wood with granite foundations, hipped roof, numerous Palladian windows, two-storied portico front topped with wide pediment forming main-roof gable (nomination description).
Evidence: Main entrance north with two-story porch and flanking veranda extending far down either side; two side entrances on house axes.
Evidence: Footprint is the full mansion complex (850m2); modelled as main block + west wing + north service wing with portico/veranda. Photos show portico, Palladian windows and veranda.
Match: confident (name-sim 1.00, polygon overlap, 16.0m). Chosen df8523ed-282d-4510-aeb1-73a64f385b90 score 79.0 dist 16.0m.
Footprint problem: complex: merged mansion footprint incl. veranda/wings; interior court/secondary wings simplified, main masses modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 66.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="73000191"; NAME='Burklyn Hall'; GERS="df8523ed-282d-4510-aeb1-73a64f385b90"
ANG=66.9; EAVE=9.6; TOTAL=13.4
WALL=[0.95, 0.93, 0.89]; ROOF=[0.36, 0.36, 0.38]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.962719595, 44.58481004)
FOOTPRINTS=[
 {'gersId': 'df8523ed-282d-4510-aeb1-73a64f385b90', 'version': 1, 'outline': [[-71.9628489, 44.584917], [-71.9629379, 44.5849439], [-71.9629939, 44.5848498], [-71.9628973, 44.5848207], [-71.9628798, 44.5848501], [-71.9627579, 44.5848133], [-71.9628049, 44.5847344], [-71.9627497, 44.5847177], [-71.9628247, 44.5845917], [-71.9626787, 44.5845476], [-71.9625896, 44.5846971], [-71.9625239, 44.5846773], [-71.9624296, 44.5848356], [-71.9625065, 44.5848589], [-71.9624867, 44.5848921], [-71.9625875, 44.5849226], [-71.9626133, 44.5848793], [-71.9626944, 44.5849038], [-71.9627246, 44.5848532], [-71.9628621, 44.5848947], [-71.9628489, 44.584917]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000551ffe509ffd51c0edef6c8fde4a46400d2549c6a0fd51c0523f1471df4a4640d7af2ab1a1fd51c03c09b65bdc4a4640073aff1ba0fd51c00d439a67db4a4640a8be98d29ffd51c0fa473a5edc4a4640cd9d4fd39dfd51c007e28629db4a46406d7b71989efd51c0506caa93d84a4640f7eeeab09dfd51c038729307d84a4640fc917deb9efd51c0ab819ce6d34a464092431f879cfd51c0477aac74d24a464010de68119bfd51c07448c55ad74a46409307d8fd99fd51c0571badb4d64a4640f32c527298fd51c0adc497e4db4a4640ffebdcb499fd51c024230ca8dc4a464070d5d06199fd51c029988cbedd4a464075029a089bfd51c07cd866bede4a4640758cd0749bfd51c0becd2c53dd4a4640b602f9c89cfd51c02f27b220de4a46408003a4479dfd51c0007b3b78dc4a4640b4835b889ffd51c0470d5cd4dd4a4640551ffe509ffd51c0edef6c8fde4a4640",-71.962719595,44.58481004)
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
    # stage-5: pedimented two-story portico, real veranda, Palladian windows, dormer count, wing detail
    s.walls(-10.3,10.4,-14.4,2.9,0,9.6); s.roof_hip(-10.3,10.4,-14.4,2.9,9.6,13.4,5.5)
    s.walls(-25.5,-10.3,-14.4,-1.8,0,6.4); s.roof_hip(-25.5,-10.3,-14.4,-1.8,6.4,9.6,4.0)
    s.walls(-4.5,6.8,2.9,21.7,0,7.2); s.roof_gable(-4.5,6.8,2.9,21.7,7.2,10.6,axis='u')
    def palladian(seg,t,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5
        s.win(seg,t,1.25,h0,h1,'arch')
        for d in (-1.05/L,1.05/L): s.win(seg,t+d,0.62,h0+0.25,h1-0.55)
        P(seg,t,3.1,h1+0.1,h1+0.36,mat='trim')
    front=((10.4,2.9),(-10.3,2.9)); rear=((-10.3,-14.4),(10.4,-14.4))
    for t in (0.18,0.82): palladian(front,t,1.1,4.3); palladian(front,t,4.9,7.6)
    W(front,[0.08,0.35,0.5,0.65,0.92],0.95,8.05,9.35)
    for t in (0.2,0.5,0.8): palladian(rear,t,1.1,4.3)
    W(rear,[0.1,0.3,0.5,0.7,0.9],0.95,5.0,7.3); W(rear,[0.1,0.3,0.5,0.7,0.9],0.9,8.05,9.35)
    for seg in [((-10.3,2.9),(-10.3,-14.4)),((10.4,-14.4),(10.4,2.9))]:
        palladian(seg,0.5,1.1,4.3); W(seg,[0.18,0.82],0.95,1.2,3.8)
        W(seg,[0.18,0.5,0.82],0.95,5.0,7.3); W(seg,[0.18,0.5,0.82],0.9,8.05,9.35)
    s.win(front,0.5,1.5,0.25,3.4,'door')
    # two-story portico, wide pediment forming front gable
    s.box(-7.6,7.6,2.9,5.3,0,0.4,mat='trim')
    for u in (-6.9,-4.15,-1.4,1.4,4.15,6.9):
        s.column(u,4.85,0.4,8.55,r=0.26); s.box(u-0.38,u+0.38,4.47,5.23,8.05,8.55,mat='trim')
    s.box(-7.7,7.7,2.85,5.35,8.55,9.25,mat='trim')                # entablature
    TRI([(-7.7,5.32,9.25),(7.7,5.32,9.25),(0,5.32,12.55)],mat='trim')
    QUAD([(-7.7,5.32,9.25),(0,5.32,12.55),(0,2.7,12.55),(-7.7,2.7,9.25)],mat='roof')
    QUAD([(7.7,5.32,9.25),(7.7,2.7,9.25),(0,2.7,12.55),(0,5.32,12.55)],mat='roof')
    s.win(((-3.0,5.36),(3.0,5.36)),0.5,1.15,9.7,11.15,'arch')     # tympanum window
    s.brackets(((-7.6,5.3),(7.6,5.3)),8.5,n=14)
    # veranda both sides + west return: deck, columns, rail, fascia roof
    s.box(-17.5,10.4,2.9,4.75,0,0.35,mat='trim'); s.box(-17.5,-15.9,-1.8,4.75,0,0.35,mat='trim')
    s.box(-17.7,10.55,2.8,4.95,3.35,3.72,mat='roof'); s.box(-17.7,-15.75,-1.9,4.95,3.35,3.72,mat='roof')
    s.box(-17.7,10.55,4.78,4.98,3.02,3.4,mat='trim')
    for u in range(-17,11,3):
        if -8<u<8: continue
        s.column(float(u),4.6,0.35,3.35,r=0.13)
    for v in (-1.2,1.2): s.column(-17.35,v,0.35,3.35,r=0.13)
    s.rail(((-17.4,4.7),(-7.7,4.7)),0.4,1.25,n=10); s.rail(((7.7,4.7),(10.35,4.7)),0.4,1.25,n=4)
    s.rail(((-17.45,-1.7),(-17.45,4.7)),0.4,1.25,n=7)
    # wings: doors, arched windows, bands, pilasters (not blank blocks)
    for seg in [((-25.5,-14.4),(-10.3,-14.4)),((-10.3,-1.8),(-25.5,-1.8))]:
        W(seg,[0.16,0.5,0.84],1.1,1.1,3.6,'arch'); W(seg,[0.16,0.5,0.84],0.95,4.55,6.05)
    s.win(((-25.5,-1.8),(-25.5,-14.4)),0.5,1.3,0.25,3.2,'door')
    W(((-25.5,-1.8),(-25.5,-14.4)),[0.2,0.8],1.0,1.2,3.5)
    for seg in [((-4.5,2.9),(6.8,2.9)),((6.8,21.7),(-4.5,21.7)),
                ((-4.5,21.7),(-4.5,2.9)),((6.8,2.9),(6.8,21.7))]:
        W(seg,[0.2,0.5,0.8],1.0,1.2,3.7); W(seg,[0.2,0.5,0.8],0.95,4.8,6.85)
    s.win(((6.8,21.7),(-4.5,21.7)),0.5,1.25,0.25,3.1,'door')
    s.band(-25.5,-10.3,-14.4,-1.8,6.05,6.4,mat='trim',off=0.1)
    s.band(-4.5,6.8,2.9,21.7,6.85,7.2,mat='trim',off=0.1)
    for u,v in [(-25.5,-14.4),(-25.5,-1.8),(6.8,21.7),(-4.5,21.7)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,6.4,mat='trim')
    for u in (-7.5,-3.75,0.0,3.75,7.5):                            # photographed dormer count
        s.dormer(u,1.7,'N',9.95,w=1.25,h=1.35,depth=1.5)
        s.dormer(u,-13.2,'S',9.95,w=1.25,h=1.35,depth=1.5)
    for u in (-21.5,-17.9,-14.3): s.dormer(u,-2.9,'N',6.75,w=1.15,h=1.25,depth=1.4)
    s.band(-10.3,10.4,-14.4,2.9,9.15,9.6,mat='trim',off=0.12)
    for u in (-7.0,7.0): s.chimney(u,-6.0,12.1,14.2,w=1.0,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/ridge 13.4m from 3 stories; Overture height 13.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
