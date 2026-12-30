---
nrhp_ref: '99000534'
nrhp_refs_all:
- '99000534'
name: Hood River High School
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1602 May St.
gers_id: b7a8b3c3-885d-49b6-9292-1392ed7a0165
status: held
publishable: false
held_reason: Footprint merged with non-contributing additions (4946m2 campus polygon); rematch/split to
  1927 U-plan school before publish
lon: null
lat: null
eave_height_m: 10.3
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000534
quality:
  verdict: held
  held_reason: Footprint merged with non-contributing additions (4946m2 campus polygon); rematch/split
    to 1927 U-plan school before publish
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000534.py
model_file: models/oregon/hood_river/models-by-gers/b7a8b3c3-885d-49b6-9292-1392ed7a0165.gltf
index: models/oregon/hood_river/index.yaml
---

# 99000534 — Hood River High School

1602 May St., Hood River, Hood River County, Oregon.

Status **held** — held: Footprint merged with non-contributing additions (4946m2 campus polygon); rematch/split to 1927 U-plan school before publish. GERS `b7a8b3c3-885d-49b6-9292-1392ed7a0165`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000534.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000534 Hood River High School (Hood River) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/99000534.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/b7a8b3c3-885d-49b6-9292-1392ed7a0165/` (metadata.json + model.gltf, 3098 tris, 450466 bytes).
Status: **HELD** — Footprint merged with non-contributing additions (4946m2 campus polygon); rematch/split to 1927 U-plan school before publish

View compared: S U-wings + N elevation vs photos.

### Iteration 1 -> 2
Render1 NW azimuth; iter2 south azimuth U portals/gable ends. HELD merged campus footprint.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: Jacobethan U-plan tan brick, steep gables/gabled parapets/finials, grouped multi-light windows, S gothic portals in wing ends; library E + multipurpose W non-contributing
- Photos viewed: N elevation long steep-roof block, S view U-wings gable ends arched openings
- Gap: Slope 3-vs-2 stories flattened; auditorium/gym wing interiors not distinguished
- Footprint: HELD: footprint 4946m2 merged campus incl 1994 library E / 1971 multipurpose W; original U sculpted within, E addition area left unmodeled

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/99000534.py`, reran with argument `3`.
Status: **HELD** — held flag/reason retained in metadata.json (top-level, provenance, model)
Packet after iter3: `models/oregon/by-gers/b7a8b3c3-885d-49b6-9292-1392ed7a0165/` (3238 tris, 470635 bytes, metadata iterations=3).
Fixes: Grouped multi-light window panels widened/tallened on N bar, courtyard and wings; soldier-course bands, N gabled parapets, wing gable parapet trim + enlarged finials (photos 1,3). HELD stays.
Remaining: HELD stays: footprint 4946m2 merged campus incl. 1994 library E / 1971 multipurpose W; rematch/split to 1927 U-plan before publish. Slope 3-vs-2 stories flattened.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
