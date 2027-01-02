---
nrhp_ref: '02000112'
name: Gunter Building
state: north-carolina
county: mitchell
city: Spruce Pine
address: 288 Oak Ave.
gers_id: 37630a99-3469-427d-98e3-4e2307fe7aa6
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held mild: unnamed footprint score 37.1 in contiguous
  row'
lon: -82.06830755
lat: 35.9157624
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000112
  substitute_text: https://files.nc.gov/historic-preservation/nr/ML0016.pdf
sculpt: sculpt.py
anchor:
  lon: -82.06830755
  lat: 35.9157624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046abff185f8454c05f23ee563bf54140a54e4013618454c0e4a320d335f54140acfd42345f8454c0b0c4a81034f541404d5a023a5d8454c02a44769439f5414046abff185f8454c05f23ee563bf54140
  bbox:
  - -82.068425
  - 35.9156514
  - -82.0681901
  - 35.9158734
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held mild: unnamed footprint score 37.1 in
    contiguous row'
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000112 — Gunter Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://files.nc.gov/historic-preservation/nr/ML0016.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

ca.1941 two-story-plus-basement stone commercial (Belk-Broome), three-bay facade facing north on Oak Ave at SW corner Oak/Topaz, four bays deep; river-tumbled micaceous biotite stone all walls, deeply recessed mortar, vertical stone courses as lintels/sills, floor division, cornice and parapet coping; storefront/display windows nearly intact, off-center front entrance, transoms covered; stone pilasters wrap corners and divide front/east elevations; 1/1 windows single/double/triple, NE corner window wraps; east elevation basement delineated, rear south three bays. Front taken as NE short end (+v in rotated frame) - flagged inference from footprint long axis NW-SE.

## Match decision

Chosen GERS `37630a99-3469-427d-98e3-4e2307fe7aa6` v1, score 37.1, dist 2.9 m,
area 257.3 m², candidate name None, sources OpenStreetMap.
score 37.1, dist 2.9m, area 257.3m2, unnamed, margin 15.5; nearest by far in contiguous row, identity good but unnamed - identity_held mild.
Anchor = footprint ring vertex-mean (-82.06830755, 35.9157624), never the NRHP point
([-82.06825084299999, 35.91568349900007]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×24.5 m frame (u at 30°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.

Eave/parapet 8.6m, low roof 9.3m inferred from documented two stories plus basement on sloping lot; no Overture height. Palette WALL=[0.42, 0.4, 0.38, 1] ROOF=[0.34, 0.34, 0.36, 1] ACCENT=[0.25, 0.27, 0.3, 1],
texture stone. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 02000112 (independent judge J3)

Scores: 3.5/3/3/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: 13.5x24.5 m rectangle (331 m2) fills a 257.3 m2 parallelogram footprint, and the off-center entrance overlaps a storefront display window
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: two-story-plus-basement stone commercial block with parapet/low roof and three-bay front/four-bay depth is right in type; front orientation (NE short end) is flagged inference. Openings: storefront display windows and upper 1/1s present but grouped single/double/triple pattern and NE corner wrap window are missing, west wall fenestrated like east, door/display overlap at t=0.63 vs t=0.5. Features: stone pilasters front/east, floor-division and cornice/parapet bands present; transoms, lintel/sill courses absent. Materials: dark grey stone is plausible for micaceous biotite but reads near-black and uniform; deeply recessed mortar not conveyed. Footprint: unnamed nearest candidate, identity good but geometry overshoots polygon by ~29%.

## Regression / detail check

Regression/detail: bay rhythm regular; door-over-window overlap is the detail defect. Silhouette clean — no signage, dormers or chimneys invented, parapet coping band correct.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.
