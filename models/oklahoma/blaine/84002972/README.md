---
nrhp_ref: '84002972'
name: Blaine County Courthouse
state: oklahoma
county: blaine
city: Watonga
address: N. Weigle St.
gers_id: 4fd6d245-e886-489d-9a60-d284ac5fd7a2
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 16.6m score 23.4, second candidate 18m;
  size convergence for courthouse; awaiting judge'
lon: -98.41123479
lat: 35.84600339
eave_height_m: 13.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002972.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002972.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002972
sculpt: sculpt.py
anchor:
  lon: -98.41123479
  lat: 35.84600339
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000005f46b1dc529a58c0261532fc4cec41407ce6f6dc539a58c08b506c054dec4140943fceea539a58c087156ef948ec41408219f8f6539a58c0d762015d45ec41408ee156e6529a58c07127c75345ec4140b86004e8529a58c0b35e0ce544ec41408f8b6a11519a58c0126745d444ec4140650cbd0f519a58c0d12f004345ec4140bf12a342509a58c09573733b45ec4140fbb72638509a58c0822a244f48ec414019bac8f34f9a58c02e2cc94b48ec41403c1d7eed4f9a58c093bdef294aec4140244edd4b509a58c0e6bb4a2d4aec4140bf12a342509a58c03e29eed34cec41403ca41820519a58c079e57adb4cec41401e2f490a519a58c00be9955753ec4140d690b8c7529a58c01721866753ec41405f46b1dc529a58c0261532fc4cec4140
  bbox:
  - -98.411375
  - 35.84585
  - -98.411128
  - 35.846295
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 16.6m score 23.4, second candidate
    18m; size convergence for courthouse; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002972 — Blaine County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1906 four-story tan brick courthouse, large central dome with round windows, rusticated water table, light stone pedimental entry, triple-arch arcade on 3rd/4th floors above entry, modillion cornice, two-story south addition (not modelled separately). Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `4fd6d245-e886-489d-9a60-d284ac5fd7a2` v1, score 23.4, dist 16.6 m,
area 752.6 m², sources OpenStreetMap, evidence ['dist 16.6m'].
identity_held: nearest 16.6m score 23.4, second candidate 18m; size convergence for courthouse; awaiting judge. Anchor = footprint ring vertex-mean (-98.41123479, 35.84600339), never the NRHP point [-98.41101358499998, 35.846240899000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.7×18.5 m block on footprint PCA axes (u at -89.4°,
   bbox scaled to footprint area), hip roof, 4 storey(s).
2. Openings: 9 front bays, 5 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 13.0 m / total 19.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): low hip roof lowered from TOTAL (which swallowed the dome) to eave+0.8m; central dome enlarged (drum r5.0, dome to 18.75m, within 19m total) so it no longer reads tiny/sunk; triple-arch arcade, pedimental entry, modillion brackets, rusticated water table strengthened; tan brick deepened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 84002972 Blaine County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: identity_held size convergence (score 23.4, 16.6m, second candidate 18m); large central dome renders tiny sunk in roof, triple-arch arcade/pedimental entry/modillion cornice barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four-story tan brick courthouse window grid present, south addition unmodelled. Dome proportion and identity risk keep held.
Regression/detail check: Windows regular, dome present underscaled not spire, no spurious dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: identity_held size convergence (score 23.4, 16.6m, second candidate 18m); large central dome renders tiny sunk in roof, triple-arch arcade/pedimental entry/modillion cornice barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (low hip roof lowered from TOTAL (which swallowed the dome) to eave+0.8m; central dome enlarged (drum r5.0, dome to 18.75m, within 19m total) so it no longer reads tiny/sunk; triple-arch arcade, pedime…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
