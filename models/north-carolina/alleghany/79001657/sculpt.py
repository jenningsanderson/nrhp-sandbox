#!/usr/bin/env python3
"""Alleghany County Courthouse (79001657), Main and Whitehead Sts., Sparta.
Evidence: 1933 Harry Barton Classical Revival courthouse: two-story H-shaped brick building, tetrastyle Tuscan portico front (west, Main St), wide white masonry bands below window sills on each floor and as architrave/cornice of entablature, brick pilasters with masonry caps defining corners, third story treated as setback attic, simple severe Neo-Classical detail. NPS PDFs not digitized; NARA nomination text extract + Downtown Sparta district nomination summary read. Window rhythm inferred regular (not enumerated in extract).
MATCH: score 64.3, dist 0.2 m, name-sim 0.98 'Alleghany County Court House', area 606.8 m2 H-shaped 23-vertex outline; margin 45.2 over neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 136.0deg, W=24.0m D=19.0m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="79001657"; NAME='Alleghany County Courthouse'; GERS="c894a524-2f4d-42cb-909c-7004f0965220"
ANG=136.0; EAVE=8.2; TOTAL=10.6; W=24.0; D=19.0
WALL=[0.54, 0.32, 0.26, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.88, 0.86, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-81.12069240,36.50582821)
FOOTPRINTS=[
 {'gersId': 'c894a524-2f4d-42cb-909c-7004f0965220', 'version': 3, 'outline': [[-81.1208146, 36.5058319], [-81.1208583, 36.5057957], [-81.1208236, 36.5057685], [-81.12085, 36.5057467], [-81.1207651, 36.5056804], [-81.1207367, 36.5057039], [-81.1206976, 36.5056733], [-81.1206522, 36.5057109], [-81.1206672, 36.5057226], [-81.120579, 36.5057955], [-81.1205702, 36.5057886], [-81.120527, 36.5058244], [-81.1205325, 36.5058287], [-81.1204666, 36.5058831], [-81.1205996, 36.5059872], [-81.1206619, 36.5059357], [-81.1206954, 36.5059619], [-81.1207145, 36.5059461], [-81.1207455, 36.5059704], [-81.1207715, 36.5059488], [-81.1207051, 36.5058969], [-81.1207988, 36.5058195], [-81.1208146, 36.5058319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001700000047f8286dbb4754c003e38519bf404240cf7c7324bc4754c08dfadae9bd40424070a5e892bb4754c06a6caf05bd4042402f6ea301bc4754c0ac47d04ebc404240e2bf8a9dba4754c0361da622ba404240537b6c26ba4754c0d6fac7e7ba4042402a2d6d82b94754c0eefa16e7b9404240304c01c4b84754c0885d8022bb404240cb6ceb02b94754c08eeca584bb4042406765fb90b74754c0637b2de8bd404240d277126cb74754c046d84baebd4042403dd2e0b6b64754c069c29bdabe404240ba66f2cdb64754c069f0adfebe404240a9d08ab9b54754c0af0c05c7c0404240497a62e7b74754c0e9184630c4404240e397b0ecb84754c07fb04280c2404240c5f13279b94754c0d2c20a5cc3404240cb694fc9b94754c0f68480d7c2404240e868554bba4754c03d5f58a3c34042407db262b8ba4754c0a8b926eec2404240773de2a1b94754c0eb52c83ac140424059d9e32abb4754c0ec1681b1be40424047f8286dbb4754c003e38519bf404240",-81.12069240,36.50582821)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s = UVSculptor(PTS, T, _th)
    # H-plan massing (u NW facade axis, front SW at +v): two wings + central
    # connector (rear notch between wings at v<-5), setback attic storey.
    s.walls(-12, -4, -9.5, 9.5, 0, 8.2); s.walls(4, 12, -9.5, 9.5, 0, 8.2)
    s.walls(-4, 4, -5, 9.5, 0, 8.2)
    # Roof slabs follow the H (wings + connector), never bridging the notch.
    s.box(-12, -4, -9.5, 9.5, 8.2, 8.55, mat='roof')
    s.box(4, 12, -9.5, 9.5, 8.2, 8.55, mat='roof')
    s.box(-4, 4, -5, 9.5, 8.2, 8.55, mat='roof')
    # Setback attic, shrunk from the stage-3 blank box and fenestrated on all
    # four faces, with a white cornice band under its cap.
    s.walls(-6.5, 6.5, -4.5, 4.5, 8.55, 10.3)
    s.box(-6.9, 6.9, -4.9, 4.9, 10.3, 10.6, mat='roof')
    s.band(-6.5, 6.5, -4.5, 4.5, 10.05, 10.3, mat='trim', off=0.08)
    # Openings (regular rhythm inferred; not enumerated in the extract)
    F = ((-12, 9.5), (12, 9.5)); Bk = ((12, -9.5), (-12, -9.5))
    for t in (0.08, 0.2, 0.32, 0.68, 0.8, 0.92):
        s.win(F, t, 1.15, 1.3, 3.7); s.win(F, t, 1.15, 4.9, 7.3)
    s.win(F, 0.5, 2.0, 0.35, 3.6, 'door'); s.win(F, 0.5, 1.4, 4.9, 7.3)
    for seg in (((-12, -9.5), (-4, -9.5)), ((12, -9.5), (4, -9.5))):
        for t in (0.25, 0.55, 0.85):
            s.win(seg, t, 1.15, 1.3, 3.7); s.win(seg, t, 1.15, 4.9, 7.3)
    for seg in (((-12, -9.5), (-12, 9.5)), ((12, 9.5), (12, -9.5))):
        for t in (0.16, 0.38, 0.62, 0.84):
            s.win(seg, t, 1.1, 1.3, 3.7); s.win(seg, t, 1.1, 4.9, 7.3)
    # Inner H faces and connector rear face (segs nudged into the notch so
    # the openings sit on the notch-facing wall surface).
    for seg in (((-3.75, -9.5), (-3.75, -5)), ((3.75, -5), (3.75, -9.5))):
        s.win(seg, 0.5, 1.1, 1.3, 3.7); s.win(seg, 0.5, 1.1, 4.9, 7.3)
    for t in (0.3, 0.7):
        s.win(((4, -5), (-4, -5)), t, 1.1, 1.3, 3.7)
        s.win(((4, -5), (-4, -5)), t, 1.1, 4.9, 7.3)
    for seg, ts in ((((-6.5, 4.5), (6.5, 4.5)), (0.18, 0.38, 0.62, 0.82)),
                    (((6.5, -4.5), (-6.5, -4.5)), (0.18, 0.38, 0.62, 0.82)),
                    (((6.5, -4.5), (6.5, 4.5)), (0.3, 0.7)),
                    (((-6.5, 4.5), (-6.5, -4.5)), (0.3, 0.7))):
        for t in ts:
            s.win(seg, t, 0.95, 8.85, 10.05)
    # Tetrastyle Tuscan portico with pediment: four columns, entablature slab,
    # triangular pediment (apex 9.7 m) with sloping roof planes back to the
    # facade -- the Classical Revival silhouette element missing at stage 3.
    for u in (-4.8, -1.6, 1.6, 4.8):
        s.column(u, 12.3, 0.5, 7.4, 0.34, mat='trim')
    s.box(-6.4, 6.4, 9.5, 13.0, 7.4, 8.2, mat='trim')
    s.box(-6.4, 6.4, 9.5, 13.0, 0.15, 0.5, mat='accent')
    s.B.g.triangle('trim', P(T(-6.4, 13.0), 8.2), P(T(6.4, 13.0), 8.2),
                   P(T(0, 13.0), 9.7))
    s.B.roof_quad('roof', (T(-6.4, 13.0), 8.2), (T(0, 13.0), 9.7),
                  (T(0, 9.5), 9.7), (T(-6.4, 9.5), 8.2))
    s.B.roof_quad('roof', (T(0, 13.0), 9.7), (T(6.4, 13.0), 8.2),
                  (T(6.4, 9.5), 8.2), (T(0, 9.5), 9.7))
    # Wide white masonry bands below sills + architrave, following the H plan
    # (per wing + connector; no band crosses the rear notch void).
    for h0, h1 in ((1.05, 1.3), (4.65, 4.9), (7.7, 8.2)):
        s.band(-12, -4, -9.5, 9.5, h0, h1, mat='trim', off=0.09)
        s.band(4, 12, -9.5, 9.5, h0, h1, mat='trim', off=0.09)
        s.band(-4, 4, -5, 9.5, h0, h1, mat='trim', off=0.09)
    # Brick corner pilasters with masonry caps
    for u, v in ((-12, 9.5), (12, 9.5), (-12, -9.5), (12, -9.5)):
        s.box(u - 0.5, u + 0.5, v - 0.5, v + 0.5, 0, 8.2, mat='wall')
        s.box(u - 0.62, u + 0.62, v - 0.62, v + 0.62, 7.7, 8.2, mat='trim')
    s.steps(F, 0.5, w=5.0, top=0.5, n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.6m inferred from documented storey count and form; Overture height None not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
