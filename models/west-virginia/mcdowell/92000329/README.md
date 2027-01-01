---
nrhp_ref: '92000329'
name: Carter Coal Company Store
state: west-virginia
county: mcdowell
city: Caretta
address: Jct. of WV 16 and Co. Rt. 12/8
gers_id: 99f7cb7a-d399-4ae1-ba26-153e4800f509
overture_version: 2
status: finished
held_reason: null
lon: -81.674414825
lat: 37.333888525
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000329
anchor:
  lon: -81.674414825
  lat: 37.333888525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000642a583e266b54c0808ea042bfaa42409082a7902b6b54c0de0033dfc1aa4240f5ff60962c6b54c09461269bbcaa4240ae9b525e2b6b54c0c42d7a02bcaa42401f2686892b6b54c01d1d5723bbaa4240bc3bd79c286b54c07754ebb3b9aa42408cfff114286b54c0c3b7b06ebcaa42400af65fe7266b54c0db4136dabbaa4240642a583e266b54c0808ea042bfaa4240
  bbox:
  - -81.6745964
  - 37.3337922
  - -81.6742092
  - 37.3340415
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 92000329 — Carter Coal Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): Shed wings rebuilt as wood-frame/weatherboard (west wing full depth, east wing half depth) with brick only as the facade facing, under one gabled roof whose two continuous planes extend smoothly over the wings to unify the facade; recessed centre entry, display windows with transoms across the facade, and the geometric half-timber front-gable design modelled with verticals, horizontals, X diagonals and centre diamond; stone foundation distinguished, undocumented chimney removed. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

c.1912 one-story brick company store, T-plan stone foundation spread to L by wood-frame shed wings (west wing full depth, east half), intersecting gabled roof extending over wings to unify facade, recessed center entry with display windows and transoms across facade, geometric half-timber design in front gable, brick facade facing. Section 7 + Photos viewed (long gabled facade, display windows).


## Match decision

Top candidate score 64.6, exact name, dist 0.4 m, 566.4 m2; footprint includes wings/platform. Accepted, flagged merged/oversize.
Anchor = footprint ring vertex-mean (-81.674414825, 37.333888525),
never the NRHP point [-81.67441121299998, 37.333802922000075]. Footprint 566.4 m2,
dist 0.4 m, score 64.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Carter Coal Company Store. Footprint problem: merged/oversize: wings and platform in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.2 m. Eave 4.6 m / total 8.2 m gable from one tall story + photo gable proportion; Overture height 3.59 m is eave-like only.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000329 Carter Coal Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (c.1912 one-story brick store, T-plan stone foundation spread to L by wood-frame shed wings, west wing full depth and east wing half depth, intersecting gabled roof extending over wings to unify facade, recessed center entry with display windows and transoms across facade, geometric half-timber design in front gable, brick facade facing); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Central gable, rear T section and side wings present, but shed wing roofs break the documented gabled roof extending smoothly over the wings to unify the facade. |
| Openings/bays | 3.0 | Six display windows and center door are in the code; entry is not recessed, transoms are absent, and the facade does not read in the render. |
| Features | 2.5 | Half-timber gable is three token verticals and a bar, platform present, chimney undocumented. |
| Materials/color | 2.5 | All-brick modelling contradicts wood-frame/weatherboard shed wings; brick was the facade facing, not the wing material. |
| Footprint fit | 3.0 | Exact name at 0.4 m, 566.4 m2 including wings/platform; modelled plan approximates the merged footprint. |

Final scores: 3.0/3.0/2.5/2.5/3.0 = 2.80
Verdict: HELD
Largest discrepancy: Wood-frame shed wings are modelled as brick under shed roofs, losing both the wing material and the unifying gabled roof over the facade.
footprintProblem: too-big

Specific fix instructions:
- Rebuild wings as wood-frame/weatherboard with the front gabled roof extending over them; west wing full depth, east wing half depth.
- Recess the center entry, add display-window transoms, and model the geometric half-timber gable design properly; remove or document the chimney.
- Regression/detail pass: display rhythm regular once facade is legible, gable silhouette must not become a spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | One gabled roof now extends over full-depth west and half-depth east wings, unifying facade; T/L plan present. |
| Openings/bays | 3.5 | Recessed centre entry and display windows with transoms across facade modelled. |
| Features | 4.0 | Geometric half-timber front gable with verticals, horizontals, X diagonals and centre diamond; chimney removed. |
| Materials/color | 3.5 | Weatherboard wood-frame wings with brick facade facing and stone foundation now distinguished. |
| Footprint fit | 3.0 | Exact name at 0.4 m, 566.4 m2 including wings/platform; plan approximates merged footprint. |

Final scores: 3.5/3.5/4.0/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Merged footprint including platform remains approximate; wing junctions are coarse.
footprintProblem: too-big

Specific fix instructions:
- No required fix for pass; optional refinement of largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
