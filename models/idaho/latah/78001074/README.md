---
nrhp_ref: '78001074'
name: Hotel Moscow
state: idaho
county: latah
city: Moscow
address: 4th and Main Sts.
gers_id: 9fbf3521-f9be-4bb4-bd81-b3facb041653
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00207445000001
lat: 46.7319163
eave_height_m: 11.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001074
sculpt: sculpt.py
anchor:
  lon: -117.00207445000001
  lat: 46.7319163
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001943948a21405dc00712cab1ab5d47400a97fa1e1a405dc0d2b650e8ab5d4740cf08803b1a405dc0b6cc3340b35d47404352b06b20405dc0bca31012b35d47409b94dd2722405dc0046a7b05b35d47407d4d203622405dc0d51929a5b15d4740b575cb692a405dc076e3dd91b15d4740618e79782a405dc0429a0c22ad5d47409b94dd2722405dc0f5fcc45cad5d47409b94dd2722405dc01f5498adab5d47401943948a21405dc00712cab1ab5d4740
  bbox:
  - -117.0025922
  - 46.7318017
  - -117.0015943
  - 46.7320328
publishable: false
footprint_problem: too-big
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
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001074 — Hotel Moscow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1891-92 Victorian Romanesque three-story light red brick, sandstone trim, polychromatic round-arched openings, main facade two broad + two narrow bays, broad arched entry double doors transom stone voussoirs on short piers, pier motif repeated east/south, paired molded belt courses below second casements and at roofline, stone sills at round-arched third windows (two pairs left, two narrow pairs right) archivolt trim, recessed geometric brick panels, small attic sash over entrances, stepped gable cresting, curved SE corner (turret roof removed), brick rear extension. Photo from SW.

## Match decision

Nearest candidate 1489m2 merged downtown L-block; historic hotel modelled dominant at SE/Main-4th corner segment, rear/west fabric demoted. Rejected smaller fragments S/E as neighbouring storefronts. Chosen 9fbf3521-f9be-4bb4-bd81-b3facb041653 v2, score 34.5, dist 5.5 m,
area 1488.8 m2. Anchor = footprint ring vertex-mean (-117.00207445000001, 46.7319163),
never the NRHP point (-117.00178371899995, 46.73175664300004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 11.6 m / total 13.0 m from nomination form, documented
dimensions and photo proportion. Wall [0.62, 0.3, 0.22, 1], roof [0.4, 0.38, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 1489m2 merged downtown L-block with hotel as corner segment plus huge low rear block; curved SE corner squared off, stepped gable cresting tiny
footprintProblem: too-big
