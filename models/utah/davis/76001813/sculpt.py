#!/usr/bin/env python3
"""Bountiful Tabernacle (Main and Centre Sts., Bountiful). Evidence: 1851-63 chapel rectangle 40x80 ft, portico over front (west) entrance, small rear utility room, stone foundation, adobe walls plaster/stucco, single centered inset tower capped by five spires, shingled medium-pitch gable, boxed returned cornice, decorated frieze, each side wall 3 large 3-sash recessed windows with capstone lintels + basement windows, front 2 half-round ventilators, 2 entrance doors under portico following main gable line on 6 fluted wood columns, front stairs; 1925 north wing + 1957 rear wing integrated style. Photos p.1 viewed (front + tower/five spires). Merged complex trace: chapel+portico+tower at full scale in west/center, additions as lower masses, trace not filled as one mass.
MATCH: Named candidate 'Bountiful Tabernacle' score 115, 0.0 m, 2681 m2 merged complex; accepted, documented chapel modelled within trace.
Frame u at ANG=0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never NRHP point. No procedural generator; explicit dimensions
from nomination Section 7/photos, sculpt_lib primitives only. Stages:
massing() / openings() / materials(); build() = final candidate."""
import math, sys
from pathlib import Path
REF = "76001813"; NAME = 'Bountiful Tabernacle'; GERS = "9b80e740-8bcc-414d-a901-ec6bc69df57e"
ANG = 0; EAVE = 7.2; TOTAL = 20.0
WALL = [0.88, 0.84, 0.75, 1]; ROOF = [0.46, 0.39, 0.32, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "ashlar"
ANCHOR = (-111.87921983170733, 40.88885856341463)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8795834, 40.8888187], [-111.8795834, 40.8887971], [-111.879389, 40.888797], [-111.879389, 40.8887813], [-111.879394, 40.8887813], [-111.879394, 40.8887318], [-111.8793941, 40.8886734], [-111.8793612, 40.8886734], [-111.8793613, 40.8885573], [-111.8792969, 40.8885572], [-111.8792358, 40.8885572], [-111.8792357, 40.8886424], [-111.8790431, 40.8886423], [-111.8790432, 40.8885732], [-111.8789791, 40.8885732], [-111.8789152, 40.8885732], [-111.878915, 40.8887056], [-111.8788642, 40.8887056], [-111.8788642, 40.8887518], [-111.8788641, 40.888796], [-111.878864, 40.8889258], [-111.878864, 40.8889697], [-111.8788639, 40.8890203], [-111.8789118, 40.8890203], [-111.8789117, 40.8891321], [-111.8789755, 40.8891322], [-111.8790392, 40.8891322], [-111.8790393, 40.889083], [-111.8792331, 40.8890831], [-111.8792331, 40.8891515], [-111.8792904, 40.8891515], [-111.8793579, 40.8891515], [-111.879358, 40.8890556], [-111.8793931, 40.8890557], [-111.8793931, 40.8889955], [-111.8793932, 40.8889437], [-111.8793932, 40.888934], [-111.8795833, 40.8889341], [-111.8795833, 40.8889108], [-111.879613, 40.8889108], [-111.8796131, 40.8888187], [-111.8795834, 40.8888187]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000002a000000b0462c184bf85bc06049a8cfc4714440b0462c184bf85bc0cba3761ac471444094ddcce847f85bc036e49f19c471444094ddcce847f85bc0ef65ec95c37144401d93c5fd47f85bc0ef65ec95c37144401d93c5fd47f85bc026f5aff6c1714440e7f230fe47f85bc09ee9ca0cc0714440c4d7327447f85bc09ee9ca0cc07144408e379e7447f85bc0a00fe03ebc714440593e816646f85bc00b50093ebc7144403c9e3b6645f85bc00b50093ebc714440713ed06545f85bc063ebbe08bf7144409191fd3d42f85bc0ce2be807bf7144405bf1683e42f85bc0110d41c4bc71444085178e3141f85bc0110d41c4bc71444044fd892540f85bc0110d41c4bc714440b03db32440f85bc0d3e2e71ac17144400328a14f3ff85bc0d3e2e71ac17144400328a14f3ff85bc06da1759ec271444039c8354f3ff85bc066683c11c47144406e68ca4e3ff85bc00bc91352c87144406e68ca4e3ff85bc0455156c2c9714440a4085f4e3ff85bc074fdcc6acb7144406244471740f85bc074fdcc6acb71444098e4db1640f85bc072a9a514cf7144400e9f742241f85bc007697c15cf714440baf9a12d42f85bc007697c15cf71444085590d2e42f85bc0fc36c478cd714440e283e85a45f85bc091f69a79cd714440e283e85a45f85bc03cd862b7cf714440f4eb3d4b46f85bc03cd862b7cf714440ac7e5b6647f85bc03cd862b7cf71444076dec66647f85bc0af29eb92cc714440ff34fff947f85bc044e9c193cc714440ff34fff947f85bc04565c39aca714440c9946afa47f85bc01cbe3be8c8714440c9946afa47f85bc0b726dd96c8714440e5e6c0174bf85bc04ce6b397c8714440e5e6c0174bf85bc0d5873fd4c7714440bc0853944bf85bc0d5873fd4c77144408668be944bf85bc06049a8cfc4714440b0462c184bf85bc06049a8cfc4714440", *ANCHOR)
T, _th = uv_transform(ANG)
_loc = [(x * math.cos(_th) + y * math.sin(_th), -x * math.sin(_th) + y * math.cos(_th))
        for x, y in PTS]
