---
nrhp_ref: 09000869
name: McCormick House
state: colorado
county: las-animas
city: Trinidad
address: 1919 Pinon St.
gers_id: d2687ec2-4990-4b66-b728-509f9b67d528
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.52051591666667
lat: 37.18222996666667
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000869
sculpt: sculpt.py
anchor:
  lon: -104.52051591666667
  lat: 37.18222996666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000066B098C750215AC07685E39E5397424012537D4251215AC005E4A66153974240AD5FFAA850215AC06C2B5151509742400827FD184E215AC09548A29751974240259930F54E215AC0F81510FF55974240E88EB40A51215AC0409AFBF55497424066B098C750215AC07685E39E53974240
  bbox:
  - -104.5205847
  - 37.1821386
  - -104.5203917
  - 37.1823119
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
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

# 09000869 — McCormick House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): 1891 Queen Anne massive facade large bay left round tower right recessed entrance two-story Colonial porch center square pillars sunburst balustrade, second balcony fishscale, hipped dormer three windows, lower cross gables.

## Match decision

assumptive nearest score23 dist17m 214m2 tied margin0 with 82m2 outbuilding; size convergence house chosen flagged.
Chosen GERS `d2687ec2-4990-4b66-b728-509f9b67d528` v4, score 23.3, dist 16.7 m,
area 214 m², margin 0.0, sources Microsoft ML Buildings, Overture height 4.298131942749023, name None, evidence ['dist 16.7m'].
Anchor = footprint ring vertex-mean (-104.52051591666667, 37.18222996666667), never the NRHP point [-104.52039094499997, 37.18202022300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.6×14.5 m block (u at -72.6°, front +v), hip roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 9.8 m — Overture 4.3m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 09000869 McCormick House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/3 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: round tower and two-story porch present vs text, but large left bay, recessed entrance, sunburst balustrade/balcony and fishscale detail weak
footprintProblem: unverified-identity — assumptive tied match
