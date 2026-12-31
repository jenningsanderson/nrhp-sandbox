---
nrhp_ref: 04000718
name: Our Lady of Victory Catholic Church
state: arizona
county: cochise
city: Pearce
address: Fronting 4th St., bet. Cedar and Spruce Sts.
gers_id: 0e0554d3-f84f-49bc-8047-95bae8965d64
overture_version: 1
status: held
held_reason: 'identity_held: score 20.9 <34, chosen by cruciform shape convergence'
lon: -109.82269261
lat: 31.90442032
eave_height_m: 3.9
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000718.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000718.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000718
sculpt: sculpt.py
anchor:
  lon: -109.82269261
  lat: 31.90442032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004b72c0aea6745bc03b4ca02d8ce73f403f79b361a8745bc00cc803368ce73f40c817a364a8745bc0325aa20e86e73f405d1f31d5a7745bc0df5b470b86e73f40f2de07d6a7745bc0aaaae16c84e73f40e01a8e9da6745bc004ae2b6684e73f4016bb229da6745bc0385f910486e73f40583a1f9ea5745bc0bbe188ff85e73f402ebb719ca5745bc05a8528ba89e73f40e03197afa6745bc00182dec089e73f404b72c0aea6745bc03b4ca02d8ce73f40
  bbox:
  - -109.8227779
  - 31.904364
  - -109.8226081
  - 31.9044832
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: score 20.9 <34, chosen by cruciform shape convergence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000718 — Our Lady of Victory Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1917 one-story stuccoed-adobe cruciform church: intersecting roof, gable only over main (north) entrance, hipped roofs on other arms, small cupola-style wood belfry straddling entrance-gable peak, gothic-arched double-hung windows, sacristy filling NW quadrant, corrugated metal roof. Photos 1,2,4,5 viewed.

## Match decision

Chosen GERS `0e0554d3-f84f-49bc-8047-95bae8965d64` v1, score 20.9, dist 19.1 m,
area 160.1 m², name None, sources ['OpenStreetMap']. Cruciform 11-point footprint 19.1m north, area 160.1m2, shape-convergent with documented cruciform plan; rectangular neighbour south rejected (no cross plan). Score 20.9 <34, identity_held.
Anchor = footprint ring vertex-mean (-109.82269261, 31.90442032), never the NRHP point
(-109.82262217499999, 31.90419614500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 16.0×13.1 m on footprint axes
   (u at -0.4°, offset (0.0,0.3) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): belfry rebuilt as small open cupola (thin columns, small pyramid cap) straddling entrance gable; transept hips lowered below nave ridge; second gothic window per transept arm and nave side walls, all on modelled segments. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.9 m / total 5.9 m from nomination form and photo proportion.
Wall [0.94, 0.91, 0.85, 1], roof [0.52, 0.53, 0.55, 1], accent [0.32, 0.28, 0.24, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 04000718 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: intersecting cruciform roofs collapse into overlapping grey slabs and the belfry cap is an oversized pyramid, unlike the small open cupola in photos
footprintProblem: none

## Critique
Cruciform plan, sacristy quadrant, stucco walls, corrugated roof, gothic windows and entrance belfry are all attempted and footprint shape convergence is strong despite score 20.9/19.1m offset. But nave gable vs hipped transept arms is not legible in render, openings are one-per-arm sparse, and belfry proportions overwhelm the entrance gable.

## Regression/detail check
Windows are regular/gothic, finial present; silhouette detail failure is belfry scale and roof-plane overlap, no invented dormers/chimneys.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: intersecting nave/transept roofs still read as overlapping grey slabs and the entrance gable is not legible from the render viewpoint
footprintProblem: none

### Critique
Cruciform stucco church, sacristy quadrant, corrugated roof and gothic windows match photos; stage-5 small open cupola on thin columns now matches the documented belfry scale and transept hips sit below the nave ridge, with a second gothic window per arm. Openings remain sparse and footprint identity rests on cruciform shape convergence (score 20.9).

### Regression/detail check
Cupola reduction and added windows are evidence-based; no regression, window pairs are regular, belfry silhouette now cupola not oversized pyramid, no signage/chimney issue.
