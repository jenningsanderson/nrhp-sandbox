---
nrhp_ref: 86002251
name: US Post Office and Courthouse--Littleton Main
state: new-hampshire
county: grafton
city: Littleton
address: 165 Main St.
gers_id: d3c6d7b7-34fc-4604-b39c-e8c260de61df
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-3): reassigned/fragment identity held,
  rear wing inferred from adjacent fragment area not rooted in chosen GERS outline,
  footprint fit 2 (JUDGE stage-6 re-judge)'
lon: -71.78065315
lat: 44.307126925
eave_height_m: 11.0
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002251
sculpt: sculpt.py
anchor:
  lon: -71.78065315
  lat: 44.307126925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000450da661f8f151c0e91e23ea4f2746405fffbffbf4f151c0fc1fbb664d27464036559c0ff4f151c0e31934f44f2746401c638275f7f151c065d8727852274640450da661f8f151c0e91e23ea4f274640
  bbox:
  - -71.780785
  - 44.3070496
  - -71.7805213
  - 44.3072043
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-3): reassigned/fragment identity
    held, rear wing inferred from adjacent fragment area not rooted in chosen GERS
    outline, footprint fit 2 (JUDGE stage-6 re-judge)'
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002251 — US Post Office and Courthouse--Littleton Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: identity_held reassigned main-block footprint; rear wing in adjacent footprint excluded; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1933 three-story variegated brick (English bond) post office/courthouse, white marble base/portico/columns/window trim/quoins/string course/frieze/cornice/cupola; broad granite steps to slate terrace, recessed arched entrance fanlight flanked by arched casements, two-story Ionic portico four columns with large double-hung windows panelled below, marble feature panels, smaller third-floor windows, pediment elliptical window, roof balustrade, marble cupola; two-story wing behind main block with arched first-floor windows. Photo front elevation viewed.

## Match decision

Chosen GERS `d3c6d7b7-34fc-4604-b39c-e8c260de61df` v2, score 23.2, dist 16.8 m,
area 182.3 m², sources OpenStreetMap, Microsoft ML Buildings. Assumptive identity_held REASSIGNED: top 8976a003 score34 6.0m 117.8m2 irregular north fragment rejected as rear two-story wing; chosen d3c6d7b7 16.8m score23.2, 182.3m2, 18.6m front x 9.8m deep rectangle on Main St (south) side fits 3-story main block frontage in photo. Wing in adjacent footprint not modelled; identity held.
Anchor = footprint ring vertex-mean (-71.78065315, 44.307126925), never the NRHP point
(-71.78071019899994, 44.307355795000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -27.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): two-story rear wing now modelled behind the main block (15x7.8m = 117m2, matching the adjacent fragment footprint area) with cornice, string courses and regular arched first-floor + second-floor windows on rear and sides; marble cupola enlarged (square base, r=1.72 drum with 8 columns and arched openings, entablature ring, larger cone + finial, was a tiny cone); marble quoins added at front corners. Main-block bay rhythm unchanged; identity/fragment held as recorded.

6. Stage-6 fix (re-judge after stage 5): reassigned/fragment identity remains held and the rear wing is still inferred from the adjacent fragment area, not rooted in the chosen GERS outline (noted honestly, unchanged); geometry improvement -- marble feature panels below portico/side windows with marble sills, dentil frieze under the main cornice (front+sides), roof balustrade carried round sides/back, marble quoins added at rear corners, and pediment elliptical window modelled. Main bay rhythm unchanged.

Heights eave 11.0 m / total 15.6 m. Eave 11.0m three stories / total 15.6m incl marble cupola, photo proportion; Overture height 4.3m rejected as fragment height.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 86002251 US Post Office and Courthouse--Littleton Main
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Rear two-story wing is excluded and marble cupola is a tiny cone; model wing and enlarge cupola.
footprintProblem: fragment
Three-story brick main block, recessed arched entrance and two-story Ionic portico are recognisable.
Arched first-floor and tall portico windows with smaller third-floor sash are regular.
Marble trim/portico reads white, but quoins/string courses/feature panels are simplified; roof balustrade present.
Reassigned main-block footprint excludes the adjacent rear wing; identity/fragment held.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.4
Verdict: HELD
Largest discrepancy: Reassigned/fragment identity remains held; rear wing is inferred from adjacent fragment area, not rooted in the chosen GERS outline.
footprintProblem: fragment
Stage-5 models the two-story rear wing with regular arched windows, enlarges the marble cupola (drum, columns, arches, cone), and adds front quoins; main bay rhythm unchanged.
No regression vs stage 3. Improvement over prior 3.0, but fragment footprint fit still fails.

## Re-judge after stage 6
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Reassigned/fragment identity remains held; rear wing inferred from adjacent fragment area, not rooted in chosen GERS outline.
footprintProblem: fragment
Stage-6 marble feature panels/sills, dentil frieze, balustrade carried round, rear quoins and pediment elliptical window complete the documented marble trim with regular bay rhythm and no regression vs stage 3/5.
Improvement over prior 3.4 and mean clears 3.5, but footprint fit <3 keeps verdict HELD.
