---
nrhp_ref: '02000777'
name: Pratt--McDaniels--LaFlamme HOuse
state: vermont
county: Bennington
city: Bennington
address: 501-507 South St.
gers_id: e93e2447-7898-4bce-9dc0-4069ee61bc6d
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gable-front pediment
  with half-elliptical window, shed porches with posts/rails and fenestrated rear dwelling 507 now read
  against photos 1/3. Remaining: main and Greek Revival wing roofs still read hip/pyramid from two azimuths
  with no legible reeded pilasters/entablature/frieze windows, side/rear walls are largely blank, and
  sash are sparse hourglass slits rather than the photo fenestration rhythm.'
lon: -73.196800475
lat: 42.872345450000005
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000777
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gable-front pediment
    with half-elliptical window, shed porches with posts/rails and fenestrated rear dwelling 507 now read
    against photos 1/3. Remaining: main and Greek Revival wing roofs still read hip/pyramid from two azimuths
    with no legible reeded pilasters/entablature/frieze windows, side/rear walls are largely blank, and
    sash are sparse hourglass slits rather than the photo fenestration rhythm.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged footprint includes main block, north wing and detached rear dwelling; modelled
  as separate masses
sculpt: sculpt.py
anchor:
  lon: -73.196800475
  lat: 42.872345450000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007b7d52929a4c52c0754af6bea76f4540054df0f2994c52c0a66a717ca36f4540a678019b984c52c03bb47ee9a36f45409aca47f7984c52c016760767a66f4540a2235e43954c52c09263a18ca76f45407e33d6a3954c52c03ea18d12aa6f454066d7625c964c52c08b3ed5d7a96f4540dc07c5fb964c52c0fa15212bae6f4540c9ef236d994c52c0727acd61ad6f454035eb3136994c52c0d2b650e8ab6f454076c01a0c9a4c52c04fd834a5ab6f45407003e385994c52c09820d912a86f45407b7d52929a4c52c0754af6bea76f4540
  bbox:
  - -73.1969343
  - 42.8721767
  - -73.1966103
  - 42.8725027
publishable: false
---

# 02000777 — Pratt--McDaniels--LaFlamme HOuse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 444ec255aae1943b9747cc63ef3741cf), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1800 2-story gable-front Federal main block (505 South St), 3-bay east facade, reeded pilasters, full pediment, half-elliptical gable window, slate roof, central chimney (Sec.7).
- 1.5-story Greek Revival north wing (501-503) with deep entablature/frieze windows and c.1920 shed porches; detached 1.5-story rear dwelling 507.

## Match decision

matched score 36.9, nearest 3.1m on South St. Footprint problem: merged footprint includes main block, north wing and detached rear dwelling; modelled as separate masses.
Anchor = footprint ring vertex-mean (-73.196800475, 42.872345450000005), never the NRHP point.
Eave 6.8m, total 9.2m; Overture height 8.9.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: Gable-front Federal main block and Greek Revival north wing both render as hip/pyramid roofs with no full pediment, reeded pilasters or half-elliptical gable window; shed porches are thin slabs on stick columns, fenestration is sparse slits with blank side/rear walls, and detached rear dwelling 507 is a blank box.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): East facade given its full pediment entablature, four reeded pilasters defining the 3 bays, and a half-elliptical gable window; Greek Revival north wing given a deep entablature/frieze band with frieze windows, corner pilasters and partial north pediment; both c.1920 shed porches rebuilt with sloped shed roofs, square posts, balustrade rails and (wing) enclosed-porch windows; detached rear dwelling 507 fenestrated on both long faces with door, chimney and shed porch; east sash widened.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 444ec255aae1943b9747cc63ef3741cf). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