U0 = min(p[0] for p in _loc); U1 = max(p[0] for p in _loc)
V0 = min(p[1] for p in _loc); V1 = max(p[1] for p in _loc)
CU = (U0 + U1) / 2; CV = (V0 + V1) / 2; Wd = U1 - U0; Dp = V1 - V0

def R(a, b, c, d):
    return {"S": ((a, c), (b, c)), "N": ((b, d), (a, d)),
             "E": ((b, c), (b, d)), "W": ((a, d), (a, c))}
def W(s, seg, ts, w, h0, h1, kind="rect"):
    for t in ts: s.win(seg, t, w, h0, h1, kind)
def vol(s, a, b, c, d, eave, ridge=None, axis="u", hip=False, inset=2.6, over=0.35):
    s.walls(a, b, c, d, 0, eave)
    if ridge:
        if hip: s.roof_hip(a, b, c, d, eave, ridge, inset, over=over)
        else: s.roof_gable(a, b, c, d, eave, ridge, axis=axis, over=over)
def flat(s, a, b, c, d, h):
    s.walls(a, b, c, d, 0, h)
    s.box(a - 0.12, b + 0.12, c - 0.12, d + 0.12, h - 0.28, h, "roof")
    s.band(a, b, c, d, h - 0.55, h, off=0.1)
