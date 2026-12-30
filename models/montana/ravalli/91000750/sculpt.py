#!/usr/bin/env python3
"""MANUAL bespoke: Lockridge House (91000750), Stevensville, 1908.
TEXT-ONLY: Photos PDF is NPS not-digitized placeholder and the 7-page
Text PDF contains no photographs - sculpted from Section 7 alone, labeled.
Section 7: one-story vernacular pyramidal cottage, two intersecting
masses - rectangular main block capped by steep truncated pyramidal roof
with central chimney, projecting gabled wing at rear (west); entirely
ashlar-faced cast concrete blocks on matching daylight basement. East
(front) facade symmetrical square massing spanned by open projecting
porch, low hipped roof on square wooden posts, square-rail balustrade,
central glazed entry door flanked by symmetrical 20-light rectangular
windows; stone planters by sidewalk (not modeled). South: 2 double-hung
1/1 on main block; enclosed clapboard sun porch with gabled roof along
rear wing, 6 single-pane leaded-border windows across south wall, 2 west,
modern deck rear (deck not modeled). West: 2 original 1/1 now into sun
porch, central rear doorway, clapboard gabled cellar entrance at south
corner of west concrete wall. North: irregular 1/1 singly + pair on main
block, fixed 20-pane light in gable wing, 2 cellar windows in foundation.
Garage + log guest house are separate outbuildings, NOT modeled.
FOOTPRINT/IDENTITY FLAG (MAJOR): match is low-confidence/provisional;
OSM polygon is an irregular L 17.5x15.6m that does not cleanly decompose
into square main block + narrower rear wing (east leg 6.0x10.9m, west leg
11.1x15.0m). Model fits the Section-7 form into the polygon: main block
+ east porch in the east leg, rear gable wing + south sun porch in the
west leg; if the join is wrong this is the evidence form at the matched
footprint, not a verified portrait. Heights estimated from form:
main eave 3.5m, truncated pyramid top 7.3m, chimney 8.3m (Overture ML
eave 5.15m/total 9.4m not adopted - ML height likely includes roof).
Plan: x east (front), y north, footprint centroid origin.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'c68d1f25-40e2-423a-8786-65323309c82f','version':2,
  'outline':[[-114.0964152,46.5101497],[-114.096475,46.5101538],[-114.0964931,46.5100276],[-114.0963484,46.5100178],[-114.0963432,46.5100543],[-114.0962794,46.51005],[-114.0962652,46.5101487],[-114.0964139,46.5101588],[-114.0964152,46.5101497]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000750", "c68d1f25-40e2-423a-8786-65323309c82f"
EAVE, PYR_TOP, CHIM = 3.5, 7.3, 8.3
# main block (east leg) and porch
MX0, MX1, MY0, MY1 = 1.6, 7.55, -4.35, 6.15
PX1 = 8.95                      # porch east edge (inside footprint x<=9.08)
# rear gable wing (west leg, north portion) + sun porch (south portion)
WX0, WX1, WY0, WY1 = -7.9, 1.7, -2.2, 4.6
SX0, SX1, SY0, SY1 = -7.6, 1.4, -7.55, -2.2

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main concrete-block mass ---
    m_e = ([MX1, MY0], [MX1, MY1]); m_n = ([MX1, MY1], [MX0, MY1])
    m_s = ([MX0, MY0], [MX1, MY0]); m_w = ([MX0, MY1], [MX0, MY0])
    for seg in (m_e, m_n, m_s, m_w):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.8, "trim", 0.05)        # daylight basement
    # steep truncated pyramidal roof (mansard frustum to flat cap)
    B.mansard_rect(MX0-0.28, MX1+0.28, MY0-0.28, MY1+0.28, EAVE, PYR_TOP, 2.55, mat="roof")
    B.chimney((MX0+MX1)/2, (MY0+MY1)/2, PYR_TOP-0.4, CHIM, w=0.75, mat="wall")  # central chimney
    # east front: central glazed door + symmetrical 20-light windows
    B.door(m_e[0], m_e[1], 0.5, w=1.05, h0=0.85, h1=2.95, transom=False)
    for t in (0.22, 0.78):
        B.rect(m_e[0], m_e[1], t, 1.55, 1.25, 2.95, mullions=3)   # 20-light fixed
    # south main: 2 double-hung 1/1 symmetrical
    for t in (0.3, 0.7):
        B.rect(m_s[0], m_s[1], t, 0.95, 1.35, 2.95, mullions=0)
    # north main: 1/1 singly + pair, 2 cellar windows in foundation
    for t in (0.22, 0.58, 0.74):
        B.rect(m_n[0], m_n[1], t, 0.9, 1.35, 2.95, mullions=0)
    for t in (0.35, 0.65):
        B.rect(m_n[0], m_n[1], t, 0.8, 0.18, 0.68, mullions=0)
    # --- open east porch: hipped roof, square posts, balustrade ---
    B.hip(MX1-0.1, PX1, MY0+0.25, MY1-0.25, 3.05, 3.85, 1.15, mat="roof", over=0.22)
    for y in (MY0+0.55, -1.2, 0.9, 3.0, MY1-0.55):
        B.column(PX1-0.18, y, 0.85, 3.05, r=0.09, mat="trim", square=True)
    # porch deck + balustrade rails (gap at centre entry) + steps
    B.box("trim", MX1, PX1, MY0+0.3, MY1-0.3, 0.62, 0.85)
    for y0, y1 in ((MY0+0.35, 0.15), (1.65, MY1-0.35)):
        B.box("trim", PX1-0.26, PX1-0.14, y0, y1, 1.62, 1.72)
        n = int((y1-y0)/0.42)
        for i in range(n+1):
            yy = y0 + i*0.42
            B.box("trim", PX1-0.24, PX1-0.16, yy-0.035, yy+0.035, 0.85, 1.62)
    B.steps(m_e[0], m_e[1], 0.5, w=1.6, top=0.85, n=3)
    # --- rear gabled wing (concrete block), ridge E-W ---
    w_n = ([WX1, WY1], [WX0, WY1]); w_w = ([WX0, WY1], [WX0, WY0]); w_s = ([WX0, WY0], [WX1, WY0])
    for seg in (w_n, w_w, w_s):
        B.wall(seg[0], seg[1], 3.25, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.05)
    B.gable(WX0, WX1, WY0, WY1, 3.25, 5.55, axis="x", mat="roof", over=0.3, gable_mat="wall")
    # north wing: fixed 20-pane light; west gable: 2 windows into sun porch side
    B.rect(w_n[0], w_n[1], 0.45, 1.4, 1.35, 2.85, mullions=3)
    for t in (0.32, 0.68):
        B.rect(w_w[0], w_w[1], t, 0.9, 1.35, 2.9, mullions=0)
    # --- enclosed clapboard sun porch south of wing (trim-white walls) ---
    s_s = ([SX0, SY0], [SX1, SY0]); s_w = ([SX0, SY1], [SX0, SY0]); s_e = ([SX1, SY0], [SX1, SY1])
    for seg in (s_s, s_w, s_e):
        B.wall(seg[0], seg[1], 2.75, "trim", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "wall", 0.05)
    B.gable(SX0, SX1, SY0, SY1, 2.75, 4.35, axis="x", mat="roof", over=0.28, gable_mat="trim")
    for i in range(6):   # six leaded-border panes across south wall
        B.rect(s_s[0], s_s[1], (i+0.5)/6, 1.05, 1.05, 2.45, mullions=0)
    for t in (0.16, 0.84):   # two on west wall, flanking rear doorway
        B.rect(s_w[0], s_w[1], t, 0.85, 1.05, 2.45, mullions=0)
    B.door(s_w[0], s_w[1], 0.5, w=0.95, h0=0.55, h1=2.55, transom=False)  # rear central doorway (west)
    # clapboard gabled cellar entrance at SW corner of west concrete wall
    cx0, cx1, cy0, cy1 = WX0-0.05, WX0+1.5, WY0-0.1, WY0+1.35
    for seg in (([cx0, cy1], [cx0, cy0]), ([cx0, cy0], [cx1, cy0])):
        B.wall(seg[0], seg[1], 2.05, "trim", 0, 0)
    B.gable(cx0, cx1, cy0, cy1, 2.05, 2.75, axis="x", mat="roof", over=0.18, gable_mat="trim")
    B.door([cx0, cy1], [cx0, cy0], 0.5, w=0.8, h0=0.1, h1=1.95, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lockridge House", GERS, B,
        [0.80, 0.76, 0.68, 1], [0.46, 0.41, 0.36, 1], [0.18, 0.22, 0.24, 1],
        EAVE, CHIM,
        "Manual bespoke TEXT-ONLY (Photos PDF NPS placeholder, no photos in Text PDF) from Section 7. "
        "Ashlar cast-concrete-block pyramidal cottage: steep truncated pyramid + central chimney, open east "
        "porch with hipped roof/square posts/balustrade, 20-light front windows, rear gable wing, clapboard "
        "sun porch with 6-pane south band, cellar entrance. Eave 3.5m/pyramid 7.3m/chimney 8.3m estimated "
        "from form. MAJOR footprint/identity flag: low-confidence provisional match, irregular L polygon "
        "does not cleanly match square main + rear wing - evidence form fitted into polygon. Garage/log "
        "guest house not modeled. No generator, no photo textures.", texture="ashlar")
