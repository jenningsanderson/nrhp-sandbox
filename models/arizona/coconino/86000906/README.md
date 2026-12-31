---
nrhp_ref: '86000906'
name: La Cuidad de Mexico Grocery
state: arizona
county: coconino
city: Flagstaff
address: 217 S. San Francisco
gers_id: 482281e2-c4c3-4b64-9635-e4041c7c2b65
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64983911666667
lat: 35.19398435
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000906
sculpt: sculpt.py
anchor:
  lon: -111.64983911666667
  lat: 35.19398435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000430a54b593e95bc0506caa93d8984140b98d06f096e95bc08479347ada9841400525164298e95bc093f7167bd4984140d03f660c98e95bc010470d5cd4984140a0cf36ed98e95bc0ad03d660d098414096d1c8e795e95bc090662c9ace984140430a54b593e95bc0506caa93d8984140
  bbox:
  - -111.6499589
  - 35.193805
  - -111.6496404
  - 35.1941674
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000906 — La Cuidad de Mexico Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 2.60 (see JUDGE.md).

## Evidence

Text+Photos not digitized; inventory form via NPS asset OCR: La Cuidad de Mexico Grocery, 1923, Neo-Colonial, 2 stories, 50x100 ft, adobe/stone/brick, tufa stone/brick/wood/stucco walls, concrete/stone foundation, hip roof, exposed rafters, 1/1 double-hung wood windows, central/recessed storefront doors, segmental-arched display windows; locally rare two-story store/residence. Mapillary distant, not determinative.

## Match decision

Chosen GERS `482281e2-c4c3-4b64-9635-e4041c7c2b65` v1, score 34.9, dist 5.1 m,
area 664.0 m², margin 6.2 over next candidate, sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-111.64983911666667, 35.19398435), never the NRHP point (-111.64967188999998, 35.19390378000003).
Identity/held flags: awaiting independent judge; footprint 664m2 vs documented ca.465m2 (merged/too-big), documented block modelled within footprint; NPS text/photos not digitized

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×30.0 m modelled block centred
   (OU,OV)=(4.0,1.0) in footprint frame, front (+v) azimuth 105°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): block set to documented 50x100ft (15.2x30.0m) centred within merged 664m2 footprint; mixed materials legible: tufa/stone ground floor, stucco upper story, brick front piers; exposed rafter brackets on all elevations; paired segmental-arch display panes, plain sign band no lettering. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 7.0 m / total 9.4 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stone texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000906 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: footprint 664 m2 vs documented 50x100 ft (ca.465 m2) is merged/too-big, and features beyond storefront arches, a sign band and brackets (exposed rafters, mixed tufa/brick/stucco walls) are not legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory OCR only (NPS not digitized, Mapillary distant). Two-story hip-roof store/residence massing, central recessed entry, segmental-arched display windows and four upper front windows match the form; modelled block 432 m2 is close to documented area. Stone texture/palette simplifies the documented mixed materials.

Regression/detail check: Windows regular; signage band without lettering correct; no invented dormer/chimney. Detail thin rather than regressive.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint 664 m2 vs documented 50x100 ft (ca.465 m2) is merged/too-big, so centred documented block placement is unverified; NPS evidence not digitized
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Block set to documented 15.2x30.0 m within merged footprint; mixed materials now legible (tufa/stone ground floor, stucco upper, brick piers), exposed-rafter brackets all elevations, paired segmental-arch display panes, plain sign band. Two-story hip massing matches inventory OCR; footprint/evidence caps hold below bar.

Regression/detail check: No regression vs stage-3: windows/display panes regular, signage band without lettering correct, no invented dormer/chimney; added brackets/material bands are documented detail.
