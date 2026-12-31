---
nrhp_ref: '04000130'
name: Sayre Champlin Service Station
state: oklahoma
county: beckham
city: Sayre
address: 126 West Main
gers_id: f96f6234-0d43-4ec5-a2f4-eb21c022bb40
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.64097302
lat: 35.29094883
eave_height_m: 4.6
total_height_m: 5.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000130
sculpt: sculpt.py
anchor:
  lon: -99.64097302
  lat: 35.29094883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000205f420507e958c0a2dc6c6237a541402d2dd96704e958c0e49de85f37a54140e64f656204e958c0d7f26f3c44a541400e2263ff06e958c02af1ca3f44a54140205f420507e958c0a2dc6c6237a54140
  bbox:
  - -99.6410535
  - 35.2907524
  - -99.6408926
  - 35.2911453
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000130 — Sayre Champlin Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: identity_held awaiting judge; footprint 43.4m long is merged/too-big vs documented station, station modelled at north (Main St) portion only; footprintProblem too-big/merged. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1934 Art Moderne oblong box service station, single-story flat roof, concrete walls, large plate glass + metal multi-light windows deeply recessed, streamlined horizontal ornament: stepped pilasters at each corner painted burgundy/off-white, long horizontal ovals high above windows between pilasters, clipped NW corner entrance glazed wood door between pilasters with square band above, north elevation restroom door east + multi-light office window west, west elevation plate glass office, boarded original door, tall multi-light window, pair of service bays with original wood paneled overhead doors (lights in two of five rows), south elevation centred multi-light window, rounded SW corner pilaster. Photos 1-3 viewed.

## Match decision

Chosen GERS `f96f6234-0d43-4ec5-a2f4-eb21c022bb40` v1, score 31.0, dist 9.0 m,
area 629.1 m², sources OpenStreetMap. score 31.0, dist 9.0m, area 629.1m2; nearest <=25m with Main St frontage but 14.5x43.4m footprint is far longer than the documented/photo station (~25m) and evidently merged with adjacent building to east/south; west duplicate candidate rejected as across Fifth St. Assumptive match, identity_held, model at north end.
Anchor = footprint ring vertex-mean (-99.64097302, 35.29094883), never the NRHP point
(-99.64115162299998, 35.290983840000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 89.83°, u -21.7..21.7 m,
   v -7.25..7.25 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
   lettering not modelled.

Heights eave 4.6 m / total 5.05 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: enlarged service-bay doors, oval windows, canopy, pilasters and clipped-corner entrance. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 04000130 Sayre Champlin Service Station
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: 43.4m merged footprint (629m2, score 31, identity_held) with station modelled only at north portion; render is a plain flat-roof box with detached pilaster panels and no readable service bays, ovals or clipped-corner entrance
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Flat roof, concrete walls and burgundy/off-white pilaster accents are present in code, but the Art Moderne streamlined ornament, deeply recessed plate glass, horizontal ovals and pair of paneled overhead service doors do not read in the render. Footprint is merged/too-big vs documented station, so proportions cannot be trusted until rematched.
Regression/detail check: Openings regular where coded, no spurious dormers/chimney; silhouette too plain vs stepped pilasters, signage/ovals missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 43.4m merged footprint (629m2, score 31, identity_held) with station modelled only at north portion; render is a plain flat-roof box with detached pilaster panels and no readable service bays, ovals or clipped-corner entrance
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged service-bay doors, oval windows, canopy, pilasters and clipped-corner entrance). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
