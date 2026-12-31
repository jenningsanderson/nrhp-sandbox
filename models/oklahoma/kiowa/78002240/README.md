---
nrhp_ref: '78002240'
name: Hobart City Hall
state: oklahoma
county: kiowa
city: Hobart
address: Main and 3rd Sts.
gers_id: eeec8b3d-1815-4a67-aba9-58e3018bd724
overture_version: 4
status: finished
held_reason: null
lon: -99.09273676
lat: 35.02617743
eave_height_m: 11.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002240
sculpt: sculpt.py
anchor:
  lon: -99.09273676
  lat: 35.02617743
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cbe9fc25f3c558c08bb5094158834140784a62a4f2c558c02075e04158834140c52cc59ff2c558c024d5777e5183414063d8bc05edc558c01ed088885183414016f6590aedc558c04ac67b1f588341401610ff55ecc558c0df855220588341400aef1758ecc558c0fb08579b5a8341407cdba73eebc558c0ba47db9d5a834140a55a5540ebc558c00c2659e25c834140a8ffacf9f1c558c053ecc3d55c834140319e9cfcf1c558c0feadae5461834140a786472cf3c558c03f6f2a5261834140cbe9fc25f3c558c08bb5094158834140
  bbox:
  - -99.0929671
  - 35.0259245
  - -99.0924832
  - 35.0264078
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002240 — Hobart City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 three-story brick City Hall, 70x100 ft, loft/stage-fly superstructure atop, main entrance south with double-width stair, enclosed stair west, fire-exit stair north; photo: tall arched auditorium windows upper floor, storefront-like ground floor, dentilled cornice, recessed south portico entry.

## Match decision

Chosen GERS `eeec8b3d-1815-4a67-aba9-58e3018bd724` v4, score 90.0, dist 0.0 m,
area 1444.9 m², sources Microsoft ML Buildings.
score 90 point-in-footprint but GERS eeec8b3d is MERGED with Hobart Public Library (80003267) and a north-east block; south block of outline is 32x22 m = documented 100x70 ft, modelled only that portion; identity_held merged/shared GERS.
Anchor = footprint ring vertex-mean (-99.09273676, 35.02617743), never the NRHP point
(-99.09276276299994, 35.025987763000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.5×21.3 m block (centre offset -2.4,-17.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: recessed flush-framed south portico replaces projecting column canopy; centre door narrowed and storefront bays moved clear of it; upper arched bays densified to eight; undocumented chimney removed.

Heights eave 11.0 m / total 13.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78002240 Hobart City Hall
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion of openings behind large wall triangles discounted where sculpt.py coding was checked).
Scores: 3/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: recessed south portico/entry is rendered as a projecting column canopy and the centre door overlaps the ground-floor storefront windows; upper arched bays are also sparser than the photo.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Massing is the documented 100x70 ft three-storey block with loft/stage-fly superstructure, cornice bands and regular tall arched upper windows over storefront ground floor, in red brick with cream trim. But the south entry treatment contradicts the recessed portico in the photo, side/ground openings are generic, and the GERS footprint is merged with the library/NE block so only the south portion is modelled.
Regression/detail check: Window rhythm regular, no spurious dormers/spire; chimney and canopy columns are the silhouette risks, lettering absent.
