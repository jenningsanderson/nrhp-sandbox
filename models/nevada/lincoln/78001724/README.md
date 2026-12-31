---
nrhp_ref: 78001724
name: Lincoln County Courthouse
state: nevada
county: Lincoln
city: Pioche
address: Lacour St.
gers_id: 589118ce-eb5f-4f08-8855-6dd2ee556a10
overture_version: 2
status: finished
held_reason: null
lon: -114.45275755
lat: 37.931779750000004
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001724
sculpt: sculpt.py
anchor:
  lon: -114.45275755
  lat: 37.931779750000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b5d4a02f99c5cc0b8cd548847f7424008420d3afc9c5cc0d177b7b244f7424038561811fb9c5cc05b0b0e8a41f74240044fc69df79c5cc08a55287744f742401b5d4a02f99c5cc0b8cd548847f74240
  bbox:
  - -114.4528947
  - 37.9316876
  - -114.4526133
  - 37.9318705
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001724 — Lincoln County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1871-72 Million Dollar Courthouse, rectangular ~40x60 ft (12.2x18.3 m), long axis NE, brick front facade (common bond, 3 recessed bays, stone water table, brick string course, quoins) turning to rubble stone side walls, 6/6 double-hung windows with radiating brick voussoirs, semicircular fanlight over double entry, balcony over entry (Photo 1), low parapet/gable behind. Jail rear south attached by walkway - not modelled.

Heights: Eave 8.6/parapet 9.8 m: tall 2-story courthouse, Photo 1 proportions.

## Match decision

cand0 score 53.6, 2.4 m, 255.6 m2, named Million Dollar Courthouse; cand2 unnamed 230 m2 overlapping/offset SW is a duplicate footprint of same building - flagged, not claimed. u=28deg toward front NE (+u short facade), v NW stone side.
Chosen candidate index 0: score 53.6, dist 2.4 m, area 255.6 m2,
name 'Million Dollar Courthouse', evidence ['dist 2.4m', "name-sim 0.64 'Million Dollar Courthouse'"]. Anchor = footprint ring vertex-mean
(-114.45275755, 37.931779750000004), never the NRHP point [-114.45269475299995, 37.931717640000045].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 3.30, largest: uniform beige vs brick front/rubble-stone sides, weak balcony/fanlight/quoins): brick front vs rubble-stone sides/rear, recessed 3-bay front with pilasters, quoins, string course and water table, arched voussoir windows, semicircular fanlight, railed entry balcony with brackets. Regression: regular 3-bay/4-bay rhythm retained. Awaiting independent re-judge.

## Judge reviews

# Judge — 78001724 Lincoln County Courthouse

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3.5/3.5/3/2.5/4
Final scores: 3.5/3.5/3/2.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Uniform beige vs brick front turning to rubble-stone sides; balcony, fanlight, quoins/string course weak
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Brick front + rubble-stone side materials, recessed 3-bay front with voussoirs/quoins/string course, semicircular fanlight and entry balcony.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Windows over-arched vs rectangular 6/6 sash with voussoirs; quoins protrude as cream blocks, stone sides uniform gray-brown
footprintProblem: none
Regression vs stage-3: brick front vs rubble-stone sides, recessed 3-bay front, fanlight, balcony, quoins/string course and dark glazing improved; regular 3/4-bay rhythm retained.
