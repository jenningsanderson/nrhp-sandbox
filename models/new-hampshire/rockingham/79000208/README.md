---
nrhp_ref: 79000208
name: Northwood Congregational Church
state: new-hampshire
county: rockingham
city: Northwood
address: US 4
gers_id: cfb0bf7a-70ea-44ec-a22e-c086d54503ce
overture_version: 2
status: finished
held_reason: null
lon: -71.2090352
lat: 43.217281
eave_height_m: 6.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000208.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000208.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000208
sculpt: sculpt.py
anchor:
  lon: -71.2090352
  lat: 43.217281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005c7f017363cd51c08e548440d39b45402b233f2c65cd51c0b428a215ce9b454033761d0563cd51c0c76bb98ecc9b454015ede01662cd51c01f076f59cf9b454087bfcbb161cd51c01fab4a11cf9b454074ad629662cd51c0b500c864cc9b4540104dea1560cd51c02d23f59eca9b4540b80abd595ecd51c0420b64d1cf9b45402fcb8dd85dcd51c0e378f475cf9b4540d19a7a385ccd51c0d58a8054d49b45402f2416e75ecd51c009980a3bd69b45407b2e539360cd51c083989537d19b45405c7f017363cd51c08e548440d39b4540
  bbox:
  - -71.2093001
  - 43.217121
  - -71.2087537
  - 43.2174753
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 79000208 — Northwood Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Greek Revival clapboard church: full-width tetrastyle Greek Doric portico, wooden columns, full entablature continuing along sides, pediment flush-boarded tympanum, antae/pilasters behind columns and at rear corners, two panel doors flanking two-part vestibule window, small gallery windows above doors, three tall side windows each side with center mullion/transom and purple stained glass, three-part tower over portico (two box stages, belfry with paired Doric pilasters and louvered openings, full entablature/cornice, flat cap in photo).

## Match decision

Chosen cfb0bf7a score45.8 dist19.2m area780.3m2 exact name Northwood Congregational Church. Footprint merges church (19.4x14m, front NE end) with later parish-hall wing extending NE on SE side; hall modelled lower and flagged, church is the NRHP building. Rejected 1643d968 (34.8m, small neighbour).
Anchor = footprint ring vertex-mean (-71.2090352, 43.2172810), never the NRHP point
(-71.20852008299994, 43.21738273500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 64°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 6.5 m / total 15.0 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Parish hall suppressed (lower 3.2m eave, muted accent walls) and connected to the church by a low connector block, closing the detached gap so the Greek Revival church dominates; pyramid belfry cap replaced with the documented flat cap; paired Doric pilasters added at belfry corners. Judge (stage 4) 3/4/3/4/3=3.4 HELD, merged footprint.

## Judge reviews

# Judge review — 79000208 Northwood Congregational Church
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Merged parish-hall wing is modelled as a large detached block with a gap from the church; connect/suppress the hall so the Greek Revival church, not the hall, dominates
footprintProblem: merged
Section 7/photos: full-width tetrastyle Greek Doric portico, full entablature continuing along sides, flush-boarded pediment, antae, two doors flanking two-part vestibule window, gallery windows, three tall side windows per side, three-part tower with belfry and flat cap.
Portico columns/entablature, door/vestibule/gallery rhythm, three side windows per side, antae and side entablature band are present.
Belfry openings are plain rectangles without paired Doric pilasters or purple stained glass, and a pyramid cap is added where photos/text show a flat entablature cap (parapet removed).
Exact-name match is confident, but the 780.3m2 footprint merges the later parish hall; as modelled the hall is detached and nearly as prominent as the church.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Belfry openings remain plain rectangles without purple stained glass; parish hall, though suppressed, is still long
footprintProblem: merged
Improvement vs prior 3.4: hall lowered/muted and connected by low connector, closing the detached gap; pyramid cap replaced with documented flat cap and belfry corner pilasters added.
Tetrastyle portico, entablature/antae, door-vestibule-gallery rhythm and three tall side windows per side remain regular; no regression vs stage 3.
Church now dominates by height; merged footprint still flagged.
