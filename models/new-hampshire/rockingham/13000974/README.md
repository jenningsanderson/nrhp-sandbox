---
nrhp_ref: 13000974
name: Beach Club, The
state: new-hampshire
county: rockingham
city: Rye
address: 2450 Ocean Blvd.
gers_id: 3f804bc5-05a1-4731-bb99-d8f54759f3a7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-1): reassigned 645m2 merged clubhouse+South
  Locker footprint ~18m from nomination coordinates, identity_held merged; scalloped
  Queen Anne gables/Tudor vergeboards token (JUDGE, mean 2.80 HELD)'
lon: -70.765189114
lat: 42.978054218
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000974
sculpt: sculpt.py
anchor:
  lon: -70.765189114
  lat: 42.978054218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000aded3724ffb051c07c8f4479307d4540d1ac1166ffb051c0e909f0822d7d454062c1583afab051c090c4268d2c7d4540509b8246fab051c00d8ae6012c7d454022c731edf6b051c0965984622b7d45406a036674f6b051c05ea4abcf307d45401117258df6b051c04662ddd3307d4540406daf60f6b051c0c263e4d1327d4540b2e0d979f6b051c03f6b2343337d45401d661eaff6b051c0093ebc9d337d45407ce184f8f6b051c0aa6395d2337d4540e178e349f7b051c051604bd9337d4540c376418ef7b051c00f71bdb7337d454081fae0c6f7b051c0b6114f76337d4540e04735ecf7b051c0ec3eb61b337d454046b18119f8b051c00b027514317d4540dae38574f8b051c040b91226317d4540cec29e76f8b051c0f9c4950e317d4540e5e72bedf9b051c03ae23554317d45405c774e0efab051c047205ed72f7d4540af8916eafab051c0c4cb7800307d454020e637f1fab051c088b3c7b02f7d4540aded3724ffb051c07c8f4479307d4540
  bbox:
  - -70.7655883
  - 42.9778865
  - -70.7650377
  - 42.9781448
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-1): reassigned 645m2 merged
    clubhouse+South Locker footprint ~18m from nomination coordinates, identity_held
    merged; scalloped Queen Anne gables/Tudor vergeboards token (JUDGE, mean 2.80
    HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000974 — Beach Club, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF: clubhouse = 1.5-story 5-bay wood-frame c.1882 west (white, blue-gray trim, Queen Anne scalloped gable shingles, cross-gable dormer over entry, shed porch) + 1.5-story 2-bay stone-walled 1899 east (uncoursed beach stone, large tapering front chimney, shed dormer, Tudor east gable cantilevered pediment/scrolled vergeboards/brackets) side-gable asphalt roof exposed eaves + 1930s 1-story north addition five-sided end (Bubble Room). South Locker west with 4 parallel end gables adjoining.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED tranche top by distance from offset NPS point (199-290m, unnamed). Reassigned 3f804bc5: centroid ~18m from nomination lat/lon 42.978179,-70.765359, area645 ML+OSM merged clubhouse+South Locker west tail; clubhouse modelled east/central, locker as low secondary massing flagged. identity_held merged.
Chosen GERS `3f804bc5-05a1-4731-bb99-d8f54759f3a7` v2, identity: assumptive identity_held: merged footprint incl. South Locker.
Anchor = footprint ring vertex-mean (-70.765189114, 42.978054218), never the NRHP point [-70.76488557799996, 42.98022511600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 0° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

5. Fix (judge largest discrepancy): South Locker separated by a clear gap, lowered/shrunk with low parallel end gables so it no longer reads as a full west wing; east section walls + tapering front chimney recoloured uncoursed beach-stone (accent), windows dark; Bubble Room rebuilt five-sided/chamfered; Tudor east-gable cantilevered pediment+brackets and stone-section dormer added. Merged-footprint identity remains held.

Heights eave 4.8 m / total 7.6 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 13000974 Beach Club, The
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged South Locker modelled as full west wing and stone east section/chimney rendered blue-grey trim colour; separate locker, use uncoursed-stone tone.
footprintProblem: merged
West 5-bay wood section, east 2-bay section, north addition and shed porch broadly present, but complex reads as one long low bar.
Cross-gable dormer, scalloped gables, Tudor cantilevered pediment/vergeboards and five-sided Bubble Room largely missing/squared.
White/blue-grey trim plausible west; stone wall and tapering chimney wrongly blue accent.
Footprint 645 m2 merges clubhouse+South Locker; identity held, footprint fit poor.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 645 m2 footprint still caps fit; scalloped Queen Anne gables and Tudor vergeboards remain token.
footprintProblem: merged
Improvement vs prior 2.60: South Locker is lower/separated with documented parallel gables, east walls and tapering chimney are now beach-stone toned, and Bubble Room is five-sided.
No regression vs stage 3; added gable/pediment detail is evidence-based, but complex still reads as a long low bar and identity remains held.
