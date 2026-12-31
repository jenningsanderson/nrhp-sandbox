---
nrhp_ref: 79000207
name: New Hampshire Bank Building
state: new-hampshire
county: rockingham
city: Portsmouth
address: 22--26 Market Sq.
gers_id: 0e3e5e2e-8c6f-4d39-8125-d6f22005bc38
overture_version: 1
status: finished
held_reason: null
lon: -70.7570471
lat: 43.0767352
eave_height_m: 8.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000207
sculpt: sculpt.py
anchor:
  lon: -70.7570471
  lat: 43.0767352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006f47382d78b051c04ddbbfb2d2894540996d5d2077b051c085a4051ece89454013cda89e71b051c06bcc90cfd0894540498446b071b051c054e6e61bd189454019a4857071b051c06b56c73bd1894540840f255a72b051c0ce99fe36d5894540b4efe59972b051c04ce9f417d5894540e9a683ab72b051c034034b64d58945406f47382d78b051c04ddbbfb2d2894540
  bbox:
  - -70.757335
  - 43.0766027
  - -70.7569238
  - 43.0768247
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 79000207 — New Hampshire Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1803 Federal bank, present form two halves: No.22 (left/north) Greek-derived Neoclassic limestone facade, pediment on unfluted engaged Ionic columns in antis, central doorway with console cornice/cartouche, second-story window above, flanking first-story windows (1903); No.26 (right/south) asymmetrical Beaux-Arts Conway granite facade, sheet-metal cornice, entrance right raised six steps with console cornice/cartouche dated 1803/1904, large first-floor window left below paired second-story openings (1904). South brick elevation ~80ft incl. one-story rear ell projecting ~13ft.

## Match decision

Chosen 0e3e5e2e score44.3 dist12.3m area483.2m2 named New Hampshire National Bank; 16.6m Market Sq frontage x ~30m depth incl. rear ell converges. Rejected 4bf912c1 (5.0m, 855.9m2 retail block north-west) and 54d51b31 (1579m2 office block east) as neighbouring Market Square buildings.
Anchor = footprint ring vertex-mean (-70.7570471, 43.0767352), never the NRHP point
(-70.75690039599993, 43.07691472400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at -71°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.
5. Fix round: two-building split restored — No. 22 limestone (trim) with enlarged pediment/Ionic antis and flat roof, No. 26 granite (stone-textured wall) with hip roof and sheet-metal cornice, brick (accent) south/rear elevations and half-width rear ell; total depth set to documented ~80 ft (24.4 m incl. ~13 ft ell) inside the too-deep footprint; south windows few/irregular. Awaiting re-judge; held.

Heights eave 8.5 m / total 10.2 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000207 New Hampshire Bank Building
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Single hip-roofed pale stone block erases the two-building split (No.22 limestone pediment/Ionic antis vs No.26 Conway granite Beaux-Arts, brick south/rear); split materials/roof treatment and shrink full-width rear ell
footprintProblem: too-big
Section 7/photos: No.22 pediment on engaged Ionic columns, central doorway with console cornice/cartouche, flanking first-story windows; No.26 asymmetrical granite facade, sheet-metal cornice, raised entrance right, large first-floor window below paired second-story openings; south brick elevation ~80ft incl. ~13ft rear ell.
Front opening arrangement is substantially correct, including columns, cartouche disc, entrance cornices and six-step entry.
But both halves share one wall colour/texture and one hip roof, the pediment reads small/floating, side windows are invented regular bays, and the rear ell spans the full width.
Named match is confident, yet modelled depth ~30m exceeds the documented ~80ft (24.4m) south elevation, so footprint is too big/deep.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Flat-roof No.22 / hip-roof No.26 junction is awkward and the brick south elevation is near-blank
footprintProblem: too-big
Two-building split restored: No.22 limestone with enlarged pediment/Ionic antis and flat roof, No.26 granite with hip roof/sheet-metal cornice, brick south/rear and half-width rear ell; depth cut to documented ~80 ft (24.4 m) inside the too-deep footprint.
No regression vs stage 3; materials and front detail improve, south windows are few/irregular as documented; 3.20→3.60.
Footprint remains too-big/deep for the modelled depth, hence footprint fit 3.
