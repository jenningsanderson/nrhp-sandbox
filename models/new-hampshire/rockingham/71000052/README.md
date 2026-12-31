---
nrhp_ref: 71000052
name: First Church
state: new-hampshire
county: rockingham
city: Exeter
address: 21 Front St.
gers_id: 4eaea3da-a643-4db3-8d05-a9477e3d796e
overture_version: 2
status: finished
lon: -70.9474361
lat: 42.980685529
eave_height_m: 9.0
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000052
sculpt: sculpt.py
anchor:
  lon: -70.9474361
  lat: 42.980685529
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001600000082d0d5b1a5bc51c0b32616f88a7d454022f6aee6a5bc51c04eebdbee8a7d45408e7e8f55a5bc51c06f08fab0837d45401d84ca09a4bc51c0632c2ee9837d4540a60bb1faa3bc51c0164d6727837d4540a653686aa3bc51c0f200bb3f837d45401efd2fd7a2bc51c0cfb40e58837d454065c39acaa2bc51c08df3925a837d4540ef92382ba2bc51c028e66a75837d4540dd9d1095a1bc51c09959958e837d454048f542a6a1bc51c057ac8669847d45403d36b863a0bc51c021510da0847d45404369b97da0bc51c05cab3dec857d45401f4b1fbaa0bc51c0d2e9d4f0887d4540134141cea0bc51c0b9e985f1897d4540309c6b98a1bc51c078faf7cf897d454084b1cfada1bc51c0bf30f4e38a7d4540e9764023a2bc51c0cb3ad2cf8a7d4540b3edb435a2bc51c06b4606b98b7d454005fa449ea4bc51c0e839d8518b7d4540b2fbe99aa4bc51c0ad4f39268b7d454082d0d5b1a5bc51c0b32616f88a7d4540
  bbox:
  - -70.9476258
  - 42.980565
  - -70.9472894
  - 42.9808265
publishable: true
held_reason: null
footprint_problem: unsure-match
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

# 71000052 — First Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1798-1801 Congregational meetinghouse/church, long axis parallel to Front St, entrance on long side in projecting two-story bay (three doors below, three windows above, window each level on sides), tower over bay with clock, octagonal belfry, lantern and dome, hip roof, cornice between window tiers and at eaves, pilasters at porch/corners, Palladian pulpit window at rear, two-story rear addition 1930, white paint. Photo Dec 1970 facing northerly: arched doors/windows, square clock tower, open octagonal belfry, domed lantern with weathervane.

## Match decision

assumptive reassignment identity_held: REJECTED top candidate 2cd1216a score25.0 dist167.2m (wrong building west); rejected b475d204 (Dudley House across Front St, 71000051) and e3f0c7f3 169.2m2 (too small for 400-seat meetinghouse+1930 rear addition). Chosen 4eaea3da score11.5 dist28.5m area607.3m2: size, projecting-bay outline (v10.3..12.8) and centroid (-70.94746,42.98070) converge with 21 Front St church location; 25-50m band with address/size/form convergence.
Chosen GERS `4eaea3da-a643-4db3-8d05-a9477e3d796e` v2, score 11.5, dist 28.5 m, area 607.3 m².
Anchor = footprint ring vertex-mean (-70.947436100, 42.980685529), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at -170°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, portico/steps, pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: open octagonal belfry and lantern (dark bell core, white piers, trim rings) replacing solid cylinders, clock faces on all four tower sides, lower-tier end-wall windows added, three-part Palladian rear window, domed cap with weathervane rod; east footprint strip remains unmodeled/identity held as before. Awaiting re-judge.

Heights eave 9.0 m / total 29.5 m. Eave 9.0m, hip ridge 12.0m, tower/dome total 29.5m from photo proportion vs two-tier facade; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged in match decision.

## Judge reviews

# Judge review — 71000052 First Church
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Open the octagonal belfry with arched openings and add clock faces to the other tower sides
footprintProblem: unsure-match
Long-axis meetinghouse, projecting 2-story entrance bay, hip roof, 1930 rear addition and tower stack read correctly in silhouette.
Belfry and lantern are solid cylinders and the dome is a cone; photo shows open arched belfry, lantern and domed cap with weathervane.
Entrance bay 3 arch doors/windows and two window tiers with mid cornice are good; side lower-tier windows are missing.
Palladian pulpit window is a single arch, not three-part; clock is one disc only though text records faces on multiple sides.
Assumptive reassignment is well argued (bay outline, size, Dudley rejected) but model leaves the footprint's east strip unmodeled, capping footprint fit.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Verify the assumptive identity and account for the footprint's unmodeled east strip; dome is still a dark cone over a heavy lantern core
footprintProblem: unsure-match
Open octagonal belfry/lantern with piers over a dark bell core, clock discs on all four tower sides, lower-tier end windows and three-part Palladian rear window fix the prior largest discrepancy.
Improvement vs prior mean 3.40; regression check clean — window tiers stay regular, no unevidenced complexity added.
Footprint fit stays capped at 3 by the assumptive reassignment and unmodeled east strip, not by the modeled church form.
