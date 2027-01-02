---
nrhp_ref: '100011662'
name: Gladstone Academy
state: north-carolina
county: stanly
city: Misenheimer
address: 48210 Wesley Chapel Road
gers_id: 1f6d9379-b231-43fb-80d8-bb52c0aa8f88
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.28821673
lat: 35.48208903
eave_height_m: 4.1
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011662
  substitute_evidence: https://www.dncr.nc.gov/news/press-releases/2025/10/15/national-register-adds-7-north-carolina-historic-places
sculpt: sculpt.py
anchor:
  lon: -80.28821673
  lat: 35.48208903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b4c1d375721254c0aa66310cb3bd4140976945e5701254c0bc47ecc9b2bd414020ac10a0701254c002a08a1bb7bd414024045031731254c096e99788b7bd414018117b57731254c044dd0720b5bd4140c5d0a057721254c09db23ff5b4bd4140b4c1d375721254c0aa66310cb3bd4140
  bbox:
  - -80.2882899
  - 35.4820187
  - -80.2881241
  - 35.4821635
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011662 — Gladstone Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1894 Gladstone Academy school (later church), double-hung replacement windows matching originals documented; no architectural description in sources found. NPS PDFs 1965-byte placeholders. One-story front-gable frame form, porch, colors and bay rhythm are INFERENCE from footprint (173.7m2, Overture height 3.87m) and period school type - flagged held.
Substitute evidence cited: https://www.dncr.nc.gov/news/press-releases/2025/10/15/national-register-adds-7-north-carolina-historic-places (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `1f6d9379-b231-43fb-80d8-bb52c0aa8f88` v4, score 39.3, dist 0.7 m,
area 173.7 m², sources Microsoft ML Buildings.
Score 39.3, dist 0.7m, 173.7m2, margin 26.3 over 247.6m2 neighbour north.
Anchor = footprint ring vertex-mean (-80.28821673, 35.48208903), never the NRHP point [-80.28817199999997, 35.482161000000076].
Identity: confident match.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-7, 7, -7.5, 7.5, 4.1, 'gable_v', 7.3)] on u-axis at 6°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.93, 0.9, 0.82, 1], roof [0.36, 0.36, 0.38, 1], accent [0.55, 0.36, 0.29, 1], texture wood.
Heights eave 4.1 m / total 7.8 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 100011662 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 2/2/2/2/2.5 = 2.10
Verdict: HELD
Largest discrepancy: Essentially no architectural evidence: NPS PDFs are placeholders and the substitute press release gives no description, so the square 14x15 m front-gable block, porch, arched gable window, chimney, colours and bay rhythm are all period-type inference, not this building.
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Rect area 210 m2 vs 173.7 m2 footprint (~21% over) and near-square plan is implausible for a c.1894 academy; eave 4.1 m contradicts Overture height 3.87 m cited in README, roof ridge 7.3 m vs stated total 7.8 m. Only documented fact (double-hung windows) is not distinguishable in generic punched openings.

## Regression / detail check
Openings are regular but invented; arched attic window and entry porch are silhouette detail without evidence. Needs nomination/photos (2025 listing — obtain NC HPO file) and a footprint-true plan before re-judge.
