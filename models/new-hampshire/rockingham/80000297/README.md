---
nrhp_ref: 80000297
name: Atkinson Academy School
state: new-hampshire
county: rockingham
city: Atkinson
address: Academy Ave.
gers_id: a4162ba7-3b3e-405b-a009-49c09d29bcc1
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-6): point-in-footprint but 4657.3m2
  merged modern school complex, historic 34x60ft academy placement at southern front
  edge unverified (JUDGE, mean 3.60 HELD)'
lon: -71.1464807
lat: 42.8401104
eave_height_m: 7.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000297
sculpt: sculpt.py
anchor:
  lon: -71.1464807
  lat: 42.8401104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000210000004cfbe6fe6ac951c05357e311816b4540ad0cf49a68c951c0aa17320d796b454084f23e8e66c951c0cd2f945d7a6b4540d27b197b65c951c088bd50c0766b4540ec843c2762c951c004ed69e2786b4540567daeb662c951c0bb7cebc37a6b45409ac0632e5fc951c0e4dbbb067d6b45408efe3cb25ec951c085aba8667b6b45402b5c45355bc951c0dd8e15a17d6b4540f4119d0a5dc951c09fbaa8cc836b45401861e52b5cc951c0e0336d5a846b45400607c5a05dc951c06000e143896b454071789cfd5cc951c078cce5ab896b45406bfde3735dc951c0a1455b3a8b6b4540faa35ea65cc951c0530438bd8b6b45406c031ce75bc951c0e987c734896b45403ae05fa953c951c03a2cc36e8e6b4540aaa33e2457c951c0cf08803b9a6b4540900d49d25ac951c0dc323be6976b45408b9b64f558c951c01bd99596916b454030fc3b365dc951c00a325de38e6b4540832b45975cc951c035fff9c78c6b4540b21f73af5dc951c0f45723168c6b454081a66fe360c951c030ef16ed966b4540e7fb4e3860c951c0c438245a976b4540517ef73361c951c0b750e8ab9a6b4540de99643f66c951c0ca6b2574976b45408b70935165c951c0673c5b51946b45407fae6cd564c951c0a2540ca1946b45407cd5ca845fc951c022fb20cb826b454025bcf37a66c951c048b599547e6b4540efe714e467c951c03a99130f836b45404cfbe6fe6ac951c05357e311816b4540
  bbox:
  - -71.1471555
  - 42.8395615
  - -71.1457313
  - 42.8406577
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-6): point-in-footprint but
    4657.3m2 merged modern school complex, historic 34x60ft academy placement at southern
    front edge unverified (JUDGE, mean 3.60 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000297 — Atkinson Academy School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story hip-roofed frame academy 34x60ft, seven bays wide three deep, three-bay central pedimented pavilion projecting slightly, doorway flanked by Tuscan pilasters on pedestals with architrave/frieze/triangular pediment, pavilion corner pilasters, semicircular arched false window in tympanum, eared window casings 6/6 sash, hip-roofed one-story entrance porch each end, four-stage tower from roof center: square clapboard platform with cavetto moulding/balustrade/urn finials, open octagonal belfry on eight posts with semi-elliptical arches, entablature/octagonal balustrade, octagonal lantern with arched false windows, octagonal dome + short spire. Two modern masonry rear additions already in 1980.

## Match decision

Chosen a4162ba7 score90 point-in-footprint but 4657.3m2 merged modern school complex, NOT the 34x60ft academy alone: identity_held. Historic block placed at southern front edge (v=-43.8) centred on NRHP point u=-3.8 at documented 18.3x10.4m; remaining merged footprint extruded low as modern additions. Rejected c4f119ec Atkinson Town Hall (named, 107m). Judge must verify historic-block placement.
Anchor = footprint ring vertex-mean (-71.1464807, 42.8401104), never the NRHP point
(-71.14637366899996, 42.839835434000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 23°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 7.5 m / total 17.0 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Merged modern school complex no longer extruded at all (suppressed); only the documented 34x60ft historic academy is modelled, on a low plinth at the southern front edge of the merged footprint -- placement still unverified, identity held. Belfry and lantern rebuilt as open octagonal post arcades with entablature rings; platform balustrade on all sides with urn finials. Judge 2/4/3/4/2=3.0 HELD, merged footprint.

## Judge reviews

# Judge review — 80000297 Atkinson Academy School
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 2/4/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Entire 4,657m2 merged modern school complex is extruded as a 4.2m prism dwarfing the 34x60ft academy; suppress modern additions and verify historic-block placement at the southern front edge
footprintProblem: merged
Section 7/photo: two-story hip-roofed frame academy 34x60ft, seven bays wide/three deep, three-bay central pedimented pavilion, Tuscan doorway/pavilion pilasters, arched false window in tympanum, eared casings, hip-roofed end porches, four-stage tower with open octagonal belfry, lantern, dome and short spire; two modern masonry rear additions by 1980.
Historic block itself has correct seven-bay front, pavilion, false window, end porches and tower stages, though belfry/lantern are solid cylinders rather than open arcades with balustrades/urns.
In the render the historic academy is a small object at the edge of a vast flat modern-complex slab, so massing/identity do not read as the NRHP building.
Point-in-footprint identity is not sufficient: placement centred on the NRHP point at v=-43.8 is unverified against the merged footprint, hence footprint fit fails.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Historic-block placement at southern front edge of merged complex remains unverified
footprintProblem: merged
Improvement vs prior 3.0: vast modern-complex slab suppressed entirely; only documented 34x60ft academy modelled, so massing/identity now read correctly.
Belfry/lantern rebuilt as open octagonal post arcades with platform balustrade and urn finials; seven-bay front, pavilion, false window and end porches regular, no regression.
Held solely on footprint fit: placement centred on NRHP point is inferred, not proven.
