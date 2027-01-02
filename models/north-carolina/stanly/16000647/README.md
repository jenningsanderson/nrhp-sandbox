---
nrhp_ref: '16000647'
name: Richfield Milling Company
state: north-carolina
county: stanly
city: Richfield
address: 303 S. Main St.
gers_id: 7387a2ee-d567-4be8-a37a-0079f768e8d6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.26073503
lat: 35.46589785
eave_height_m: 9.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000647
  substitute_evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000647.pdf
sculpt: sculpt.py
anchor:
  lon: -80.26073503
  lat: 35.46589785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000023a69fcbaf1054c04ec9833ea2bb414018e71489ae1054c0fb88a93ea1bb41409c9d561bad1054c07b270b04a6bb414011c5e40db01054c0987cfd5aa8bb41402d8d04bfb21054c0ae39515c9fbb4140c324010fb11054c07ae40f069ebb414023a69fcbaf1054c04ec9833ea2bb4140
  bbox:
  - -80.2609098
  - 35.46576
  - -80.2605656
  - 35.4660753
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: 2aa873d4-d181-4d50-8e59-d6653f62d4ce F3
  rejudge_agent: 952da55d-1dbf-4f6c-9efd-e81fda5cf3af RJ3 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000647 — Richfield Milling Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: judge stage-4 scores 3/2.5/3/3/3 = 2.90, HELD (see JUDGE.md); stage-5 fix below, awaiting re-judge.

## Evidence

c.1910 three-story heavy-timber/frame roller mill, weatherboard walls, concrete foundation, attached c.1960 one-story NE warehouse, two-story shed-roof rear extension, detached metal silo SW, narrow grain elevator displaced from the roof to the ground behind/SW of the mill by 2016 (modelled in its current ground position, stage-5). NPS Text PDF digitized, Section 7 read; Photos placeholder, no photo viewed.
Substitute evidence cited: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000647.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `7387a2ee-d567-4be8-a37a-0079f768e8d6` v4, score 90.0, dist 0.0 m,
area 491.5 m², sources Microsoft ML Buildings.
Score 90.0 point-in-footprint, 491.5m2 merged mill+addition footprint.
Anchor = footprint ring vertex-mean (-80.26073503, 35.46589785), never the NRHP point [-80.26078999999999, 35.465850000000046].
Identity: confident match.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-16, 10, -7, 7, 9.6, 'gable_u', 12.6), (10, 19, -6, 6, 4.2, 'shed', 5.4)] on u-axis at 64°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.
5. Fix round (stage-5, addressing the judge's largest discrepancy): grain elevator moved off the rooftop to its current ground position behind/SW of the mill per the nomination (removed from roof 2010, 15 ft tall, low-slope metal gable, side windows); total height drops 15.6 m to 12.6 m (mill ridge); two-story shed-roof rear extension added at the SE end; warehouse/gable-end/rear fenestration added.

Palette wall [0.82, 0.78, 0.7, 1], roof [0.55, 0.57, 0.58, 1], accent [0.45, 0.42, 0.38, 1], texture wood.
Heights eave 9.6 m / total 12.6 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 16000647 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Rooftop grain elevator is modelled in its original position although the nomination (Section 7 read) says it was displaced to the ground by 2016 — the map would show a silhouette that no longer exists; detached silo is placed approximately outside the footprint.
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Three-story mill + one-story shed warehouse massing and weatherboard palette are broadly right and rects (~472 m2) fit the 491.5 m2 merged footprint, but openings are sparse/invented: north upper-only, warehouse two doors and no windows, gable ends blank, two-story shed-roof rear extension absent. No photo viewed (photos placeholder).

## Regression / detail check
Windows regular where placed; silhouette detail (elevator, silo cone) is prominent but temporally wrong/approximate. Fix elevator to current state or omit, add rear extension and warehouse fenestration from nomination photos.

## Re-judge RJ3 (stage-5, independent — not the sculptor/fixer)
Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Detached silo and ground-position grain elevator are placed approximately outside the merged footprint (silo reads oversized/tall in render), and the warehouse shed roof shows a floating/open gap against the mill wall.
footprintProblem: one-of-several
Critique: Stage-5 fix verified: grain elevator moved off the roof to its current ground position behind/SW of the mill (15 ft, low-slope gable, side windows), total height now the 12.6 m mill ridge, two-story shed-roof rear extension added, warehouse/gable-end/rear fenestration added. Mill+warehouse+extension rects ~502 m2 vs 491.5 m2 footprint. Opening positions on rear/warehouse remain partly invented (no photo viewed) and weatherboard/metal colours are plausible but unverified.
Regression/detail check: No window-regularity regression vs stage-3; temporally-wrong rooftop silhouette removed, which is the key detail fix. Remaining silhouette risk is silo scale/placement. Below pass bar on mean.