def porch(s, a, b, c, d, deck, roofh, edge, cols, hip=True):
    s.box(a, b, c, d, 0, deck, "trim")
    for i in range(cols):
        t = i / max(1, cols - 1)
        u = a + 0.3 + (b - a - 0.6) * t; v = c + 0.3 + (d - c - 0.6) * t
        if edge == "S": s.column(u, c + 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "N": s.column(u, d - 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "W": s.column(a + 0.28, v, deck, roofh - 0.32, 0.11)
        else: s.column(b - 0.28, v, deck, roofh - 0.32, 0.11)
    if hip: s.roof_hip(a, b, c, d, roofh - 0.32, roofh + 0.55,
                       min(1.3, abs(b - a) / 3, abs(d - c) / 1.6), over=0.3)
    else: s.roof_gable(a, b, c, d, roofh - 0.32, roofh + 0.75, axis=("u" if edge in "EW" else "v"), over=0.3)

def new_sculptor():
    if not getattr(Builder, "_ut11_panelized", False):
        install_panelization(Builder, [True, 2.4]); Builder._ut11_panelized = True
    return UVSculptor(PTS, T, _th, gable_panel_step=2.2)

def massing(s):
    a,b,c,d=U0+17.0,U0+41.4,CV-6.1,CV+6.1
    vol(s,a,b,c,d,7.2,11.6,axis="u",over=0.3)  # stage-5 chapel full scale, additions subordinate
    vol(s,U0+27.0,U1-11.0,CV+6.1,V1-5.0,2.9,4.3,hip=True,inset=3.4,over=0.25)
    vol(s,U0+30.0,U1-9.0,V0+6.0,CV-6.1,2.9,4.3,hip=True,inset=3.4,over=0.25)
    s.walls(a+0.4,a+5.6,CV-2.6,CV+2.6,7.2,13.4)
    s.walls(a+0.9,a+5.1,CV-2.1,CV+2.1,13.4,15.8)
    s.cone(a+3.0,CV,1.85,15.8,20.6,seg=8)  # tower + center spire enlarged
    for du,dv in [(-1.7,-1.7),(-1.7,1.7),(1.7,-1.7),(1.7,1.7)]:
     s.cone(a+3.0+du*1.18,CV+dv*1.18,0.78,13.4,18.0,seg=6)  # four corner spires, full scale
    porch(s,a-3.8,a,c+0.2,d-0.2,0.9,6.6,"W",6,hip=False)  # portico enlarged
    s.roof_gable(a-3.8,a,c+0.2,d-0.2,6.6,10.2,axis="u",over=0.35)

def openings(s):
    a,b,c,d=U0+17.0,U0+41.4,CV-6.1,CV+6.1; g=R(a,b,c,d)
    for side in ["S","N"]:
     W(s,g[side],[0.22,0.5,0.78],2.6,1.5,6.2,"arch")  # large 3-sash side windows
     W(s,g[side],[0.22,0.5,0.78],1.5,0.25,1.25)
    W(s,g["W"],[0.38,0.62],1.6,0.9,3.9,"door")
    W(s,g["W"],[0.5],1.3,5.2,6.5,"arch")
    W(s,((a+0.8,CV-2.2),(a+0.8,CV+2.2)),[0.5],1.2,9.2,12.4,"arch")
    W(s,g["E"],[0.3,0.5,0.7],1.5,1.7,5.4,"arch")
    e=R(U0+27.0,U1-11.0,CV+6.1,V1-5.0)
    W(s,e["N"],[0.12,0.28,0.44,0.6,0.76,0.9],1.25,1.1,3.6)
    W(s,e["E"],[0.25,0.5,0.75],1.25,1.1,3.6)
    f=R(U0+30.0,U1-9.0,V0+6.0,CV-6.1)
    W(s,f["S"],[0.12,0.28,0.44,0.6,0.76,0.9],1.25,1.1,3.6)
    W(s,f["E"],[0.25,0.5,0.75],1.25,1.1,3.6)

def materials(s):
    a,b,c,d=U0+17.0,U0+41.4,CV-6.1,CV+6.1
    s.band(a,b,c,d,0.0,0.9); s.band(a,b,c,d,6.55,7.2)
    s.band(a+0.8,a+5.2,CV-2.2,CV+2.2,12.8,13.2)
    s.brackets(((a,c),(b,c)),7.15,16); s.brackets(((b,d),(a,d)),7.15,16)
    s.steps(((a-3.2,d-0.4),(a-3.2,c+0.4)),0.5,4.2,0.9,5)

def build():
    s = new_sculptor(); massing(s); openings(s); materials(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Chapel eave 7.2/ridge 11.0 m (40x80 ft plan), tower belfry 15.4, center spire 20.0 m, corner spires 17.4 m from photo.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=3))
if __name__ == "__main__":
    main()
