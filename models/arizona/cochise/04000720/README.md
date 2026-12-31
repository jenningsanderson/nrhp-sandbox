---
nrhp_ref: '04000720'
name: Smith, J.H., Grocery Store and Filling Station
state: arizona
county: cochise
city: Dragoon
address: 1835 Old Ranch Rd.
gers_id: efcaf9ca-d249-4883-b706-0ee84d2ddb8d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.03781884
lat: 32.02745565
eave_height_m: 3.7
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000720
sculpt: sculpt.py
anchor:
  lon: -110.03781884
  lat: 32.02745565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000051cc8b5d6c825bc09ee2827d85034040513c1d7e6d825bc016d79d938303404081ddfafa6b825bc0719ea00381034040581932c36b825bc0232f6b62810340409995928a6b825bc0dcdec9028103404005662a696a825bc0f9a985ed82034040b20bab1d6a825bc09ae9036e82034040eee1dc7069825bc08117c79283034040a5fb94be6b825bc08524b37a87034040f2086ea46c825bc0c1e677f58503404051cc8b5d6c825bc09ee2827d85034040
  bbox:
  - -110.0379329
  - 32.0273746
  - -110.0376856
  - 32.027572
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000720 — Smith, J.H., Grocery Store and Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

One-story wood grocery/filling station, ~2473 sq ft, moderately pitched gabled corrugated-tin roof, vertical board walls, false-front parapet and large flat filling-station canopy on tall posts attached at front, storefront door/windows. Photos 1-3 viewed.

## Match decision

Chosen GERS `efcaf9ca-d249-4883-b706-0ee84d2ddb8d` v1, score 36.7, dist 3.3 m,
area 257.4 m², name None, sources ['OpenStreetMap']. Score 36.7, dist 3.3m, area 257.4m2, only candidate within 370m; footprint includes canopy extent.
Anchor = footprint ring vertex-mean (-110.03781884, 32.02745565), never the NRHP point
(-110.03773352799999, 32.02738842200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 18.8×16.4 m on footprint axes
   (u at 135.2°, offset (0.2,-0.4) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): store shrunk to 17.6x12.6m (~222m2, documented 2473sqft) behind the filling-station canopy, which now sits outside the modelled walls; false-front parapet and openings on modelled walls. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.7 m / total 5.4 m from nomination form and photo proportion.
Wall [0.62, 0.52, 0.42, 1], roof [0.58, 0.58, 0.6, 1], accent [0.3, 0.25, 0.2, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 04000720 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: modelled store block fills the canopy-inclusive footprint, making a near-square mass instead of the narrower grocery behind its filling-station canopy
footprintProblem: too-big

## Critique
False-front parapet, flat canopy on tall posts, gabled tin roof and storefront openings are present. However walls occupy 18.8m by about 14m of a 257m2 footprint that already includes canopy extent, versus documented c.2473 sq ft building; side windows are generic regular squares and vertical-board wood palette is only approximate.

## Regression/detail check
Canopy/posts and parapet silhouette are correct in kind; no signage lettering (acceptable), window regularity is clean but too generic for storefront.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: false-front parapet and storefront do not read in the render; the gabled roof slab dominates the narrower store behind the canopy
footprintProblem: too-big

### Critique
Store shrunk to documented c.2473 sq ft (17.6x12.6m) with the filling-station canopy now outside the walls, fixing the stage-3 massing error; canopy on tall posts and regular side windows are present. Vertical-board wood palette is approximate, storefront openings are generic, and the canopy-inclusive footprint remains too big for the building alone.

### Regression/detail check
Shrinkage is documented, no added complexity; side windows regular squares as in photos, no signage lettering modelled, canopy silhouette correct.
