#!/usr/bin/env python3
"""Whitehill House (75000138), Ryegate, Caledonia County, VT.
Evidence: 1.5-story house c.43x34ft, gable roof ridge parallel to front/rear, east gable end to Groton-Peacham Rd, front facing south, set back c.450ft (nomination description).
Evidence: Attached 1.5-story clapboard barn at southern end of west gable end and 1.5-story ell at NE corner, both sheet-metal gable roofs parallel to house ridge.
Evidence: Footprint merges house + barn + ell (359m2); all three masses modelled. Photos show house front and attached barn/ell.
Match: assumptive-nearest (11.0m; only candidate, merged complex plan matches description). Chosen b3b7de2b-c4bb-4fd4-810f-084e38cda633 score 29.0 dist 11.0m.
Footprint problem: complex: footprint merges house, barn and ell; all modelled, junctions simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -88.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="75000138"; NAME='Whitehill House'; GERS="b3b7de2b-c4bb-4fd4-810f-084e38cda633"
ANG=-88.1; EAVE=4.4; TOTAL=7.4
WALL=[0.96, 0.95, 0.92]; ROOF=[0.48, 0.5, 0.52]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.17396363, 44.265501115)
FOOTPRINTS=[
 {'gersId': 'b3b7de2b-c4bb-4fd4-810f-084e38cda633', 'version': 1, 'outline': [[-72.1741571, 44.265379], [-72.1740889, 44.2653807], [-72.1740361, 44.265382], [-72.1740363, 44.2653864], [-72.1740401, 44.265456], [-72.1739683, 44.2654577], [-72.173965, 44.2654578], [-72.1738711, 44.26546], [-72.1738714, 44.2654663], [-72.1738751, 44.265533], [-72.1738707, 44.2655331], [-72.1738351, 44.265534], [-72.173838, 44.2655924], [-72.1738388, 44.2656089], [-72.1738411, 44.265655], [-72.1739341, 44.265653], [-72.1739301, 44.265559], [-72.1740581, 44.265555], [-72.1740551, 44.265488], [-72.1741621, 44.265485], [-72.1741571, 44.265379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000007037d263250b52c0c90567f0f72146402f06c545240b52c0abbea9fef7214640b2744f68230b52c03a799109f821464047342669230b52c0ce667a2ef8214640536c1679230b52c074435376fa2146409bc2ef4b220b52c056fc9584fa2146408369183e220b52c0ebbb6c85fa2146400d0e40b4200b52c0b532e197fa2146406c2d82b5200b52c05658baccfa214640ae0507c5200b52c01f813ffcfc214640e38e92b2200b52c0b44016fdfc2146406759411d200b52c0f0fca204fd21464055336b29200b52c0780888eefe214640a831c62c200b52c06583f178ff214640d8cc6b36200b52c06b82a8fb0022464030ca7dbc210b52c0ca8ae1ea0022464090d2b6ab210b52c049145ad6fd214640a6c695c4230b52c00725ccb4fd214640ee8c00b8230b52c07fbdc282fb214640f9ecca78250b52c00e4a9869fb2146407037d263250b52c0c90567f0f7214640",-72.17396363,44.265501115)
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
    # stage-5: house front/gable fenestration corrected, barn doors, sparse ell, connecting links
    s.walls(-6.3,4.8,-5.2,5.2,0,4.4); s.roof_gable(-6.3,4.8,-5.2,5.2,4.4,7.4,axis='u')      # house
    s.walls(4.8,13.0,-15.9,-6.2,0,3.8); s.roof_gable(4.8,13.0,-15.9,-6.2,3.8,6.4,axis='u')  # barn
    s.walls(-16.7,-6.3,2.9,10.4,0,3.8); s.roof_gable(-16.7,-6.3,2.9,10.4,3.8,6.2,axis='u')  # ell
    s.box(3.4,6.2,-7.4,-4.6,0,3.1,mat='wall'); s.roof_shed_v(3.4,6.2,-7.4,-4.6,3.55,3.1)    # house-barn link
    s.box(-8.2,-5.4,3.4,6.4,0,3.0,mat='wall'); s.roof_shed_u(-8.2,-5.4,3.4,6.4,3.0,3.5)     # house-ell link
    front=((-6.3,-5.2),(4.8,-5.2)); rear=((4.8,5.2),(-6.3,5.2))
    W(front,[0.14,0.36,0.64,0.86],0.95,1.0,2.9); s.win(front,0.5,1.15,0.2,2.8,'door')
    W(rear,[0.16,0.38,0.62,0.84],0.95,1.0,2.9)
    for seg in [((-6.3,5.2),(-6.3,-5.2)),((4.8,-5.2),(4.8,5.2))]:
        W(seg,[0.28,0.72],0.95,1.0,2.9); s.win(seg,0.5,0.8,4.9,6.1)
    for u in (-3.9,0.6):  # shed dormers, house front
        s.walls(u-0.75,u+0.75,-4.9,-3.4,4.65,5.85,sides='EWS')
        QUAD([(u-0.9,-5.1,5.95),(u+0.9,-5.1,5.95),(u+0.9,-3.3,6.5),(u-0.9,-3.3,6.5)],mat='roof')
        s.win(((u-0.75,-4.9),(u+0.75,-4.9)),0.5,0.85,4.85,5.7)
    # barn: large doors, hay loft, sparse small windows
    for t in (0.28,0.72):
        P(((4.8,-15.9),(13.0,-15.9)),t,2.9,0.15,3.35,mat='roof',off=0.09); P(((4.8,-15.9),(13.0,-15.9)),t,0.14,0.15,3.35,mat='trim',off=0.11)
        P(((4.8,-15.9),(13.0,-15.9)),t,2.9,3.4,3.65,mat='trim')
    P(((13.0,-15.9),(13.0,-6.2)),0.5,2.7,0.15,3.3,mat='roof',off=0.09)
    P(((13.0,-15.9),(13.0,-6.2)),0.5,1.5,3.9,5.5,mat='roof',off=0.09)        # hay-loft door
    W(((13.0,-6.2),(4.8,-6.2)),[0.3,0.7],0.75,1.7,2.7)
    W(((4.8,-6.2),(4.8,-15.9)),[0.5],0.75,1.7,2.7)
    # ell: door + two windows, small gable window
    s.win(((-16.7,2.9),(-6.3,2.9)),0.5,1.1,0.2,2.7,'door')
    W(((-16.7,2.9),(-6.3,2.9)),[0.2,0.8],0.9,1.1,2.6)
    W(((-6.3,10.4),(-16.7,10.4)),[0.3,0.7],0.9,1.1,2.6)
    s.win(((-16.7,10.4),(-16.7,2.9)),0.5,0.85,1.1,2.6)
    s.win(((-16.7,10.4),(-16.7,2.9)),0.5,0.7,4.1,5.1)
    s.chimney(-1.0,0,6.4,8.2,w=0.9,mat='roof')
    s.band(-6.3,4.8,-5.2,5.2,4.05,4.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.4m (1.5 stories); Overture height 6.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
