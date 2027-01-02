---
nrhp_ref: '70000464'
name: City Hall/Thalian Hall
state: north-carolina
county: new_hanover
city: Wilmington
address: 100 N. 3rd. St.
gers_id: 7fae727d-7fef-4808-beee-1c4a81c5ab42
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: chosen named Thalian Hall over nearer CresCom
  Bank; footprint includes expansions'
lon: -77.94569891875
lat: 34.23716474375
eave_height_m: 12.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000464
  substitute_source: https://sah-archipedia.org/buildings/NC-01-129-0063
sculpt: sculpt.py
anchor:
  lon: -77.94569891875
  lat: 34.23716474375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000083a279008b7c53c048a066ed5b1e4140590927b38b7c53c0ef6e0ad05b1e41405fb2f1608b7c53c092921e86561e4140b9cfe0a58a7c53c0154328a5561e41404240be848a7c53c087d62f7d541e4140ee04a0f6807c53c0c28c8411561e414029c12cfe807c53c07a50508a561e41409b96b3d27f7c53c0c877cebb561e41402f0ed363807c53c0b144b126601e4140c43d3b85817c53c08d9ce0f65f1e41407c77d091817c53c0bd34eac6601e4140b57a3d4e877c53c04cad52d55f1e41406d86c036877c53c0a0b1e54b5e1e41400edaab8f877c53c02939cc3c5e1e414055b71f95877c53c0dcc9969b5e1e41406572c5208b7c53c0cad46e055e1e414083a279008b7c53c048a066ed5b1e4140
  bbox:
  - -77.9460266
  - 34.2369534
  - -77.9453017
  - 34.2373284
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: chosen named Thalian Hall over nearer
    CresCom Bank; footprint includes expansions'
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000464 — City Hall/Thalian Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. SAH Archipedia extract: 1854-58 stuccoed-brick City Hall/Thalian Hall, L-shaped, City Hall west with grand two-story tetrastyle Corinthian portico facing N. Third St, five-bay facade, high basement, modest first story, prominent second story with Doric pilasters and tall paired round-headed windows with arched hoods; Thalian Hall east, Princess St (south) entrance flanked 3 bays left/4 right, one-story Corinthian porch, Palladian window above. Later expansions are inside footprint; historic massing modelled approximately, expansion detail flagged as gap.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Rejected nearest candidate 0 'CresCom Bank' (score 33.2, dist 6.8 m, 961 m2) as wrong building by name. Chosen candidate 1 named 'Thalian Hall': score 18.8, dist 38.9 m, area 2167.9 m2, name-sim 0.71; name+address (102 N. 3rd/310 Chestnut) convergence overrides score/distance.
Anchor = footprint ring vertex-mean (-77.94569891875, 34.23716474375), never the NRHP point
(-77.94637772299996, 34.23738572600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 64.7x36.3 m form on footprint axes
   (u at 5.7 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.

Heights eave 12.0 m / total 14.6 m. Palette wall [0.88, 0.82, 0.68, 1],
roof [0.4, 0.41, 0.43, 1], accent [0.92, 0.9, 0.84, 1], texture stucco.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 70000464 (NC tranche-3, independent judge J5)

Scores: 2.5/3.0/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Model does not follow the L-shaped/expanded footprint and puts the Princess St theatre porch under the west City Hall block instead of the east Thalian Hall front
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Two blocks, west tetrastyle portico/pediment, five-bay west front, arched upper windows and Palladian-type south window gesture at the evidence, in plausible cream stucco. But massing is two flat-roofed rectangles extending beyond the 64.7x36.3 m footprint extent, not the documented L-shape; the entablature/basement bands are full rectangles floating across the notch/recesses; west centre window overlaps the door bay; south/north bay counts are invented regular rhythms; Doric pilasters, Corinthian detail and expansion breaks are absent; and the one-story porch is misplaced west. Name-based match may be right, but the modelled shape does not root convincingly in the chosen footprint.

## Regression / detail check

Windows are regular (over-regular/invented on north and south) with a centre-bay door/window overlap on the west. Silhouette: portico pediment present, no tower/spire issue; floating rectangular bands are a regression-type defect.
