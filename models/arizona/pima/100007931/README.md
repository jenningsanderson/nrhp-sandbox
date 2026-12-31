---
nrhp_ref: '100007931'
name: Jacobson House
state: arizona
county: pima
city: Tucson
address: 5645 North Campbell Ave.
gers_id: 91f07a06-d6ba-49a1-9c65-d8b2663d6481
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93668937
lat: 32.30885265
eave_height_m: 5.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007931
  substitute_evidence: https://www.tucsonaz.gov/files/sharedassets/public/v/1/city-services/planning-development-services/documents/jacobson_house_tucson_nr_form_hsrc_draft_web.pdf
sculpt: sculpt.py
anchor:
  lon: -110.93668937
  lat: 32.30885265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000005a1aaec4f2bb5bc0d7d41e9b892740402bdec83cf2bb5bc0e9537d9d8a27404066f3dd52f3bb5bc02a5778978b274040fa53f4d1f3bb5bc0dd499fb18a27404030f488d1f3bb5bc042cd902a8a2740407da53d6ff4bb5bc0ad0dba298a274040b345d26ef4bb5bc00eee186888274040ace122f7f4bb5bc0792e42678827404018224cf6f4bb5bc0e6dc3708842740409b4bbbe2f3bb5bc07b9c0e0984274040300b92e3f3bb5bc09839b8cf85274040cdc75ae8efbb5bc0eb3713d3852740409727c6e8efbb5bc0205f420587274040bb42c472f0bb5bc0205f4205872740401a620674f0bb5bc04e33935e8a2740409694bbcff1bb5bc0b973bc5d8a2740408485eeedf1bb5bc0e33a21cf892740403da87ae8f1bb5bc0134f2ca688274040a8fc10c0f2bb5bc08594449b882740405a1aaec4f2bb5bc0d7d41e9b89274040
  bbox:
  - -110.9368265
  - 32.3087168
  - -110.9365178
  - 32.3089475
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007931 — Jacobson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

Judith Chafee Jacobson House 1975-77 Modern Movement: rectangular E-W elongated geometric volumes, painted concrete slump block + exposed site-cast concrete beams, aluminum window walls/sliding glass/clerestory ribbons, south elevation 9ft, central living/weaving/reading volume 18ft4 south/16ft4 north, dining 12ft8/10ft4, entrance south, large north windows to Catalinas, courtyards outdoor rooms, garage west. NPS PDFs not digitized; City of Tucson nomination form Section 7 used.

## Match decision

Chosen GERS `91f07a06-d6ba-49a1-9c65-d8b2663d6481` v2, score 90.0, dist 0.0 m,
area 421.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 421.6m2, no near rival; stepped volumes shrunk centred.
Second candidate: score 0.0, dist 287.4 m, area 408.6 m², GERS ed185c0d-63a8-4681-ba77-a0b7a32a5680.
Anchor = footprint ring vertex-mean (-110.93668937, 32.30885265), never the NRHP point
(-110.93667199999999, 32.30881900000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 27×22 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): west garage distinct (wide dark openings), courtyard/outdoor-room voids between stepped volumes with paving/low slump-block walls/pergola beams/sliding glass, north tall glass + clerestory hierarchy, pale flat roofs; regression: stepped heights/beam bands/slump-block palette retained.

Palette WALL=[0.90, 0.86, 0.79, 1]; ROOF=[0.83, 0.80, 0.74, 1]; ACCENT=[0.06, 0.09, 0.11, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 5.6 m / total 5.9 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100007931 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: courtyards/outdoor rooms and west garage not legible; north glass/clerestory hierarchy hidden in render
footprintProblem: none

Critique: Elongated stepped geometric volumes, tall central volume at documented ~5.6 m, cast-concrete beam bands, north window walls/clerestories and pale slump-block palette match substitute Tucson nomination (NPS stub labelled). Point-in-footprint, no rival.

Regression/detail check: Openings regular ribbons, no invented chimneys/dormers/signage. Massing steps are documented; courtyard voids are missing, not over-complicated.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: courtyards/outdoor rooms, west garage and north glass/clerestory hierarchy still not legible; reads as two parallel stepped slabs
footprintProblem: none

Critique: Elongated stepped volumes at documented heights, cast-concrete beam bands, clerestory slits and pale slump-block palette, gap between volumes present; but garage wide openings, pergola/courtyard detail and tall north glass do not read in render. Substitute Tucson text, NPS stub labelled; palette-judged materials.

Regression check: Regression vs stage-3: stepped heights/beam bands retained, pale roofs replace grey; openings regular ribbons, no invented chimneys/dormers/signage; fix added voids but legibility gain is marginal.
