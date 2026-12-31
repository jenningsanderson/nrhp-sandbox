---
nrhp_ref: '80000015'
name: Allen-Madison House
state: rhode-island
county: Washington
city: North Kingstown
address: Post Rd.
gers_id: b327c06b-57c3-4f28-8193-13ee16044d1b
overture_version: 2
status: held
lon: -71.4208449625
lat: 41.618374
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000015
sculpt: sculpt.py
anchor:
  lon: -71.4208449625
  lat: 41.618374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000a48a066edda51c04d929d6d24cf44408db38e4fedda51c033ce95f727cf44403e271829efda51c0cec06d1228cf4440eb28bd25efda51c0e5ba849e28cf4440ea0b7ca0f0da51c0033054b428cf4440618495aff0da51c08dd7176426cf44409d746c4eefda51c099e1f54f26cf4440c1ee2a5aefda51c01104238a24cf44400a48a066edda51c04d929d6d24cf4440
  bbox:
  - -71.4209403
  - 41.6182992
  - -71.4207343
  - 41.6184297
publishable: false
held_reason: assumptive match score 32.3 (<34), unsure-match, anchor unverified; identity
  provisional
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive match score 32.3 (<34), unsure-match, anchor unverified;
    identity provisional
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: 267a31d9-67a8-4b5e-8c98-7155df0ed3a7
  rejudge_agent: 6f50f812-3c18-4216-a643-aec793d7e413
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000015 — Allen-Madison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-80000015.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1801 Federal two-and-a-half-storey timber-frame house, stuccoed stone foundation, clapboard, gable roof, oblong five bays across east entrance front, two rooms deep, brick centre chimney (photo fig.1 east elevation).
- One-and-a-half-storey gabled ell four bays x two at rear (northwest), shed-roofed gallery/porch along its south side (fig.2 rear from southwest); one-storey columned screened sitting-porch along north end of main house; shed dormer-like projection NW second floor over ell junction; bracketed hood + diamond window at rear SW door.
- Sparse Federal trim: fascia + modest moldings under eaves/gables, second-floor front/rear windows high with cornice breaking over them, splayed lintels, 6/6 sash (some 12/12, 9/9 north). Pedimented front entrance: fluted Doric pilasters, full entablature/pediment, semicircular fanlight with ribs/festoons/keystone, six-panel door (fig.3).

## Match decision

Chosen candidate 0 (b327c06b) score 32.3 dist 7.7m area 172.3m2, sole candidate: east main block 10.1x12.0m five-bay + northwest ell in L-plan converges with Section 7/figs.1-2. Assumptive (score<34), held, anchor unverified.
Chosen GERS b327c06b-57c3-4f28-8193-13ee16044d1b (Overture 2026-12-16.0 version 2, area 172.3m2).
Anchor = footprint ring vertex-mean (-71.4208449625, 41.618374), never the NRHP point [-71.42064678399998, 41.61843212700006].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.8m /
   total 9.2m from documented storeys/form and photos
   (Overture height: 4.731339454650879).
Gaps/inference: North porch and ell gallery project beyond footprint as documented; fanlight is a disc, rib/festoon detail not modelled. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): five equal bays both storeys, upper windows high with cornice breaking over them; pedimented entrance with Doric pilasters, full entablature and fanlight disc; ell roof separated/lowered; north sitting-porch and ell south gallery as legible columned volumes; white clapboard, plain stuccoed foundation. Assumptive match/anchor NOT verified by this round. Panelized; explicit colours.

Stage-7 (re-judge fixes): pedimented entrance enlarged to 3.5 m wide, apex 4.8 m, fluted Doric pilasters on plinths, full entablature, large fanlight field with five ribs and keystone (fig.3); north sitting-porch deepened to a full columned volume (beam, fat columns, screened parapet) and ell south gallery likewise deepened/columned/beamed; facade sash widened/proud; chimney enlarged with solid cap. No fix rejected; assumptive match/anchor still unverified, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours from stage-5 kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

## Judge reviews

# JUDGE — 80000015 Allen-Madison House

Final scores: 3.5/2.5/3/3/3.5 = 3.1
Verdict: HELD
Largest discrepancy: Only two window bays plus the door appear on the east front, leaving the right half blank where the documented five-bay facade should continue.
footprintProblem: unsure-match

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-80000015.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3.5: 2.5-storey main block with northwest ell is recognisable, but ell and main roofs merge, the north columned sitting-porch is a token sliver and the ell gallery porch is not legible. Identity is provisional/assumptive per README (score 32.3, sole candidate, anchor unverified).
- Openings 2.5: five bays across the east entrance front are documented (fig.1); render shows two bays and the door with blank wall beyond. Semicircular fanlight over the door does not read.
- Features 3: entrance surround and foundation band are present, but pediment/full entablature, fluted Doric pilasters and fanlight ribs/keystone are not legible; foundation banding is over-patterned.
- Materials 3: beige walls/brown sash versus white clapboard and stuccoed stone foundation in figs.1-2.
- Footprint 3.5: L-plan (10.1x12.0 m main block plus northwest ell) converges with Section 7, but the match is assumptive, hence unsure-match; porches project beyond the footprint as documented.

## Regression / detail pass

Regular five-bay rhythm truncated to three bays; foundation given triangular patterning that over-complicates a plain stuccoed base. No spire/statue-type confusion.

## Concrete fixes

1. Restore five equal bays on the east front: centre door, two 6/6 windows each side on both storeys, upper windows high with cornice breaking over them.
2. Model the pedimented entrance with fluted Doric pilasters, full entablature and a semicircular fanlight disc.
3. Separate ell roof from main roof; build the north sitting-porch and ell south gallery as legible columned volumes.
4. Whiten clapboard, plain the stuccoed foundation, and verify the assumptive match/anchor before any pass.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: The pedimented entrance with semicircular fanlight still reads only as a small hood, and the north porch/ell gallery remain token volumes.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: 2.5-storey main block with separated/lowered northwest ell is recognisable versus figs.1-2, improving on stage-3 roof merging, but north sitting-porch and ell gallery are barely legible at the left edge; identity remains assumptive (score 32.3, sole candidate, anchor unverified). Openings 3.5: five equal bays both storeys restored with upper windows high, though sash render narrow/X-shaped and the fanlight does not read. Features 3: entrance pilasters/entablature are token bands, pediment/fanlight ribs/keystone not legible, chimney small/hollow. Materials 3.5: white clapboard and plain stuccoed foundation match figs.1-2, fixing stage-3 beige/over-patterned base. Footprint 3.5: L-plan converges with Section 7 but match is assumptive, hence unsure-match; porches project beyond footprint as documented. Held just below the mean bar and pending match verification. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: The enlarged fanlight still reads as a dark speckled field under the pediment rather than a semicircular ribbed fanlight, and the porches are legible only at the render edges.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: 2.5-storey main block with separated northwest ell matches Section 7/figs.1-2, and the deepened north sitting-porch and ell gallery now appear as columned volumes at the edges. Openings 3.5: five bays on both storeys with upper windows high and widened sash, though panes render X-shaped. Features 3.5: enlarged pedimented entrance with pilasters and full entablature is now clear, improving stage-5, despite the fanlight shape and chimney cap remaining weak. Materials 3.5: white clapboard, plain stuccoed foundation and dark roofs match the photos. Footprint 3.5: L-plan converges with Section 7 but the match/anchor remain assumptive and unverified, hence unsure-match. No regression from stage-5; meets the pass bar, with the identity flag retained. Candidate.gltf hash-matches rounds/stage-7.gltf (verified sha256).
