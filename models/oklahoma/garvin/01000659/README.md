---
nrhp_ref: 01000659
name: First National Bank Building
state: oklahoma
county: garvin
city: Stratford
address: 100 West Main
gers_id: 9ee5380c-8008-4bfb-a4cd-89f1dbd20a57
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held merged block footprint,
  bank sub-block inferred
lon: -96.96283564
lat: 34.79579543
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000659
sculpt: sculpt.py
anchor:
  lon: -96.96283564
  lat: 34.79579543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000fcbcf3d59f3d58c0a5373701e165414013ffc1d19f3d58c02da578a6e165414035817dcfa33d58c080fff7f1e1654140d08a5efca33d58c0effbdc75db654140e7afeb72a53d58c01fae8b91db6541401146a286a53d58c0de54a4c2d865414047ec6ef9a33d58c0852348a5d86541405f2e3df5a33d58c06794d343d9654140dde5c704a13d58c00830760cd9654140ddcebef2a03d58c0e92400a4db654140c0e95dbc9f3d58c036f0598ddb654140c00067ce9f3d58c091b75cfdd86541409e7eabd09b3d58c0d31cb4b2d865414063c21ec99b3d58c0ae1287c7d9654140a08a1bb7983d58c0916fa58dd965414029fbf895983d58c02950d54ede654140296e26f0983d58c0d04c8b55de654140e179a9d8983d58c092e0b2afe1654140b08d78b29b3d58c0c8c562e5e16541408109dcba9b3d58c0285e0ab4e0654140fcbcf3d59f3d58c0a5373701e1654140
  bbox:
  - -96.9632279
  - 34.795674
  - -96.9624381
  - 34.7959578
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held merged block
    footprint, bank sub-block inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000659 — First National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1907-08 two-story blond-brick Late Victorian/Romanesque bank, narrow ~25ft south front on Main, longer east elevation on Hyden, canted stone corner entrance under two-story turret with bell-shaped patterned metal roof, hipped patterned metal main roof, two gabled dormers, six brick chimneys, small metal towerets, arched first-floor windows, paired 1/1 second-floor windows with transoms, terra-cotta bands. Photos 1-3 viewed.

## Match decision

Chosen GERS `9ee5380c-8008-4bfb-a4cd-89f1dbd20a57` v4, score 36.0, dist 4.0 m,
area 1761.7 m², sources Microsoft ML Buildings. identity_held merged: score36 dist4m candidate is whole downtown block (1762m2); bank modelled at documented ~8.5x18m south-east sub-block of merged footprint, turret at SE corner; across-street 307m2 candidate rejected (south of Main).
Anchor = footprint ring vertex-mean (-96.96283564, 34.79579543), never the NRHP point
(-96.96251868799999, 34.795667997000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 7.6 m / total 10.8 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/3/3.5/3/2 = 2.90; Verdict: HELD.
Largest discrepancy: merged whole-block footprint (1762m2) with bank sub-block inferred; south storefront and paired upper windows read sparse vs photo, turret bell roof underscaled.
Fix: Enlarged turret cylinder/bell cone with finial; large arched south storefront + east arches, six paired south upper windows and paired east upper windows on offset planes, thicker terra-cotta/cornice bands. Merged whole-block footprint and inferred bank sub-block unchanged — footprint fit remains capped until rematch.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 01000659 First National Bank Building
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: merged whole-block footprint (1762m2) with bank sub-block inferred; south storefront and paired upper windows read sparse vs photo, turret bell roof underscaled.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Canted turret, hipped patterned roof, dormer, chimneys and arched openings present; blond brick/terra-cotta palette plausible. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimneys/dormers present, no spurious spire; arched windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged whole-block footprint/inferred sub-block unchanged; turret/storefront/paired windows now read.
footprintProblem: merged
