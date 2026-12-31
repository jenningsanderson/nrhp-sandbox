---
nrhp_ref: 99000618
name: Manina, Camillo, House
state: utah
county: carbon
city: Spring Glenn
address: Approx. 1756 W 400 N
gers_id: 7d4d149f-f885-4fc5-8a82-f681caed0e3c
overture_version: 4
status: held
lon: -110.84878385
lat: 39.65940195
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000618
anchor:
  lon: -110.84878385
  lat: 39.65940195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b36785d84fb65bc08fdfdbf467d44340282a1bd654b65bc000c3972e69d443400a28791a55b65bc09c4b169c66d443409665e31c50b65bc02b685a6265d44340b36785d84fb65bc08fdfdbf467d44340
  bbox:
  - -110.8489443
  - 39.659344
  - -110.8486234
  - 39.6594599
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 99000618 — Manina, Camillo, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story stone (lower) + brick (upper, salvaged roundhouse brick) house built into hillside, asphalt hipped roof, full-width two-story front (south) porch with pitched roof, 4 heavy posts main level + 8 posts upper, balustrades both levels, 3-bay symmetrical lower front, 4-bay upper front, wood-frame mule stall attached east, no rear fenestration. Photos pp.1-4 viewed (porch front, stone sides, hip roof).

## Match decision

Nearest candidate 17.8 m, score 22.2, 232.3 m2 27.5x12.8 m angled trace incl porch/stall; address approximate, size/orientation converge. Identity held.
Anchor = footprint ring vertex-mean (-110.84878385, 39.65940195), never the NRHP
point [-110.84847405499994, 39.65948318200003]. Footprint 232.3 m2, dist 17.8 m,
score 22.2, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.6 m. Eave 6.8/hip top 9.6 m two stories + porch from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: coursed stone lower vs salvaged-brick upper differentiated (upper overlay in brick tone, stone coursing bands lower), 4 heavy lower + 8 upper posts enlarged with balustrades both levels, 3-bay lower/4-bay upper fronts enlarged, wood mule stall with door; footprint trace remains held/unverified. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 99000618 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 4/3/4/2/2 = 3.00
Verdict: HELD
Largest discrepancy: Two-story porch identity is present but stone-lower/brick-upper materials are uniform beige and the 27.5 m trace incl. porch/stall is unverified.
footprintProblem: unsure-match

Fix instructions: Verify footprint/identity; differentiate coursed stone lower vs salvaged brick upper, 4 heavy lower + 8 upper posts with balustrades both levels, 3-bay lower/4-bay upper fronts, wood mule stall.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 4/3/4/2/2 = 3.00
Verdict: HELD
Largest discrepancy: Two-story porch identity is strong, but stone-lower/brick-upper differentiation failed: upper/roof read uniform red-brown and the 27.5 m porch/stall trace is unverified.
footprintProblem: unsure-match
Regression check: REGRESSION FLAG: stage-5 brick overlay turned the asphalt hip roof red-brown vs stage-3 dark roof, a materials regression despite better posts/balustrades; openings regular.
