---
nrhp_ref: 08000169
name: Wauneta Roller Mills
state: nebraska
county: chase
city: Wauneta
address: 112 S. Arapahoe
gers_id: ec391f6a-1b53-41c6-8123-8aa2f605b55a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; merged 2112.2m2 complex outline; house/garage not separated
lon: -101.37529347
lat: 40.41294303
eave_height_m: 7.2
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000169
sculpt: sculpt.py
anchor:
  lon: -101.37529347
  lat: 40.41294303
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000eb066575065859c0569fabadd83444403e05c078065859c09417f439d2344440e63bf889035859c041199936d2344440c9dd3186035859c055fbcff5d8344440b4b34357fd5759c01a3f43eed8344440f574bf54fd5759c0ee7fdb6edd344440d5bc9987025859c000bdba74dd344440edfe6783025859c06de4ba29e53444405c7a8f8e065859c0ea61c32ee53444407ad85592065859c07102d369dd344440a0ccf56c0c5859c0acbe5f71dd3444405f0b7a6f0c5859c0915b38b5d8344440eb066575065859c0569fabadd8344440
  bbox:
  - -101.375759
  - 40.4126652
  - -101.3748371
  - 40.4132441
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; merged 2112.2m2 complex outline; house/garage not separated
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: 0b4f4b25-e00c-497c-b5cb-3bb6a39f01a5
  rejudge_agent: ed1158d5-9a73-441e-9d2c-7a9ad7d39432
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000169 — Wauneta Roller Mills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD 2.2 at stage 3 (footprint too-big/merged, unchanged); stage-5 fix awaiting re-judge.

## Evidence

Three contributing buildings: mill (1925, ell-shaped, galvanized-steel clad, several gables, original two-story gambrel-roofed barn-like mill on north side of ell, concrete foundation, loading dock south, minimal windows mainly attic gable ends, metal roof, basement+two milling floors+elevator heads in attic, 1962 one-story stucco mansard-roof office at east end, newer warehouse NW corner), 1929 clay-tile bungalow house north of mill, hipped-roof garage/shop NW of house. Photos PDF not digitized; text only. House/garage not separately modeled.

## Match decision

Chosen GERS `ec391f6a-1b53-41c6-8123-8aa2f605b55a` v2, score 39.3, dist 0.7 m,
area 2112.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.3 dist 0.7m but footprint is merged 2112.2m2 cross-shaped complex outline (78x64m) - footprintProblem too-big/merged, identity_held. Modeled as multi-mass industrial complex filling the outline arms (central/east-west/north/south gabled masses + east mansard office); which arm is house/garage/warehouse cannot be separated from match data, flagged.
Anchor = footprint ring vertex-mean (-101.37529347, 40.41294303), never the NRHP point
(-101.37568648699994, 40.41301407800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   model rect u -39.5..38.7, v -30.7..33.3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage 5, judge largest discrepancy): REMOVED invented silo/conical cap
   (no nomination support). Three contributing buildings now separately identifiable
   within merged outline (arm assignment inferred from text, flagged): gambrel-roofed
   original mill (two-pitch profile, modest documented elevator heads, sparse attic
   windows, south loading dock), stucco mansard-roof office at east end (steep mansard
   + flat top), clay-tile bungalow north (accent [0.55,0.32,0.22], end gables, hipped
   porch with columns, 3/1 windows), white hipped garage NW of house (two west bays,
   paired 2/2 north windows). Total height 11.7 m (elevator head). Merged footprint
   remains too-big; which arm is which cannot be proven from match data.
   Regression check: silo gone, no signage/dormer/chimney invented; added detail is
   only documented house/garage/office/mill features.

Palette wall [0.68, 0.7, 0.71, 1], roof [0.45, 0.47, 0.48, 1], accent [0.55, 0.32, 0.22, 1] (clay tile), texture stucco.
Heights eave 7.2 m / total 11.7 m (elevator head). Main eave 7.2m/total 10.4m from two milling floors+attic elevator heads; Overture height 4.06m is merged average, rejected.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 08000169 Wauneta Roller Mills

Scores: 2/2.5/2/3/1.5 = 2.2
Verdict: HELD
Largest discrepancy: A merged 2,112.2 m2 cross-shaped complex footprint is filled with generic gabled arms plus an invented silo with conical cap that is nowhere in the nomination, while the documented gambrel-roofed original mill, mansard-roof office, clay-tile bungalow and hipped garage are not separately identifiable.
footprintProblem: too-big

Independent judge (did not sculpt). Evidence: nomination Section 7 in cache-ne1-2; Photos PDF not digitized (text-only); render of candidate.gltf.

Critique: Massing/roof 2 — ell-shaped mill with several gables is not recovered; three large gabled masses fill the merged outline arms and no gambrel roof is present. Openings/bays 2.5 — windows are sparse as documented for the mill, but placement on the merged arms is invented and house/garage openings (3/1 and 2/2 windows, two-bay garage) are absent. Features 2 — loading-dock slab and a lower east office mass are indicated, but the office is hipped rather than mansard, elevator heads are replaced by an invented silo, and house porch/garage are missing. Materials/color 3 — galvanized-steel grey palette is plausible for the mill, but stucco texture and uniform grey erase clay tile, white clapboard and asphalt-shingle distinctions. Footprint fit 1.5 — score 39.3 at 0.7 m only because the polygon merges the whole complex (78x64 m); which arm is mill/house/garage/warehouse cannot be separated from this footprint.

Regression/detail check: This is a complexity-without-evidence regression: the silo/cone silhouette detail has no nomination support and must be removed. Window sparsity is appropriate, but no signage/dormer/chimney evidence supports the current arm-by-arm detail. Needs a defensible mill-only footprint or explicit multi-building separation before it can pass.

## Re-judge (stage 5, independent, did not sculpt/fix)

Final scores: 2.5/3/3/3/1.5 = 2.6
Verdict: HELD
Largest discrepancy: The merged 2,112.2 m2 cross-shaped complex footprint still cannot be separated into mill/house/garage/warehouse arms from match data, so the now-separately-modelled contributing buildings sit on inferred arm assignments within an oversize outline.
footprintProblem: too-big

Evidence: nomination Section 7 in cache-ne1-2 (Photos PDF not digitized, text-only); renders of rounds/stage-3.gltf vs candidate.gltf (= stage-5, hash-verified). Critique: Massing/roof 2.5 — invented silo removed and gambrel original mill, mansard office, clay-tile bungalow and hipped garage are now separately identifiable, but the whole still fills the merged cross arms and the gambrel profile barely reads in render. Openings/bays 3 — mill windows sparse/attic as documented, house 3/1 windows and garage two west bays plus paired 2/2 north windows added; placement on inferred arms remains invented. Features 3 — south loading dock, modest elevator heads, stucco mansard office at east end, hipped house porch with columns and garage bays now present. Materials/color 3 — galvanized-grey mill and clay-tile accent distinguish the house, but the bungalow reads as red walls rather than clay tile, and white garage / stucco office / asphalt roofs are not clearly separated from the uniform grey. Footprint fit 1.5 — unchanged: score 39.3 at 0.7 m only because the polygon merges the whole 78x64 m complex.

Regression/detail check vs stage 3: Improvement, no regression — the unsupported silo/conical-cap silhouette is gone, no signage/dormer/chimney invented, added detail is documented house/garage/office/mill features only; window sparsity retained. Held on footprint fit and massing: needs a defensible mill-only footprint or proven multi-building separation before it can pass.
