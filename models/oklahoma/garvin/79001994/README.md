---
nrhp_ref: '79001994'
name: Eskridge Hotel
state: oklahoma
county: garvin
city: Wynnewood
address: 114 E. Robert S. Kerr St.
gers_id: 2befdd04-50cb-4ba7-8b89-59ea0da8512a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held oversize/merged
  footprint, modelled at nomination dims
lon: -97.16963322
lat: 34.64330483
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001994
sculpt: sculpt.py
anchor:
  lon: -97.16963322
  lat: 34.64330483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a0cb8a97dd4a58c0f3c3ad275f524140839e72f1dc4a58c06298b8fa56524140ee4e2d11de4a58c05d37a5bc56524140acbe5f71dd4a58c06127abd84e5241402b76ea80da4a58c001d7ba794f5241408af150cada4a58c09a47591a535241401af78b7ed94a58c005e4a661535241408bafd1cdd94a58c09eb0694a575241401f6c0c95da4a58c0f785a11f5752414019952fc3da4a58c073e3cc655952414037555282d94a58c0204196aa595241401f6fa8ced94a58c0b8df466f5d524140e983c025db4a58c024c44b265d524140cb6a1558db4a58c06ac6fda25f524140a0cb8a97dd4a58c0f3c3ad275f524140
  bbox:
  - -97.1698039
  - 34.6430312
  - -97.1695248
  - 34.6435436
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held oversize/merged
    footprint, modelled at nomination dims
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001994 — Eskridge Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1907 three-story 30-room brick hotel 40x100ft, paired double-sash guest windows sides, triple front windows upper floors, balcony door+double window at hall, five circular false attic windows in frieze, ornamental brick bands, cartouche THE ESKRIDGE 1907, corner chimneys, original over-sidewalk balcony replaced by massive brick canopy. Photos 1-3 viewed.

## Match decision

Chosen GERS `2befdd04-50cb-4ba7-8b89-59ea0da8512a` v4, score 90.0, dist 0.0 m,
area 997.9 m², sources Microsoft ML Buildings. score90 point-in-footprint but 998m2 merged/oversize vs documented 372m2; hotel modelled 12.2x30.5m within footprint, identity_held merged/oversize.
Anchor = footprint ring vertex-mean (-97.16963322, 34.64330483), never the NRHP point
(-97.16964604399999, 34.64329236000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -7°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 11.2 m / total 12.4 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/3/2/3/2.5 = 2.70; Verdict: HELD.
Largest discrepancy: oversize merged footprint modelled at nomination dims, but render is a plain box: brick canopy/balcony, five circular frieze windows and cartouche absent.
Fix: Massive brick canopy deepened with fascia, five supports and balcony rail; five circular frieze discs enlarged, cartouche panel enlarged with inset, ornamental bands at three levels thickened. Oversize/merged footprint modelled at nomination dims unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 79001994 Eskridge Hotel
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: oversize merged footprint modelled at nomination dims, but render is a plain box: brick canopy/balcony, five circular frieze windows and cartouche absent.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story 40x100ft mass and paired/triple window ranks coded; ornamental brick bands weak. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: corner chimneys small; signage/cartouche missing, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: oversize merged footprint unchanged; canopy/balcony/frieze discs/cartouche now present.
footprintProblem: merged
