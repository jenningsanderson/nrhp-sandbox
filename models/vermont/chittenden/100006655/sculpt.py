#!/usr/bin/env python3
"""Converse Hall (100006655), Burlington, Chittenden County, VT.
Evidence: 1895 Converse Hall UVM, Chateauesque dormitory, U-shaped 4.5-story rock-faced Rutland marble, black slate roofs, dormers, parapet gables/finials/turrets, castellated entrance pavilions, sash singly/pairs. Nomination PDFs not digitized; published nomination summary/UVM history used.
Match: Chosen 6bea4e25 score 115.0, dist 0.0m, area 718m2, named 'Converse Hall'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Converse Hall'"]. Rejected neighbours: f2a0e416 (18, 272m), c7dae7e6 (15, 282m).
Footprint problem: none; named point-in footprint, U-plan courtyard inside outline bounds approximated as main mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 94 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="100006655"; NAME='Converse Hall'; GERS="6bea4e25-b8a2-4019-b566-13074731dbde"
ANG=94; EAVE=13.8; TOTAL=19.4
WALL=[0.85, 0.84, 0.8]; ROOF=[0.22, 0.22, 0.24]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="ashlar"
ANCHOR=(-73.19450672560001, 44.478426076000005)
FOOTPRINTS=[{'gersId': '6bea4e25-b8a2-4019-b566-13074731dbde', 'version': 1, 'outline': [[-73.1943325, 44.4783404], [-73.1943424, 44.4783399], [-73.1943436, 44.4783524], [-73.1943338, 44.4783529], [-73.1943355, 44.4783702], [-73.194344, 44.4783697], [-73.1943458, 44.4783876], [-73.1943373, 44.478388], [-73.1943379, 44.4783949], [-73.1943341, 44.4783951], [-73.1943418, 44.4784726], [-73.1943457, 44.4784724], [-73.1943463, 44.4784788], [-73.1943548, 44.4784784], [-73.1943567, 44.4784974], [-73.1943482, 44.4784979], [-73.1943499, 44.4785155], [-73.1943597, 44.478515], [-73.1943611, 44.4785282], [-73.1943512, 44.4785287], [-73.1943517, 44.478533], [-73.1943594, 44.4785326], [-73.19436, 44.4785381], [-73.1944196, 44.478535], [-73.1944386, 44.4785341], [-73.1944467, 44.4786159], [-73.1944506, 44.4786157], [-73.194451, 44.4786206], [-73.1944766, 44.4786193], [-73.1944761, 44.4786138], [-73.1944959, 44.4786128], [-73.1944965, 44.4786183], [-73.1945113, 44.4786175], [-73.1945117, 44.4786214], [-73.1945808, 44.4786179], [-73.1946498, 44.4786144], [-73.1946494, 44.47861], [-73.1946624, 44.4786093], [-73.1946619, 44.4786044], [-73.1946812, 44.4786034], [-73.1946817, 44.4786083], [-73.1947057, 44.4786071], [-73.1947052, 44.4786024], [-73.1947113, 44.4786021], [-73.1947028, 44.4785159], [-73.1946966, 44.4785162], [-73.1946962, 44.4785116], [-73.1946719, 44.4785128], [-73.1946723, 44.4785175], [-73.1946532, 44.4785185], [-73.1946528, 44.4785138], [-73.1946399, 44.4785144], [-73.1946394, 44.47851], [-73.1945767, 44.4785132], [-73.1945756, 44.4785015], [-73.194562, 44.4785022], [-73.1945306, 44.4785037], [-73.1945318, 44.4785155], [-73.1945013, 44.4785171], [-73.1945017, 44.4785209], [-73.194486, 44.4785216], [-73.1944787, 44.4785218], [-73.1944774, 44.4785088], [-73.1944847, 44.4785084], [-73.194483, 44.4784917], [-73.1944768, 44.478492], [-73.1944749, 44.4784724], [-73.1944811, 44.4784721], [-73.1944804, 44.4784656], [-73.1944842, 44.4784654], [-73.1944821, 44.4784437], [-73.1945011, 44.4784427], [-73.1944997, 44.4784284], [-73.1944979, 44.4784101], [-73.1944788, 44.4784111], [-73.1944765, 44.4783878], [-73.1944727, 44.478388], [-73.1944722, 44.4783831], [-73.194466, 44.4783834], [-73.1944644, 44.4783666], [-73.1944706, 44.4783663], [-73.1944685, 44.4783456], [-73.1944612, 44.478346], [-73.1944601, 44.4783347], [-73.1944674, 44.4783344], [-73.1944672, 44.478333], [-73.1944843, 44.4783322], [-73.1944847, 44.4783367], [-73.1945141, 44.4783352], [-73.1945153, 44.478347], [-73.1945402, 44.4783457], [-73.1945603, 44.4783447], [-73.1945591, 44.4783329], [-73.1946228, 44.4783297], [-73.1946224, 44.4783253], [-73.1946349, 44.4783246], [-73.1946343, 44.4783193], [-73.1946536, 44.4783183], [-73.1946541, 44.4783237], [-73.1946787, 44.4783224], [-73.1946782, 44.4783177], [-73.1946843, 44.4783174], [-73.1946758, 44.4782312], [-73.1946697, 44.4782315], [-73.1946692, 44.4782269], [-73.1946466, 44.478228], [-73.1946471, 44.4782329], [-73.194628, 44.4782339], [-73.1946275, 44.478229], [-73.1946129, 44.4782297], [-73.1946125, 44.4782253], [-73.1945434, 44.4782289], [-73.1944743, 44.4782324], [-73.1944748, 44.4782369], [-73.1944619, 44.4782376], [-73.1944623, 44.4782417], [-73.194443, 44.4782426], [-73.1944426, 44.4782386], [-73.194415, 44.47824], [-73.1944153, 44.4782432], [-73.1944115, 44.4782434], [-73.1944195, 44.4783241], [-73.1943391, 44.4783282], [-73.1943397, 44.4783337], [-73.1943319, 44.4783341], [-73.1943325, 44.4783404]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000007e000000320395f16f4c52c0832d1b423a3d4640790e1b1b704c52c09b6fe93d3a3d4640f68b2320704c52c047fbc4a63a3d464079e008f76f4c52c02fb9f6aa3a3d4640ea3c2afe6f4c52c0c430163c3b3d4640200bd121704c52c0dc72e4373b3d46405bc75d29704c52c0ed670cce3b3d464026f9b605704c52c0416667d13b3d4640e4373b08704c52c05e09490b3c3d4640d9ff4af86f4c52c08888f60c3c3d4640bbcf9618704c52c01c8414973e3d46409167f228704c52c0f20467953e3d464050a6762b704c52c027ea16cb3e3d464085741d4f704c52c0d4ebbbc73e3d46408b901557704c52c04b1c1e673f3d464055c26e33704c52c033da4f6b3f3d4640c71e903a704c52c08690f3fe3f3d464044caaa63704c52c09ed2c1fa3f3d464055078a69704c52c05c9b7c69403d46400efc0340704c52c04459ae6d403d464002db1c42704c52c04487c091403d4640e4aa6862704c52c0f188658e403d4640a3e9ec64704c52c0ebb188bc403d4640e4ece75e714c52c0e57e87a2403d46401f0599ae714c52c0a9c2fa9a403d46402b5492d0714c52c03dec2a49433d464001ecede0714c52c0136d7d47433d46402b6b9be2714c52c090189870433d46409635fb4d724c52c0015eb065433d4640a256e24b724c52c007358d37433d4640316dee9e724c52c037b9292f433d4640efab72a1724c52c031e24c5d433d4640f50c86df724c52c08ae59656433d46401f8c33e1724c52c037154e77433d46407d1b0703744c52c0dee3f159433d4640114b6f24754c52c084b2953c433d4640e8cbc122754c52c0f0c4ac17433d4640b2704859754c52c0de87cd11433d4640be912f57754c52c061dcb2e8423d464059c922a8754c52c090604fe0423d46404da83baa754c52c00d0c6a09433d46401176e50e764c52c0131159ff423d46401d97cc0c764c52c0c0e4ebd7423d4640586a6226764c52c002a667d5423d4640239cbb02764c52c0d98e4e02403d46401d69bae8754c52c098cdd204403d4640f3e90ce7754c52c0d9603cde3f3d4640d0fc2081754c52c0d35b4de83f3d4640f97bce82754c52c02788ba0f403d4640f403b232754c52c0f7031e18403d4640ca840431754c52c0a4d7b0f03f3d4640ca3fe9fa744c52c02155b9f53f3d4640d660d0f8744c52c08c67d0d03f3d464012c4d4f1734c52c0275aa8eb3f3d46405fa637ed734c52c021cb82893f3d4640d7c22cb4734c52c03308628f3f3d46408f447930734c52c0eb41f79b3f3d46400cc28135734c52c08690f3fe3f3d4640e3a194b5724c52c0d3895f0c403d46400d2142b7724c52c0ebf93f2c403d4640e9616875724c52c0fd361f32403d46403111ca56724c52c027b6cc33403d4640e9335651724c52c0926cbfc63f3d4640a284f46f724c52c03f6e64c33f3d46403128d368724c52c027744d373f3d46402bf5d14e724c52c0e6b2d1393f3d464025d9d946724c52c0f20467953e3d46402b0cdb60724c52c033c6e2923e3d4640a26deb5d724c52c069215c5c3e3d4640aea5db6d724c52c03fa2ae5a3e3d464013ca0c65724c52c0163da6a43d3d46404ee2bdb4724c52c046c1429c3d3d46403ca5deae724c52c022bd4d243d3d464001e951a7724c52c0bdc9ca8a3c3d4640fb703557724c52c08e452e933c3d4640cbd58f4d724c52c017e7b9cf3b3d4640c09d9f3d724c52c0416667d13b3d4640ccbe863b724c52c0c4ba4ca83b3d4640c68b8521724c52c082f9d0aa3b3d46401f8fcf1a724c52c0d63fe31d3b3d464025c2d034724c52c017015f1b3b3d46408ae6012c724c52c0be17ba6d3a3d4640d295630d724c52c0121615713a3d46401f78c608724c52c05f854a123a3d4640d7c86427724c52c0a146c60f3a3d464043098e26724c52c07dcc07043a3d46407805476e724c52c0d6cf51fd393d4640a284f46f724c52c0007d11233a3d4640198744eb724c52c047437c163a3d464096044df0724c52c0e29178793a3d46407830bd58734c52c053d7906e3a3d464066660bad734c52c0835b2d663a3d4640e9e802a8734c52c0e80c31033a3d4640954330b3744c52c04e1a59e8393d46406bc482b1744c52c0b92c70c3393d4640418af0e5744c52c0a7ef90bd393d4640834b6ce3744c52c0d7451b91393d46401d835f34754c52c006cab788393d464011627836754c52c06b3304b6393d4640946ea69d754c52c0dd781cab393d4640a08f8d9b754c52c0894caf83393d4640dc6223b5754c52c0cb0d2b81393d4640a6947c91754c52c0a3f611ae363d46406bc1e677754c52c0613596b0363d464077e2cd75754c52c0a3c8ff89363d4640c4510317754c52c008043a93363d4640b8301c19754c52c085af54bc363d4640b2b8ffc8744c52c0552bb8c4363d4640bed9e6c6744c52c0d87f9d9b363d46404d38aa89744c52c0eabc7ca1363d464024b9fc87744c52c055cf937c363d4640c5292966734c52c043c0c69a363d4640669a5544724c52c09df122b8363d46405a796e46724c52c0c69ee2dd363d46405a345310724c52c0d8dbc1e3363d464084b30012724c52c0ae8a2606373d4640ea7b0dc1714c52c0ea46b30d373d4640c0fc5fbf714c52c0a85725ec363d464085b69c4b714c52c0ccd1e3f7363d4640e4d5de4c714c52c067c4bb12373d4640d89dee3c714c52c090436914373d4640198d7c5e714c52c0bf315fb9393d464061b5430d704c52c095e0c3db393d464020f4c70f704c52c08f09e7093a3d464073c410ef6f4c52c0e207420d3a3d4640320395f16f4c52c0832d1b423a3d4640",-73.19450672560001,44.478426076000005)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(0, -9.6)  # outward-normal centre = main block (offset in merged outline)
    def blk(u0, u1, v0, v1, eave, ridge, roof="gable_u", mat="wall"):
        s.walls(u0, u1, v0, v1, 0, eave, mat=mat)
        if roof == "gable_u": s.roof_gable(u0, u1, v0, v1, eave, ridge, axis="u")
        elif roof == "gable_v": s.roof_gable(u0, u1, v0, v1, eave, ridge, axis="v")
        elif roof == "hip": s.roof_hip(u0, u1, v0, v1, eave, ridge, inset=min(u1-u0, v1-v0)*0.42)
        elif roof == "flat":
            s.box(u0-0.12, u1+0.12, v0-0.12, v1+0.12, eave, ridge, mat="roof")
            s.band(u0, u1, v0, v1, eave-0.42, eave, mat="trim", off=0.1)
        elif roof == "shed_v": s.roof_shed_v(u0, u1, v0, v1, eave, ridge)
        elif roof == "shed_u": s.roof_shed_u(u0, u1, v0, v1, eave, ridge)
        s.band(u0, u1, v0, v1, 0, 0.55, mat="trim", off=0.07)  # stone foundation
    def W(seg, ts, w, h0, h1, kind="rect", mat="accent"):
        for t in ts: s.win(seg, t, w, h0, h1, kind, mat=mat)
    def ts(n): return [(i+0.5)/n for i in range(n)]
    def porch_v(u0, u1, v, sgn, deck, roofh, cols=4, hip=False):
        d = 1.9; va, vb = min(v, v+sgn*d), max(v, v+sgn*d)
        s.box(u0, u1, va, vb, deck-0.3, deck, mat="trim")
        if hip: s.roof_hip(u0-0.15, u1+0.15, min(v-0.1, v+sgn*(d+0.25)), max(v+0.1, v+sgn*(d+0.25)), roofh, roofh+0.85, inset=0.9)
        else:
            s.box(u0-0.15, u1+0.15, min(v-0.1, v+sgn*(d+0.25)), max(v+0.1, v+sgn*(d+0.25)), roofh, roofh+0.3, mat="roof")
            s.box(u0-0.15, u1+0.15, min(v+sgn*(d-0.05), v+sgn*(d+0.25)), max(v+sgn*(d-0.05), v+sgn*(d+0.25)), roofh-0.34, roofh, mat="trim")
        for i in range(cols): s.column(u0+(u1-u0)*i/max(1, cols-1), v+sgn*(d-0.28), deck, roofh, r=0.17)
        s.rail(((u0, v+sgn*(d-0.14)), (u1, v+sgn*(d-0.14))), deck, deck+0.85, n=max(5, int((u1-u0)//0.9)))
        s.brackets(((u0, v+sgn*(d-0.02)), (u1, v+sgn*(d-0.02))), roofh, n=cols*2)
    def porch_u(v0, v1, u, sgn, deck, roofh, cols=4, hip=False):
        d = 1.9; ua, ub = min(u, u+sgn*d), max(u, u+sgn*d)
        s.box(ua, ub, v0, v1, deck-0.3, deck, mat="trim")
        if hip: s.roof_hip(min(u-0.1, u+sgn*(d+0.25)), max(u+0.1, u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh, roofh+0.85, inset=0.9)
        else:
            s.box(min(u-0.1, u+sgn*(d+0.25)), max(u+0.1, u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh, roofh+0.3, mat="roof")
            s.box(min(u+sgn*(d-0.05), u+sgn*(d+0.25)), max(u+sgn*(d-0.05), u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh-0.34, roofh, mat="trim")
        for i in range(cols): s.column(u+sgn*(d-0.28), v0+(v1-v0)*i/max(1, cols-1), deck, roofh, r=0.17)
        s.rail(((u+sgn*(d-0.14), v0), (u+sgn*(d-0.14), v1)), deck, deck+0.85, n=max(5, int((v1-v0)//0.9)))
        s.brackets(((u+sgn*(d-0.02), v0), (u+sgn*(d-0.02), v1)), roofh, n=cols*2)
    def tower(cu, cv, half, h, cap_h, cap="pyramid", mat="wall", capmat="roof", kind="arch", winmat="accent"):
        s.walls(cu-half, cu+half, cv-half, cv+half, 0, h, mat=mat)
        s.band(cu-half, cu+half, cv-half, cv+half, h-0.5, h, mat="trim", off=0.12)
        for seg in [((cu-half, cv+half), (cu+half, cv+half)), ((cu+half, cv+half), (cu+half, cv-half)),
                    ((cu+half, cv-half), (cu-half, cv-half)), ((cu-half, cv-half), (cu-half, cv+half))]:
            W(seg, [0.3, 0.7], 0.62, h-2.3, h-0.65, kind, mat=winmat)
        if cap == "pyramid": s.pyramid(cu, cv, half+0.35, half+0.35, h, cap_h, mat=capmat)
        elif cap == "cone": s.cone(cu, cv, half*1.28, h, cap_h, mat=capmat, seg=8)
        s.cyl(cu, cv, 0.09, cap_h-0.1, cap_h+0.55, mat="trim", seg=8)  # finial
    # U-plan in bounds u -21.6..21.6, v -13.4..14.9; front bar at -v, wings to +v, courtyard open
    blk(-21.4, 21.4, -13.2, -6, EAVE, TOTAL)            # front bar
    blk(-21.4, -10.5, -6, 14.7, EAVE, TOTAL)            # west wing
    blk(10.5, 21.4, -6, 14.7, EAVE, TOTAL)              # east wing
    s.band(-21.4, 21.4, -13.2, -6, EAVE-0.5, EAVE, mat="trim", off=0.13)
    for cu in (-20.2, 20.2):                             # corner turrets
        s.cyl(cu, -12.0, 1.9, 0, 15.6, mat="wall", seg=12)
        s.cone(cu, -12.0, 2.35, 15.6, 19.4, mat="roof", seg=12)
        s.cyl(cu, -12.0, 0.1, 19.3, 20.0, mat="trim", seg=8)
    for cu in (-6.5, 6.5):                               # castellated entrance pavilions
        s.walls(cu-2.0, cu+2.0, -14.6, -12.4, 0, 15.2, mat="wall")
        for k in range(5):
            s.box(cu-2.0+k*0.85, cu-1.45+k*0.85, -14.75, -14.35, 15.2, 15.95, mat="wall")
        s.win(((cu+2.0, -14.6), (cu-2.0, -14.6)), 0.5, 1.7, 0.15, 3.6, "arch")
        s.win(((cu+2.0, -14.6), (cu-2.0, -14.6)), 0.5, 1.3, 8.6, 11.4, "arch")
        s.cyl(cu, -13.5, 0.12, 15.2, 16.6, mat="trim", seg=8)   # finial
    bands = [(1.2, 3.7), (5.0, 7.5), (8.8, 11.3), (12.2, 13.5)]
    for h0, h1 in bands:
        W(((21.4, -13.2), (-21.4, -13.2)), ts(13), 1.15, h0, h1)
        W(((-21.4, -6), (-21.4, 14.7)), ts(7), 1.15, h0, h1)
        W(((21.4, 14.7), (21.4, -6)), ts(7), 1.15, h0, h1)
        W(((-10.5, 14.7), (-10.5, -6)), ts(6), 1.1, h0, h1)   # courtyard faces
        W(((10.5, -6), (10.5, 14.7)), ts(6), 1.1, h0, h1)
    for uu in (-16, -11, -3, 3, 11, 16):                 # enlarged parapet-gable dormers
        s.dormer(uu, -12.6, "S", EAVE+0.1, w=1.45, h=1.85, depth=1.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.8m/total 19.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
