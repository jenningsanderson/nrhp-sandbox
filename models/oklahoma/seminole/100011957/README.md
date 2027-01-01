---
nrhp_ref: '100011957'
name: Van-Sanford Apartments
state: oklahoma
county: seminole
city: Seminole
address: 501 N. Milt Phillips Avenue
gers_id: f09ca443-e15c-4421-b7a4-ddf374b9b85d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.67124423
lat: 35.22822168
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011957
sculpt: sculpt.py
anchor:
  lon: -96.67124423
  lat: 35.22822168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005e0df560f72a58c0322dfbbf349d41407b6bbb64f72a58c0a06527cd309d4140be94cb90f42a58c064a99ac5309d414077b7578bf42a58c0a9e793cb359d414083932353f42a58c0a9e793cb359d414065355d4ff42a58c0a7c17e99399d414000b26bd6f42a58c03c81559a399d4140a19229d5f42a58c0e21bafe53a9d41407621b138f72a58c0f4588eeb3a9d414052befb3ef72a58c09e6d24bf349d41405e0df560f72a58c0322dfbbf349d4140
  bbox:
  - -96.67135
  - 35.228051
  - -96.671161
  - 35.228361
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011957 — Van-Sanford Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1929 Jacobethan/colonial-style apartment house, 17 units, largest in Seminole; NPS PDFs not digitized, Oklahoma Historical Society + local history summaries used; brick, steep roof, regular apartment bays inferred, flagged. Tornado-damaged 2022, restoration from 2023. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f09ca443-e15c-4421-b7a4-ddf374b9b85d` v4, score 90.0, dist 0.0 m,
area 529.0 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge; NPS not digitized, style-level evidence. Anchor = footprint ring vertex-mean (-96.67124423, 35.22822168), never the NRHP point [-96.67128799999995, 35.22816400000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.8×17.8 m block on footprint PCA axes (u at 77.8°,
   bbox scaled to footprint area), hip roof, 2 storey(s).
2. Openings: 7 front bays, 4 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.6 m / total 9.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): entry arch/hood + corner piers made readable; brick darkened. Not-digitized, style-level inference unchanged (no new bays invented). Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 100011957 Van-Sanford Apartments
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/4 = 2.4
Verdict: HELD
Largest discrepancy: NPS not digitized, Jacobethan/colonial form/bays inferred from summaries; steep roof/regular bays unverifiable
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Apartment block point-in footprint score 90, honestly flagged style-level. Cannot pass without nomination evidence.
Regression/detail check: Windows regular inferred, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: NPS not digitized, Jacobethan/colonial form/bays inferred from summaries; steep roof/regular bays unverifiable
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (entry arch/hood + corner piers made readable; brick darkened. Not-digitized, style-level inference unchanged (no new bays invented)). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
