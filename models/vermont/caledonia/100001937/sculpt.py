#!/usr/bin/env python3
"""Caledonia No. 9 Grange Hall (100001937), East Hardwick, Caledonia County, VT.
Evidence: 2.5-story 3x4-bay gable-front wood-frame Grange hall (1909), c.40x24ft, clapboards, corrugated metal roof, stone foundation, built into hillside with entry on upper level (Section 7).
Evidence: Single-story Queen Anne hipped-roof porch spanning facade with turned posts, scroll-sawn brackets and balustrade; scroll-sawn eave brackets at corners.
Evidence: Paired front entry doors; 1/1 replacement windows in original openings. Photos PDF not digitized (placeholder); description + embedded text figures used.
Match: confident (point-in-footprint + name-sim 1.00, score 115). Chosen a10fc5ab-53c3-4294-bf18-3820ba222a0e score 115.0 dist 0.0m.
Footprint problem: footprint includes front porch projection at west end; main block modelled to documented 40ft length inside 22.1m footprint length
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -23.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="100001937"; NAME='Caledonia No. 9 Grange Hall'; GERS="a10fc5ab-53c3-4294-bf18-3820ba222a0e"
ANG=-23.5; EAVE=6.4; TOTAL=9.2
WALL=[0.96, 0.95, 0.92]; ROOF=[0.48, 0.5, 0.52]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.307200275, 44.522365375)
FOOTPRINTS=[
 {'gersId': 'a10fc5ab-53c3-4294-bf18-3820ba222a0e', 'version': 2, 'outline': [[-72.3072364, 44.5224028], [-72.3072653, 44.5224118], [-72.3072915, 44.5223692], [-72.307261, 44.5223597], [-72.3072743, 44.522338], [-72.3070501, 44.5222681], [-72.3069989, 44.5223515], [-72.3072247, 44.5224219], [-72.3072364, 44.5224028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000289dcc2a91352c05fab4e18de42464085ac133caa1352c0b205ce63de424640afb5f7a9aa1352c0063873fedc42464085950a2aaa1352c0cb1fc2aedc424640af59d361aa1352c0a1bab9f8db424640f26e76b5a61352c03d9f5caed94246401cdab6dea51352c01ec2f869dc42464080c1c991a91352c06a9b87b8de4246400289dcc2a91352c05fab4e18de424640",-72.307200275,44.522365375)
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
    # stage-5: documented 40x24ft hall, full-facade raised porch, paired doors, gable window
    s.walls(-4.2,8.0,-3.65,3.65,0,6.4); s.roof_gable(-4.2,8.0,-3.65,3.65,6.4,9.2,axis='u')
    s.box(-4.35,8.15,-3.8,3.8,0,0.7,mat='roof')  # stone foundation, hillside lower level
    front=((-4.2,3.65),(-4.2,-3.65))
    s.win(front,0.5,1.7,2.55,5.05,'door')                       # paired entry doors, upper level
    W(front,[0.16,0.84],0.95,3.1,5.5); s.win(front,0.5,0.9,6.9,8.5)  # facade + gable windows
    for seg in [((-4.2,-3.65),(8.0,-3.65)),((8.0,3.65),(-4.2,3.65))]:
        W(seg,[0.125,0.375,0.625,0.875],0.95,3.9,5.9)           # upper hall, 4 bays
        W(seg,[0.125,0.375,0.625,0.875],0.9,1.0,2.7)            # lower level
    rear=((8.0,-3.65),(8.0,3.65))
    W(rear,[0.25,0.75],0.95,3.9,5.9); s.win(rear,0.5,1.1,0.3,2.7,'door'); s.win(rear,0.5,0.85,6.9,8.4)
    # full-facade Queen Anne porch at raised upper-level entry
    s.box(-6.25,-4.15,-3.8,3.8,2.32,2.58,mat='trim')
    for v in (-3.5,-1.75,0.0,1.75,3.5):
        s.box(-6.15,-5.75,v-0.28,v+0.28,0,2.32,mat='roof')      # stone piers below deck
        s.column(-5.95,v,2.58,5.35,r=0.12)
        s.box(-6.14,-5.76,v-0.19,v+0.19,4.85,5.12,mat='trim')   # turned-post collars
        s.box(-6.12,-5.78,v-0.17,v+0.17,2.85,3.08,mat='trim')
    s.roof_hip(-6.45,-4.0,-4.0,4.0,5.35,6.45,0.85)
    s.box(-6.45,-6.2,-4.0,4.0,5.02,5.38,mat='trim')             # spandrel/frieze
    s.brackets(((-6.3,-3.9),(-6.3,3.9)),5.0,n=12)               # scroll-sawn brackets
    s.rail(((-6.18,-3.75),(-6.18,3.75)),2.6,3.5,n=16)
    s.rail(((-6.18,-3.75),(-4.25,-3.75)),2.6,3.5,n=4); s.rail(((-6.18,3.75),(-4.25,3.75)),2.6,3.5,n=4)
    for v in (-3.65,3.65):  # scroll-sawn eave brackets at building corners
        s.brackets(((-5.3,v),(-3.4,v)),6.25,n=3); s.brackets(((7.0,v),(8.9,v)),6.25,n=3)
    s.band(-4.2,8.0,-3.65,3.65,6.02,6.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.6m from 2.5 stories; Overture height 4.5m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
