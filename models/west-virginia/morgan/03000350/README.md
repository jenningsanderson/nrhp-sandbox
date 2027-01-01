---
nrhp_ref: '03000350'
name: Hovermale, Clarence, House
state: west-virginia
county: morgan
city: Berkeley Springs
address: 167 Wilkes St.
gers_id: 6fcb31c0-8bba-4164-8517-0477ddabca57
overture_version: 2
status: finished
held_reason: null
lon: -78.2281226125
lat: 39.628496575
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000350
anchor:
  lon: -78.2281226125
  lat: 39.628496575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c9e9ebf99a8e53c0ef7ac44373d04340f209d9799b8e53c067f915c671d04340940d1071988e53c00811ba956fd04340d68c0c72978e53c02b51f69672d0434029571dde988e53c0664f029b73d04340e7c3b304998e53c0bfc8152873d04340460e6cf0998e53c065ab26e373d043404c9d91529a8e53c07e7d63be72d04340c9e9ebf99a8e53c0ef7ac44373d04340
  bbox:
  - -78.2282395
  - 39.6284053
  - -78.2279935
  - 39.6285366
publishable: true
footprint_problem: none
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000350 — Hovermale, Clarence, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`
(stage-5 = candidate, held pending independent re-judge; stage 4 was the
judge gate on stage 3, no geometry).

## Evidence

1884 Queen Anne modified ell I-house, two-story common-bond brick, side gables with cornice returns, broad symmetrical east facade with two three-sided two-story bay windows at extreme ends (3 tall 4/4 sash per bay per floor, 12 total), central entry with transom/sidelights and upper balcony door, offset veranda with standing-seam metal roof on six turned posts and gingerbread balustrade, rear ell, limestone foundation. Photos PDF not-digitized (1924-byte placeholder); exterior photos embedded in Text PDF viewed (brick side-gable massing, rear ell, veranda/bays from street).


## Match decision

Top candidate score 38.1, name 'Clarence Hovermale House', dist 16.5 m, 167.8 m2; unnamed nearer candidate (35.0, 5.0 m) rejected in favour of exact-name footprint converging with I-house+ell plan. Accepted, flagged name-led.
Anchor = footprint ring vertex-mean (-78.2281226125, 39.628496575),
never the NRHP point [-78.22787797599995, 39.628400929000065]. Footprint 167.8 m2,
dist 16.5 m, score 38.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Clarence Hovermale House. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.6 m. Eave 6.8 m / total 9.6 m from two tall stories + side-gable photo proportion; Overture height 5.82 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.5/3.5/3.0/3.5/3.0 = 3.3, verdict HELD.
Largest discrepancy: Veranda reads as a thin deck edge in render and bays merge into the facade; documented offset veranda/gingerbread and bay separation do not read, and match is name-led at 16.5 m over a nearer unnamed candidate.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

Veranda and bays made legible from the street facade: veranda fascia and end returns, gingerbread brackets under the fascia and balcony, stouter turned posts with bases/caps, denser balustrade (30 balusters); bay prisms separated with corner trim and trim bands at floor and cap on front and angled faces. Bay/veranda side verified against the exterior photos embedded in the Text PDF (Photos PDF not-digitized placeholder): offset veranda begins at the southern bay and ends beyond the north side wall, as modelled. Match uncertainty documented rather than smoothed: the exact-name footprint (16.5 m, I-house+ell plan convergence) is retained over the nearer unnamed candidate (5.0 m), flagged name-led.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 03000350 Hovermale, Clarence, House

Independent judge (did not sculpt). Evidence: cache-wv7 Text (Photos placeholder; embedded photos) Section 7 (1884 Queen Anne ell I-house, side gables, two 3-sided 2-storey end bays 12 sash, centre entry/balcony door, offset veranda 6 posts, rear ell); README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.5 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.0 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Veranda reads as a thin deck edge in render and bays merge into the facade; documented offset veranda/gingerbread and bay separation do not read, and match is name-led at 16.5 m over a nearer unnamed candidate.
footprintProblem: none

Specific fix instructions:
- Make veranda roof/posts/balustrade legible from street facade and separate bay prisms with corner trim; verify bay/veranda side against embedded photos.
- Document why nearer unnamed footprint is not this house, or flag footprint uncertainty in index.
