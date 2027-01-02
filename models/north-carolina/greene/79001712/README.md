---
nrhp_ref: '79001712'
name: Greene County Courthouse
state: north-carolina
county: greene
city: Snow Hill
address: Greene and 2nd Sts.
gers_id: 45cd28c4-f263-48af-bbf3-8a2f90866f47
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; named match but footprint 2342.9m2 merges later justice-center
  mass; historic 95x45ft block modelled in west portion, footprint too-big
lon: -77.66988338
lat: 35.45543298
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001712
  substitute_text: https://files.nc.gov/historic-preservation/nr/GR0001.pdf
sculpt: sculpt.py
anchor:
  lon: -77.66988338
  lat: 35.45543298
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f0805770e46a53c0ab8f2c0549ba414008f13790e46a53c0888b378d48ba414001b22149da6a53c008b18e3e41ba41409d68b2dad76a53c0a428e1534aba41404aaf720dd86a53c02c34c63d4cba4140f4531c07de6a53c02a6ad55350ba414052b5dd04df6a53c0de76a1b94eba4140cf2f4ad0df6a53c062331bbf4bba4140d548a69ee06a53c08c6a11514cba4140467a51bbdf6a53c01342aca34fba414050a6d1e4e26a53c053e34ae251ba414067c8c221e56a53c0e0d0008349ba4140f0805770e46a53c0ab8f2c0549ba4140
  bbox:
  - -77.6702351
  - 35.4551161
  - -77.6694247
  - 35.4556239
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; named match but footprint 2342.9m2 merges later justice-center
    mass; historic 95x45ft block modelled in west portion, footprint too-big
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001712 — Greene County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NC HPO thematic nomination + NARA extract + Living New Deal quoting PWA survey: 1935 Thomas B. Herman, two-story (attic/jail above) conservative Classical Revival brick, stone trim, Doric pedimented portico, symmetrical three-part composition, main block capped by attic, flanking wings, wide frieze band, plan 95x45 ft, faces west. No photos viewed.

## Match decision

Named exactly, score 66.7, dist 13.3 m, area 2342.9 m2, margin 47.6. Area is ~6x historic 95x45 ft plan: footprint merges later justice-center mass east/southeast. Historic block placed in west portion; footprint too-big, identity_held for GERS extent.
Anchor = footprint ring vertex-mean (-77.66988338, 35.45543298), never the NRHP point
(-77.66997746499999, 35.45571139500004).

## Model / stages / palette / heights

Stage1 29.0x13.7 m block, raised main/attic, flat wing roofs; stage2 two-floor window rhythm + attic windows; stage3 Doric portico (4 columns inferred), frieze bands, steps.
Heights eave 8.6 m / total 11.2 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 79001712 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/3/3/4/1 = 2.8
Verdict: HELD
Largest discrepancy: Merged footprint is 2,342.9 m2, about six times the documented 95x45 ft historic plan, merging the courthouse with later justice-center mass; the historic block is placed in its west portion at ANG 90, ~24 degrees off the footprint's 66-degree axis, with placement unverified.
footprintProblem: too-big

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README NC HPO thematic nomination/NARA/Living New Deal substitute text and render. No photos viewed.
Massing/roof 3: 29.0x13.7 m block correctly converts 95x45 ft, with symmetrical three-part composition, raised central attic/jail block and flat wing roofs; but attic is a full-depth slab, roof is a dark box, and stated total height 11.2 m does not match modelled geometry (attic roof box tops about 8.9 m, portico pediment 9.75 m). Openings/bays 3: two-floor rhythm with attic windows is regular, but all bay counts (front 3+centre+3, sides three, rear five) are inferred. Features 3: Doric pedimented portico, frieze bands, stone base/trim and steps give the right Classical Revival read, yet four-column count is inferred, columns are plain, and documented flat spandrel panels are omitted. Materials/color 4: brick with pale stone trim follows evidence; dark flat roof invented. Footprint fit 1: named identity is strong (score 66.7) for the building, but the GERS polygon is far too big/merged, so the model occupies only a fraction of it and its exact position/rotation within the polygon cannot be trusted for the map.
Regression/detail check: windows are regular, no overlapping openings; silhouette portico pediment and raised attic are correct in type, no statue/spire/dormer confusion. Fix first: establish the historic block's true position/rotation within the merged polygon (photo/aerial/footprint split), reconcile total height, and verify portico column count and bay rhythm.
