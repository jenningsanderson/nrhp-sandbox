---
nrhp_ref: '100008474'
name: U.S. Post Office and Federal Building
state: new-mexico
county: santa_fe
city: Santa Fe
address: 120 South Federal Pl.
gers_id: 8251f5d5-d82e-4e8e-9409-1261a7585073
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93871136363636
lat: 35.6913403
eave_height_m: 8.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008474
sculpt: sculpt.py
anchor:
  lon: -105.93871136363636
  lat: 35.6913403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000ef47403b167c5ac0e4b622d687d841405837de1d197c5ac0c6973f9589d8414086504aad1c7c5ac0e5153e117ad8414088d51f61187c5ac046e22f7777d841408750a5660f7c5ac0e9d7310972d841403a2927350f7c5ac0fbe6feea71d8414034cbaf300e7c5ac01976734c71d841409b711aa20a7c5ac0113a43cc80d841405b1e108d137c5ac03288b43286d841404fb5711f147c5ac02e477eb383d84140779e78ce167c5ac08c77915385d84140ef47403b167c5ac0e4b622d687d84140
  bbox:
  - -105.9392503
  - 35.6909576
  - -105.938149
  - 35.6916987
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008474 — U.S. Post Office and Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Nomination not digitized at NPS. Secondary sources: Joseph M. Montoya Federal Building and U.S. Post Office, 120 South Federal Place, listed 2022, modernist design by Willard C. Kruger, built by 1979/named 1980. Mapillary panorama 1726572837752046 by quickness805 (CC BY-SA 4.0) viewed: tan/yellow stucco, largely blank walls, vertical slit windows, flat roof, sign band, stepped two-to-three-story massing on Federal Oval.

Nomination availability: Text+Photos not digitized at NPS (placeholder PNG). Mapillary used (see evidence, CC BY-SA 4.0, imagery local only).

## Match decision

Chosen GERS `8251f5d5-d82e-4e8e-9409-1261a7585073` v3, score 105.9, dist 0.0 m,
area 4720 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 105.9 point-in-footprint, name-sim 0.64 'Joseph M. Montoya Federal Building', 4720m2. No reassignment.
Anchor = footprint ring vertex-mean (-105.93871136363636, 35.6913403), never the NRHP point
(-105.93867599999999, 35.69134600000007).

## Model / stages / palette / heights

1. Massing: Stepped modernist federal block, flat roofs. Envelope 91.2×81.0 m at -49° in footprint frame, centre offset (1.7,-0.1) from anchor.
2. Openings/features: Slit-window rows, entry bay.
3. Refinement: Sign band, parapet band.

Heights eave 8.3 m / total 8.8 m: Overture height 8.29m used for main mass; stepped lower wings from panorama proportion.
Gaps/inference: Interior courtyard/post-office loading not distinguished; slit-window rhythm approximated regular; sign lettering not modelled.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Side wings demoted/stepped down (4.6 m / 5.9 m vs 8.3 m main) so two-to-three-story stepping reads in merged complex footprint; vertical piers between slit windows, sign band at scale, entry canopy on columns, parapet mass; pale flat roofs.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: deep vertical joints dividing merged slab, stepped roof fields, courtyard void read in roof, deeper piers, demoted-wing parapet steps; 4720 m2 merged footprint unchanged.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 100008474 U.S. Post Office and Federal Building (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100008474-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: 4720 m2 merged complex footprint; stepped modernist massing and sign band barely read
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Named Joseph M. Montoya footprint is point-in but huge (119 m extent) and merges the whole complex; nomination not digitized, facade from Mapillary/secondary. Slit windows register, but tan blank walls, entrance and sign band are token and two-to-three-story stepping is flattened.

## Re-judge (stage 5)
Candidate == stage-5; render only, nomination not digitized (Mapillary/secondary in README). Wings stepped down, piers/sign band/entry canopy added, tan wall explicit. 4720 m2 merged complex still one huge flat slab; stepping only reads at corners.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged 4720 m2 complex footprint flattened into one slab
footprintProblem: merged

## Re-judge (stage 6)
Candidate == stage-6; render only, nomination not digitized (Mapillary/secondary in README). Deep joints, stepped roof fields, courtyard void and deeper piers divide slab somewhat, but 4720 m2 merged complex remains one huge flat mass with tiny windows/floating fins.
Re-judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged 4720 m2 complex footprint flattened into one slab
footprintProblem: merged
