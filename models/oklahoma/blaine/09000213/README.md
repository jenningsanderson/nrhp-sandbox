---
nrhp_ref: 09000213
name: United States Post Office Watonga
state: oklahoma
county: blaine
city: Watonga
address: 121 N. Noble Ave.
gers_id: b8e70412-ddba-4574-a72a-7f2254b0c706
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest footprint 10.3m, score<34, assumptive
  match; awaiting judge'
lon: -98.41333586
lat: 35.84561328
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000213
sculpt: sculpt.py
anchor:
  lon: -98.41333586
  lat: 35.84561328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e3738291729a58c0e6cc76853eec414047448c32769a58c0ecff779f3eec414076df313c769a58c0db583fec3bec4140ddcab7e3729a58c0ffa4ebd33bec414001d24895729a58c0d5dd86623cec4140e3738291729a58c0e6cc76853eec4140
  bbox:
  - -98.413466
  - 35.845576
  - -98.413243
  - 35.845661
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest footprint 10.3m, score<34,
    assumptive match; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000213 — United States Post Office Watonga

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1930s Colonial Revival brick post office, asphalt roof; symmetrical east front, keyed round-arch fanlight over double doors with sidelights/transom, steps with lampposts/planters, 6/6 windows, half-story windows; interior mural photo 1, exterior in Photos PDF. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `b8e70412-ddba-4574-a72a-7f2254b0c706` v1, score 29.7, dist 10.3 m,
area 181.1 m², sources OpenStreetMap, evidence ['dist 10.3m'].
identity_held: nearest footprint 10.3m, score<34, assumptive match; awaiting judge. Anchor = footprint ring vertex-mean (-98.41333586, 35.84561328), never the NRHP point [-98.41323392299995, 35.84548542400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.3×9.4 m block on footprint PCA axes (u at -3.2°,
   bbox scaled to footprint area), gable_u roof, 1 storey(s).
2. Openings: 5 front bays, 3 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 4.6 m / total 7.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): keyed round-arch fanlight + sidelights made readable, planters/lampposts strengthened, brick darkened from pale. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 09000213 United States Post Office Watonga
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 29.7, 10.3m); keyed round-arch fanlight entry, sidelights, steps/lampposts/planters on far front not readable, brick pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Colonial Revival post office mass with asphalt roof and 6/6/half-story windows coded; exterior evidence in Photos PDF, mural interior not modelled. Identity risk dominates.
Regression/detail check: Windows regular 6/6, arched entry coded, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 29.7, 10.3m); keyed round-arch fanlight entry, sidelights, steps/lampposts/planters on far front not readable, brick pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (keyed round-arch fanlight + sidelights made readable, planters/lampposts strengthened, brick darkened from pale). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
