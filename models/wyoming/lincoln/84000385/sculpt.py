#!/usr/bin/env python3
"""Lincoln County Courthouse, Sage and Garnet Sts., Kemmerer (84000385).
Evidence read/seen: nomination Section 7 + photos (see README). 1925 neoclassical courthouse, modified cruciform plan, multicoloured brick + poured concrete, high raised basement (concrete as large stone blocks, paired 1-over-1 windows, water table), 1-story main floor, polygonal dome with Statue of Justice, large east portico with 6 Doric columns on square piers, triglyph/metopes frieze, anthemion cornice, stepped brick parapet with concrete caps, stained-glass transoms, molded concrete labels, 3 slightly pitched deck-on-hip roofs with stained-glass skylights, concrete extension at back/west to new office building. Photos: dark brick parapet front with round seal, light entablature, low polygonal dome, statue.
Match: Top candidate accepted: exact Overture name, cruciform outline 1185 m2 matching modified-cruciform description (N/S wings, long west arm incl. connector); point-in 287 m2 rectangle rejected as the newer west office building, 1686 m2 ML outline rejected as merged oversize. Footprint fit good in plan; west arm may include non-historic connector (footprintProblem note for coordinator). Anchor unverified.
Local frame u at 25 deg from east. Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e30f567a-dc53-4e63-a95c-fb455bcd6fd7', 'version': 2, 'outline': [[-110.5401459, 41.7926696], [-110.540198, 41.7927468], [-110.5402418, 41.7927303], [-110.5402626, 41.7927613], [-110.5403842, 41.7927157], [-110.5403649, 41.792687], [-110.5404128, 41.7926691], [-110.5403679, 41.7926025], [-110.5404937, 41.7925554], [-110.5403667, 41.7923672], [-110.540238, 41.7924155], [-110.5401932, 41.792349], [-110.5401483, 41.7923658], [-110.5401331, 41.7923433], [-110.5400083, 41.7923901], [-110.5400249, 41.7924148], [-110.5399856, 41.7924295], [-110.5400443, 41.7925165], [-110.5400166, 41.7925269], [-110.5401195, 41.7926795], [-110.5401459, 41.7926696]]},
]
import math, sys
from pathlib import Path
REF = "84000385"; NAME = "Lincoln County Courthouse"
GERS = "e30f567a-dc53-4e63-a95c-fb455bcd6fd7"
ANG = 25; EAVE = 8.0; TOTAL = 15.4
WALL = [0.52, 0.31, 0.25, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.18, 0.17, 0.16, 1]; TEXTURE = "brick"
ANCHOR = (-110.54020751499999, 41.79254679)
WKB = "0103000000010000001500000062e41bc091a25bc047448c3276e5444056d7a19a92a25bc01c0126ba78e54440a9bb575293a25bc02e86bc2f78e54440209095a993a25bc06984c83379e544409c919ca795a25bc04c4343b577e54440015aa95695a25bc0707b82c476e54440bf95911f96a25bc05e865a2e76e54440ba933e6395a25bc02a1dacff73e544406b4ce37297a25bc054a2917472e544403d16365e95a25bc02836d5496ce544409d83674293a25bc0f7ab00df6de5444062e17f8692a25bc0580229b16be544405cdf2cca91a25bc004bc163e6ce544402dff6b8a91a25bc0345a58816be544406304f97e8fa25bc04b96ee096de54440a52199c48fa25bc0e66e21d96de54440e613c31f8fa25bc05c7171546ee544400ab9f71590a25bc02b85402e71e544400413c9a18fa25bc0a2597e8571e54440a41b615191a25bc0d55a988576e5444062e41bc091a25bc047448c3276e54440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    def paired(seg, t, h0, h1, w=0.72, gap=0.95, transom=False):
        # paired 1-over-1 windows with moulded concrete label (+ stained transom)
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for d in (-gap / 2, gap / 2):
            s.win(seg, t + d / L, w, h0, h1)
        strip(seg, t, gap + w + 0.35, h1 + 0.04, h1 + 0.24)          # concrete label
        strip(seg, t, gap + w + 0.3, h0 - 0.18, h0 - 0.02)           # sill
        if transom:
            strip(seg, t, gap + w, h1 + 0.3, h1 + 0.72, mat="accent")  # stained-glass transom
    # historic cruciform arms (u NE, v NW; east front at +u)
    arms = [(-9.5, 12.8, -12.0, 11.0), (-5.4, 6.0, 11.0, 23.2), (-8.4, 11.0, -22.8, -12.0)]
    for (u0, u1, v0, v1) in arms:
        s.walls(u0, u1, v0, v1, 0, 2.6, mat="trim")        # raised concrete basement
        s.walls(u0, u1, v0, v1, 2.6, 7.4)                  # brick main story
        s.band(u0, u1, v0, v1, 7.4, 8.0, mat="trim", off=0.18)   # entablature
        s.band(u0, u1, v0, v1, 8.0, 9.6, mat="wall", off=0.05)   # brick parapet
        s.band(u0, u1, v0, v1, 2.45, 2.75, mat="trim", off=0.12)  # water table
        s.band(u0, u1, v0, v1, 9.55, 9.8, mat="trim", off=0.10)   # parapet concrete cap
        # slightly pitched deck-on-hip roof + stained-glass skylight on deck
        s.roof_hip(u0 + 0.4, u1 - 0.4, v0 + 0.4, v1 - 0.4, 9.0, 10.15, 3.6, over=0.0)
        cu, cv = (u0 + u1) / 2, (v0 + v1) / 2
        s.box(cu - 2.6, cu + 2.6, cv - 1.5, cv + 1.5, 10.12, 10.3, "roof")     # flat deck
        s.box(cu - 1.7, cu + 1.7, cv - 0.95, cv + 0.95, 10.3, 10.62, "accent")  # skylight
        s.box(cu - 1.85, cu + 1.85, cv - 1.1, cv + 1.1, 10.28, 10.4, "trim")   # skylight curb
    # west concrete connector / new-office arm: lower, plain, no historic
    # brick parapet or entablature treatment
    s.walls(-20.8, -9.5, -12.2, 10.9, 0, 2.6, mat="trim")
    s.walls(-20.8, -9.5, -12.2, 10.9, 2.6, 6.1, mat="roof")   # plain grey concrete
    s.box(-20.9, -9.4, -12.3, 11.0, 6.1, 6.38, "roof")        # flat slab cap
    for seg in [((-9.5, 10.9), (-20.8, 10.9)), ((-20.8, -12.2), (-9.5, -12.0)),
                ((-20.8, 10.9), (-20.8, -12.2))]:
        for t in (0.22, 0.45, 0.68, 0.9):
            s.win(seg, t, 1.3, 3.3, 5.4)                      # plain connector windows
    # stepped parapets (E front + N/S wing ends), concrete caps per step
    for (v0, v1, h) in [(-12.0, -7.0, 9.8), (-7.0, -3.0, 10.05), (-3.0, 2.0, 10.3),
                        (2.0, 6.0, 10.05), (6.0, 11.0, 9.8)]:
        s.box(12.55, 12.95, v0, v1, 9.6, h, "wall")
        s.box(12.5, 13.0, v0, v1, h, h + 0.14, "trim")
    for (u0, u1, v) in [(-5.4, 6.0, 23.2), (-8.4, 11.0, -22.8)]:
        for i in range(5):
            a = u0 + (u1 - u0) * i / 5; b = u0 + (u1 - u0) * (i + 1) / 5
            h = 10.3 - 0.25 * abs(i - 2)
            s.box(a, b, v - 0.22, v + 0.22, 9.6, h, "wall")
            s.box(a, b, v - 0.27, v + 0.27, h, h + 0.14, "trim")
    # polygonal dome on drum with eave ring; human Statue of Justice
    s.cyl(1.0, 0, 4.25, 9.4, 11.05, "trim", seg=8)            # drum
    for i in range(8):                                        # drum pilasters
        a = math.radians(i * 45 + 22.5)
        s.box(1.0 + 4.25 * math.cos(a) - 0.22, 1.0 + 4.25 * math.cos(a) + 0.22,
              4.25 * math.sin(a) - 0.22, 4.25 * math.sin(a) + 0.22, 9.5, 11.0, "wall")
    s.cyl(1.0, 0, 4.62, 11.05, 11.32, "trim", seg=8)          # eave ring
    s.cone(1.0, 0, 4.45, 11.32, 13.15, "trim", seg=8)         # low polygonal dome (light in photos)
    s.cyl(1.0, 0, 1.15, 13.05, 13.32, "trim", seg=8)          # statue platform
    s.box(0.55, 1.45, -0.45, 0.45, 13.32, 13.62, "roof")      # pedestal
    s.cyl(1.0, 0, 0.3, 13.62, 14.28, "accent", seg=8)         # statue legs/robe
    s.cone(1.0, 0, 0.52, 14.2, 14.92, "accent", seg=8)        # torso (tapers up, not a finial)
    s.cyl(1.0, 0, 0.24, 14.92, 15.3, "accent", seg=8)         # head
    s.box(0.85, 1.15, -1.1, 1.1, 14.68, 14.82, "accent")      # outstretched arm / scales beam
    for v in (-1.05, 1.05):                                   # scale pans
        s.box(0.78, 1.22, v - 0.2, v + 0.2, 14.3, 14.44, "accent")
    # deep east portico: six thick Doric columns, square piers, frieze
    s.box(12.8, 15.7, -8.6, 8.6, 7.5, 8.18, "trim")           # portico entablature
    s.box(12.8, 15.7, -8.6, 8.6, 2.32, 2.65, "trim")          # portico podium
    for v in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5):
        s.column(15.05, v, 2.65, 7.5, r=0.43)                 # 6 Doric columns
    for v in (-7.5, 7.5):
        s.box(14.45, 15.65, v - 0.62, v + 0.62, 0, 2.65, "trim")  # square piers
    for i in range(9):                                        # triglyphs + metope panels
        v = -8.0 + i * 2.0
        s.box(15.62, 15.86, v - 0.3, v + 0.3, 7.58, 8.1, "wall")
        if i < 8:
            s.box(15.64, 15.8, v + 0.45, v + 1.55, 7.62, 8.06, "accent")
    for i in range(17):                                       # anthemion cornice row
        v = -8.4 + i * 1.05
        s.box(15.55, 15.85, v - 0.2, v + 0.2, 8.18, 8.48, "trim")
    s.steps(((15.7, -8.6), (15.7, 8.6)), 0.5, w=7.0, top=2.6, n=9)  # entry stair
    E = ((12.8, -12.0), (12.8, 11.0))
    for v in (-5.5, 0, 5.5):
        s.win(E, (v + 12) / 23, 2.0, 2.7, 5.9, "door")        # 3 double-door entries
        strip(E, (v + 12) / 23, 2.0, 6.0, 6.55, mat="accent")  # stained transom over doors
    for v in (-18.5, -15.0, 15.0, 18.5):                      # east faces of N/S wings
        seg = ((11.0, v - 2.2), (11.0, v + 2.2)) if v < 0 else ((6.0, v - 2.2), (6.0, v + 2.2))
        paired(seg, 0.5, 3.5, 6.5, transom=True)
        paired(seg, 0.5, 0.65, 2.05, w=0.62, gap=0.85)        # paired basement windows
    for seg in [((-5.4, 23.2), (6.0, 23.2)), ((11.0, -22.8), (-8.4, -22.8))]:
        for t in (0.25, 0.5, 0.75):
            paired(seg, t, 3.5, 6.5, transom=True)
            paired(seg, t, 0.65, 2.05, w=0.62, gap=0.85)
    for seg in [((-9.5, 11.0), (-5.4, 11.0)), ((-9.5, -12.0), (-8.4, -12.0))]:
        paired(seg, 0.5, 3.5, 6.5, transom=True)              # inner wing faces
    s.box(12.72, 13.02, -1.05, 1.05, 8.45, 10.35, "trim")     # square seal ornament panel
    s.win(E, 0.5, 1.55, 8.62, 10.18, "disc")                  # round county seal
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Multicoloured dark-red brick, light poured-concrete basement/trim/entablature, dark asphalt-shingle dome/hip roofs, bronze statue. Basement to 2.6 m, entablature 8.0 m, parapet 9.6-10.2 m, dome 13.2 m, statue 14.6 m (photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge", "heldReason": "pending-rejudge after stage-5 fix; Top candidate accepted: exact Overture name, cruciform outline 1185 m2 matching modified-cruciform description (N/S wings, long west arm incl. connector); point-in 287 m2 rectangle"}))
