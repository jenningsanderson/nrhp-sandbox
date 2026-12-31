---
nrhp_ref: 79000210
name: South Parish
state: new-hampshire
county: rockingham
city: Portsmouth
address: 292 State St.
gers_id: cd16228c-55a1-4843-b06e-37cd8d938290
overture_version: 2
status: finished
held_reason: null
lon: -70.757601
lat: 43.0754819
eave_height_m: 8.0
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000210
sculpt: sculpt.py
anchor:
  lon: -70.757601
  lat: 43.0754819
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007d699b2c7fb051c0c7287403aa8945403df9aa4b7cb051c01fa74302a18945403f08b76b78b051c0b8d562a6a3894540b5183c4c7bb051c0cb97bca6ac894540af867ab07bb051c0b4f9c962ac894540919be1067cb051c0e9f2e670ad894540841266da7eb051c07929d082ab8945406c5d6a847eb051c06daf6076aa8945407d699b2c7fb051c0c7287403aa894540
  bbox:
  - -70.7577621
  - 43.0752261
  - -70.7573499
  - 43.0756055
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 79000210 — South Parish

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1824-26 Rockport granite church, quarry-faced ashlar, hammered granite basement courses; 92x66ft, 26ft basement to coving, portico projecting 17ft narrower than facade on four Tuscan granite columns (29in base) + four pilasters, three doorways in arched niches with voussoirs, continuous granite steps three sides, five arched side windows rising nearly to angular stone cornice, granite belfry with low hipped roof above ridge, four arched louvered openings.

## Match decision

Chosen cd16228c score54.3 dist2.4m area764.2m2 named South Church, class church; 21.3m width = 66ft facade, portico projection in footprint. Footprint depth 37.5m exceeds 92+17ft=33.2m, so rear 5.6m modelled lower as merged/added length and flagged. Rejected 0d3f885d Daily Times Building (named neighbour).
Anchor = footprint ring vertex-mean (-70.7576010, 43.0754819), never the NRHP point
(-70.75747567699995, 43.07555518500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 25°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 8.0 m / total 14.8 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000210 South Parish
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Rear 5.6m over-length is modelled as a lower second gabled block, creating a stepped roof absent from the 92x66ft church; verify rear footprint/addition and simplify
footprintProblem: too-big
Section 7/photo: Rockport granite quarry-faced ashlar, hammered granite basement, 92x66ft, portico projecting 17ft on four Tuscan granite columns plus four pilasters, three arched-niche doorways, continuous steps, five arched side windows to angular cornice, granite belfry with low hipped roof and four arched louvered openings.
Model captures granite massing, portico columns/pilasters/entablature, three arched doors, five arched windows per side, cornice/basement bands and belfry openings.
Candidate.gltf was absent in the building dir; judgement used rounds/stage-3.gltf plus sculpt.py geometry, which README identifies as the candidate.
Named South Church match at 2.4m and 66ft facade width are convincing, but footprint depth exceeds documented 92+17ft, hence too-big footprint fit.
