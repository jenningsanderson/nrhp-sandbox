---
nrhp_ref: '75001565'
name: Tishomingo City Hall
state: oklahoma
county: johnston
city: Tishomingo
address: W. Main St.
gers_id: e7b67033-5996-4b55-bebf-58c2bb39fa68
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged footprint (1205.9m2, named Chickasaw
  Nation Information Center) contains bank + complex to south; bank modelled as 25x140ft
  north strip per nomination; awaiting judge'
lon: -96.68171704
lat: 34.23670965
eave_height_m: 8.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001565
sculpt: sculpt.py
anchor:
  lon: -96.68171704
  lat: 34.23670965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000085d448a69e2b58c036882018511e41403809efbc9e2b58c088f0d4c8531e4140fb2f2130a02b58c0ffdeb76b531e41400734c7a8a12b58c036882018511e4140604e1ab4a12b58c08910b287511e414023e87981a32b58c0d14ce60e511e4140d0bb0c5aa32b58c0a80183a44f1e4140177fdb13a42b58c0b4dd4e6c4f1e4140be648808a42b58c0f0cd250b4e1e4140ed6fbf32a52b58c0fca9f1d24d1e414035da05dea42b58c0c2cbc28d4a1e41404d929d6da42b58c021020ea14a1e41400ba30f4ca42b58c0ed985f72481e4140d61c2098a32b58c04ccfaa85481e414035b22b2da32b58c05456d3f5441e4140554a743ba02b58c09b02999d451e4140904b1c79a02b58c0a07719b4461e41405bc52cc59f2b58c02f6013e3461e41404fe960fd9f2b58c0b10ae58e481e414090be49d3a02b58c05e82531f481e414072a59e05a12b58c0f2dfcd64491e41401a6371499f2b58c03f9182024a1e4140c6a9317c9f2b58c0dac5d9194b1e41400fec9d769d2b58c050244edd4b1e41404aed45b49d2b58c00dcd2b8d4e1e414013e8b8bf9f2b58c0f0cd250b4e1e41403ef7d4a09e2b58c089a02067501e41402c2d23f59e2b58c012b23dc4501e414085d448a69e2b58c036882018511e4140
  bbox:
  - -96.6819579
  - 34.2364795
  - -96.6814858
  - 34.2369319
publishable: false
footprint_problem: merged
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
    noted, iteration continues; identity_held: merged footprint (1205.9m2, named Chickasaw
    Nation Information Center) contains bank + complex to south; bank modelled as
    25x140ft north strip per nomination; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001565 — Tishomingo City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: identity_held: merged footprint (1205.9m2, named Chickasaw Nation Information Center) contains bank + complex to south; bank modelled as 25x140ft north strip per nomination; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1902 Bank of the Chickasaw Nation / Tishomingo City Hall: 2-story granite, 25x140ft, unusual corner entrance with ornate belfry tower at NW, arched stair entrance near center, large metal eagle formerly atop corner column (lost). Photo 1 from NW: rusticated granite, tower with arched openings and pyramidal cap, regular tall 2nd-floor windows, arched ground openings, parapet with raised center block, vertical sign at corner.

## Match decision

Chosen GERS `e7b67033-5996-4b55-bebf-58c2bb39fa68` v2, score 26.7, dist 13.3 m,
area 1205.9 m², sources OpenStreetMap, Microsoft ML Buildings. nearest candidate 13.3m score 26.7 named Chickasaw Nation Information Center, area 1205.9m2 vs nomination 325m2 = merged complex; rejected as whole, bank sub-block placed on north (Main St) strip of footprint at nomination dimensions; identity_held.
Anchor = footprint ring vertex-mean (-96.68171704, 34.23670965), never the NRHP point
(-96.68167717699998, 34.237039002000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21,21] v[27.5,35.5] m, u at 0°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): rusticated coursing bands, paired belfry arches, corner-entry steps. Merged complex footprint/anchor unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 8.0 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — johnston/75001565 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: merged 1205.9 m2 complex footprint: bank modelled as 25x140 ft north strip, so anchor/footprint centre sit in the complex south of the bank
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Granite two-story long block, NW belfry tower with pyramidal cap and arched belfry openings, corner entrance/column, central arched stair entrance, regular tall upper windows, raised parapet block and vertical sign match photo/text well. Eagle correctly not modelled (lost). Regression/detail: bay rhythm regular; tower/sign silhouette correct, footprint placement is the defect.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Granite bank/tower strong; merged 1205.9m2 complex footprint/anchor unchanged.
