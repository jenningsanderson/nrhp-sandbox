---
nrhp_ref: '84003347'
name: McClain County Courthouse
state: oklahoma
county: mcclain
city: Purcell
address: Courthouse Sq.
gers_id: 77af75bf-2400-4c02-abc2-cae27088d464
overture_version: 2
status: finished
held_reason: null
lon: -97.361445
lat: 35.01322543333333
eave_height_m: 10.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003347
sculpt: sculpt.py
anchor:
  lon: -97.361445
  lat: 35.01322543333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000553607631f5758c068cd8fbfb4814140d64dcef5225758c01a5e5a1eb581414041bc0919235758c08dafe2f9b1814140a7f74322235758c040a20914b1814140d6a9f23d235758c0428067d6ad81414055922bab1f5758c08fef9c77ad814140553607631f5758c068cd8fbfb4814140
  bbox:
  - -97.361526
  - 35.0131063
  - -97.3612907
  - 35.0133398
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003347 — McClain County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1928 three-story approximately square red-brick courthouse, partial attic story of shaped reinforced-concrete slabs housing jail, each side central facade of four pairs of fluted pilasters framing three window bays on 2nd/3rd floors supporting stone cornice/frieze (front inscribed MCCLAIN COUNTY), centered recessed ground entrances on all four sides framed in white stone, round white medallions above ground-floor windows, multi-paned windows, flat roof. Photo 1 (front facing SW) viewed.

## Match decision

Chosen GERS `77af75bf-2400-4c02-abc2-cae27088d464` v2, score 130.0, dist 0.0 m,
area 491.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score 130.0 point-in-footprint, exact name 'McClain County Courthouse', area 491.6 m2, 20.7x25.9 m; margin 85.9 over sheriff's office neighbour. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.361445, 35.01322543333333), never the NRHP point
(-97.36139332199997, 35.013257270000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.02×24.63 m frame on footprint axes (u at -3.65°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

Heights eave 10.8 m / total 12.4 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — mcclain/84003347 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: partial attic/jail story is a plain trim slab inset from all walls, more prominent and less shaped than nomination concrete-slab attic
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Approximately square three-story red-brick block, flat roof, four-pilaster/three-bay central facades on all sides, recessed centred entrances, round medallions, stone cornice/frieze and steps match photo/text. Regression/detail: window rhythm regular on every elevation; inscription omitted appropriately, no invented dormers/chimneys.
