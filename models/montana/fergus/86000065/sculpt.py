#!/usr/bin/env python3
"""MANUAL bespoke: First Presbyterian Church, Lewistown (86000065).
Read S7 (inventory form) + Photos pp.1,3,5,7 viewed (2,4,6,8 captions).
Evidence: 1912 cut-stone church + later 1-story Norman-brick wing addition.
Stone: high square sanctuary, intersecting wood-shingle gable roofs (four-
part pyramidal ceiling), 3-story square crenellated bell tower at south
corner, 2 dressed-stone string courses at tower floor lines, end walls
project above roof w/ cut-stone parapets, shouldered/crow-stepped gables,
engaged buttresses w/ dressed weathering caps at setbacks, oculus near
gable apex, cornerstone 1912 from Fifth Ave, all windows Gothic arches w/
splayed dressed jambs + stained leaded glass, dressed cornice+dentils on
flat-roof wing at north corner, exposed rafter ends, recent cut-stone
vestibule on SE wall + stone sign on tower, basement wood windows.
Photos: p.1 SE elevation tower left, gable front, tall Gothic windows,
vestibule entry lower right, flat wing far right; p.3 gable w/ huge pointed
window flanked by narrow lights, oculus, tower behind right; p.5 tower +
side gable, louvered upper tower light, tall lower light; p.7 brick wing:
dark brick 1-story, wide sloped fascia overhang w/ battens, huge steep
truncated shake 'hat' roof (low hip + monitor, S7), random small square
lites SE, vertical casement/fixed fenestration elsewhere, concrete found.
Brick wing S7: Norman brick 1/3 running bond, wood-shake hat roof, undercut
fascia painted boards + vertical battens, plywood soffit.
FOOTPRINT: Overture/OSM whole complex 54.8x51.3m/1009m2, rot 44deg, outline
w/ SE courtyard notch. Zone split INFERRED from outline steps + photos
(flagged): stone sanctuary = SW square u-20.7..-8, v-15.3..-2 (SE front
v=-15.3, tower at its SW/south corner); brick wing = north strip +
east leg u10.5..28,v-11.3..-2 carrying the hat roof (p.7 SE facade);
connecting north strip lower hip. No Overture height; heights photo-scaled.
Local u=NE, v=NW.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'8f8d3afd-1a28-44d2-9aba-97e36e60f71d','version':1,
  'outline':[[-109.4261527,47.0635949],[-109.4262454,47.0636592],[-109.4265717,47.0634412],[-109.4265931,47.063456],[-109.426778,47.0633325],[-109.4266314,47.0632306],[-109.4265801,47.0632649],[-109.4264793,47.0631949],[-109.4263593,47.063275],[-109.4264476,47.0633364],[-109.4264212,47.063354],[-109.4264559,47.0633781],[-109.4263067,47.0634778],[-109.4262198,47.0634175],[-109.4260555,47.0635274],[-109.4261299,47.063579],[-109.4261527,47.0635949]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000065", "8f8d3afd-1a28-44d2-9aba-97e36e60f71d"
ANG = math.radians(44)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def prism(u0, u1, v0, v1, h0, h1, mat, cap=True):
        B.c = T((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0,v0,u1,v0), S(u1,v0,u1,v1), S(u1,v1,u0,v1), S(u0,v1,u0,v0)]:
            B.wall(a, bb, h1, mat, h0, 0)
        if cap:
            B.roof_quad(mat, (T(u0,v0),h1), (T(u1,v0),h1), (T(u1,v1),h1), (T(u0,v1),h1))
        B.c = (0, 0)
    def hip(u0, u1, v0, v1, eave, top, inset, mat="roof"):
        a = [(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
        bb = [(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
        for k in range(4):
            B.roof_quad(mat, (T(*a[k]),eave), (T(*a[(k+1)%4]),eave),
                        (T(*bb[(k+1)%4]),top), (T(*bb[k]),top))
        B.roof_quad(mat, (T(*bb[0]),top), (T(*bb[1]),top), (T(*bb[2]),top), (T(*bb[3]),top))
    def gable(u0, u1, v0, v1, eave, ridge, axis):
        e = 0.35
        if axis == "v":  # ridge along v, gables SE/NW
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u1+e,v0-e),eave), (T(u1+e,v1+e),eave), (T(um,v1+e),ridge), (T(um,v0-e),ridge))
            B.roof_quad("roof", (T(u0-e,v1+e),eave), (T(u0-e,v0-e),eave), (T(um,v0-e),ridge), (T(um,v1+e),ridge))
            for v, sgn in [(v0,-1),(v1,1)]:
                vv = v + sgn*0.42
                g.triangle("wall", P(T(u0,vv),eave), P(T(u1,vv),eave), P(T(um,vv),ridge))
        else:            # ridge along u, gables SW/NE
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-e,v1+e),eave), (T(u1+e,v1+e),eave), (T(u1+e,vm),ridge), (T(u0-e,vm),ridge))
            B.roof_quad("roof", (T(u1+e,v0-e),eave), (T(u0-e,v0-e),eave), (T(u0-e,vm),ridge), (T(u1+e,vm),ridge))
            for u, sgn in [(u0,-1),(u1,1)]:
                uu = u + sgn*0.42
                g.triangle("wall", P(T(uu,v0),eave), P(T(uu,v1),eave), P(T(uu,vm),ridge))
    # ---------- brick wing first (behind/around stone) ----------
    # north connecting strip + west strip + NE block: brick walls (roof mat), fascia, low hip
    for (u0,u1,v0,v1) in [(-26.4,10.5,-2.0,11.3), (-26.4,-20.7,-4.5,-2.0), (10.5,27.9,-2.0,9.3)]:
        prism(u0,u1,v0,v1,0,3.7,"roof",cap=False)
        prism(u0-0.45,u1+0.45,v0-0.45,v1+0.45,3.45,3.95,"trim",cap=False)  # wide fascia overhang
        hip(u0-0.2,u1+0.2,v0-0.2,v1+0.2,3.95,5.7,2.6)
    # east leg with hat roof (p.7)
    prism(10.5,27.9,-11.3,-2.0,0,3.7,"roof",cap=False)
    prism(10.05,28.35,-11.75,-1.55,3.45,3.95,"trim",cap=False)
    hip(10.7,27.7,-11.1,-2.2,3.95,8.1,4.3)   # steep truncated shake hat/monitor
    # brick fenestration: small square lites SE leg (random, p.7), vertical casements elsewhere
    se_leg = S(10.5,-11.3,27.9,-11.3); B.c = T(19,-6)
    for t in (0.14,0.30,0.47,0.63,0.82):
        B.rect(se_leg[0], se_leg[1], t, 0.75, 1.7, 2.55, mullions=0)
    B.rect(se_leg[0], se_leg[1], 0.55, 1.05, 0.1, 2.35, mullions=0)
    east = S(27.9,-11.3,27.9,9.3)
    for t in (0.18,0.38,0.62,0.85):
        B.rect(east[0], east[1], t, 0.85, 1.0, 2.8, mullions=1)
    north = S(27.9,9.3,-6.8,11.3)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90):
        B.rect(north[0], north[1], t, 0.9, 1.0, 2.8, mullions=1)
    court = S(-5.3,-2.0,10.5,-2.0); B.c = T(2,4)
    for t in (0.15,0.38,0.62,0.85):
        B.rect(court[0], court[1], t, 0.9, 1.0, 2.8, mullions=1)
    westb = S(-26.4,11.3,-26.4,-4.5); B.c = T(-23,3)
    for t in (0.2,0.45,0.7,0.88):
        B.rect(westb[0], westb[1], t, 0.9, 1.0, 2.8, mullions=1)
    B.c = (0,0)
    # ---------- stone sanctuary ----------
    SU0,SU1,SV0,SV1,EAVE,RIDGE = -20.7,-8.0,-15.3,-2.0,7.6,12.4
    prism(SU0,SU1,SV0,SV1,0,EAVE,"wall",cap=False)
    # string courses + cornice strips
    for hh in (2.6, 5.2):
        prism(SU0-0.09,SU1+0.09,SV0-0.09,SV1+0.09,hh,hh+0.22,"trim",cap=False)
    prism(SU0-0.16,SU1+0.16,SV0-0.16,SV1+0.16,EAVE-0.35,EAVE,"trim",cap=False)
    gable(SU0,SU1,SV0,SV1,EAVE,RIDGE,"v")
    gable(SU0,SU1,SV0,SV1,EAVE,RIDGE,"u")
    # crow-stepped parapets along SE + NE gable slopes
    for k in range(6):
        f = k/6
        u = SU0 + (SU1-SU0)*f*0.92; h = EAVE + (RIDGE-EAVE)*f
        prism(u, u+1.15, SV0-0.28, SV0+0.05, h-0.5, h+0.28, "wall")
        u2 = SU1 - (SU1-SU0)*f*0.92
        prism(u2-1.15, u2, SV0-0.28, SV0+0.05, h-0.5, h+0.28, "wall")
        v = SV0 + (SV1-SV0)*f*0.92
        prism(SU1-0.05, SU1+0.28, v, v+1.15, h-0.5, h+0.28, "wall")
        v2 = SV1 - (SV1-SV0)*f*0.92
        prism(SU1-0.05, SU1+0.28, v2-1.15, v2, h-0.5, h+0.28, "wall")
    # buttresses: stepped engaged, SE/NE/SW corners + mid-SE
    def buttress(u, v, du, dv):
        for i, (dep, hh) in enumerate([(0.85,2.4),(0.62,4.6),(0.42,6.6)]):
            prism(min(u,u+du*dep)-0.45, max(u,u+du*dep)+0.45,
                  min(v,v+dv*dep)-0.45, max(v,v+dv*dep)+0.45, 0, hh, "wall")
            prism(min(u,u+du*dep)-0.52, max(u,u+du*dep)+0.52,
                  min(v,v+dv*dep)-0.52, max(v,v+dv*dep)+0.52, hh-0.18, hh, "trim", cap=False)
    buttress(SU1-0.4, SV0, 0, -1); buttress(-14.3, SV0, 0, -1)
    buttress(SU1, SV1-0.4, 1, 0); buttress(SU0+0.4, SV0, 0, -1)
    # Gothic windows
    se = S(SU0,SV0,SU1,SV0); B.c = T(-14.3,-8.6)
    for t in (0.42, 0.68):
        B.gothic(se[0], se[1], t, 1.05, 2.1, 6.7)
    B.disc(*S(SU0,SV0-0.42,SU1,SV0-0.42), 0.5, 1.05, 10.3, "accent", 0.1, ring=True)
    for t in (0.30, 0.85):  # basement
        B.rect(se[0], se[1], t, 0.8, 0.45, 1.25, mullions=0)
    ne = S(SU1,SV0,SU1,SV1)
    B.gothic(ne[0], ne[1], 0.5, 2.7, 1.7, 7.1)          # huge pointed window p.3
    for t in (0.16, 0.84):
        B.gothic(ne[0], ne[1], t, 0.85, 2.3, 5.9)
    B.disc(*S(SU1+0.42,SV0,SU1+0.42,SV1), 0.5, 1.05, 10.3, "accent", 0.1, ring=True)
    sw = S(SU0,SV1,SU0,SV0)
    B.gothic(sw[0], sw[1], 0.55, 1.4, 2.0, 6.6)
    B.disc(*S(SU0-0.42,SV1,SU0-0.42,SV0), 0.5, 0.9, 10.2, "accent", 0.1, ring=True)
    nw = S(SU1,SV1,SU0,SV1)
    for t in (0.3, 0.7):
        B.gothic(nw[0], nw[1], t, 1.05, 2.1, 6.5)
    B.c = (0,0)
    # vestibule SE (recent cut stone) + canopy + double doors
    prism(-10.6,-8.2,SV0-1.5,SV0,0,3.1,"wall",cap=False)
    prism(-10.85,-7.95,SV0-1.75,SV0+0.1,3.1,3.35,"trim")
    vest = S(-10.6,SV0-1.5,-8.2,SV0-1.5); B.c = T(-9.4,-14)
    B.rect(vest[0], vest[1], 0.5, 1.7, 0.1, 2.5, mullions=1)
    B.c = (0,0)
    # ---------- crenellated tower, south corner ----------
    TU0,TU1,TV0,TV1,TH = -21.3,-17.1,-15.9,-11.7,13.1
    prism(TU0,TU1,TV0,TV1,0,TH,"wall",cap=False)
    for hh in (4.3, 8.6):  # dressed string courses at floor lines
        prism(TU0-0.14,TU1+0.14,TV0-0.14,TV1+0.14,hh,hh+0.3,"trim",cap=False)
    prism(TU0-0.2,TU1+0.2,TV0-0.2,TV1+0.2,TH-0.4,TH,"trim",cap=False)
    # merlons
    for k in range(5):
        u = TU0 + k*(TU1-TU0)/4.6
        prism(u, u+0.62, TV0-0.12, TV0+0.35, TH, TH+0.75, "wall")
        prism(u, u+0.62, TV1-0.35, TV1+0.12, TH, TH+0.75, "wall")
        v = TV0 + k*(TV1-TV0)/4.6
        prism(TU0-0.12, TU0+0.35, v, v+0.62, TH, TH+0.75, "wall")
        prism(TU1-0.35, TU1+0.12, v, v+0.62, TH, TH+0.75, "wall")
    prism(TU0,TU1,TV0,TV1,TH-0.15,TH+0.05,"roof")  # tower cap inside parapet
    tse = S(TU0,TV0,TU1,TV0); B.c = T(-19.2,-13.8)
    B.gothic(tse[0], tse[1], 0.5, 0.85, 3.0, 7.6)       # tall lower light
    B.gothic(tse[0], tse[1], 0.5, 0.75, 9.6, 12.2)      # louvered upper light
    B.rect(tse[0], tse[1], 0.5, 0.9, 0.5, 1.7, mullions=0)  # stone sign zone
    tsw = S(TU0,TV1,TU0,TV0)
    B.gothic(tsw[0], tsw[1], 0.5, 0.85, 3.0, 7.6)
    B.gothic(tsw[0], tsw[1], 0.5, 0.75, 9.6, 12.2)
    tne = S(TU1,TV0,TU1,TV1)
    B.gothic(tne[0], tne[1], 0.5, 0.75, 9.6, 12.2)
    B.c = (0,0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "First Presbyterian Church", GERS, B,
        [0.72,0.64,0.52,1], [0.42,0.30,0.24,1], [0.16,0.20,0.26,1], 7.6, 13.85,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Cut-stone sanctuary eave 7.6m cross-gable ridge 12.4m, crenellated tower 13.85m to merlons (photo-scaled, no Overture height), crow-stepped gables, buttresses, Gothic stained glass, SE vestibule; Norman-brick wing 3.7m w/ wide fascia + steep truncated shake hat to 7.9m. Footprint is whole complex; stone/brick zone split inferred from outline steps+photos, flagged. No generator, no photo textures.",
        texture="stone")
