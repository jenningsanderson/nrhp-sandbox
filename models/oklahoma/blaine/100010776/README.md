---
nrhp_ref: '100010776'
name: Okeene Service Station (Additional Documentation)
state: oklahoma
county: blaine
city: Okeene
address: 101 N Main Street
gers_id: b567e09f-620c-48c1-986c-37232aea1a64
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.31672833
lat: 36.11623452
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010776
sculpt: sculpt.py
anchor:
  lon: -98.31672833
  lat: 36.11623452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d7db662a449458c04044b467e00e4240c59e8724449458c06d40df71e50e42405e51a5c1489458c0ba394b7fe50e424022ac21cc489458c05479967bdc0e424061dcb2e8429458c01ec2f869dc0e4240aebe15e4429458c0ec455964e00e4240d7db662a449458c04044b467e00e4240
  bbox:
  - -98.316943
  - 36.116101
  - -98.316583
  - 36.116379
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010776 — Okeene Service Station (Additional Documentation)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1928 Mission/Spanish Colonial Revival service station (Okeene Oil Co./Dusbabek), NPS PDFs not digitized; Oklahoma Historical Society summary used. Stucco, tile hip roof, arched openings and service bays inferred from style, flagged. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `b567e09f-620c-48c1-986c-37232aea1a64` v4, score 90.0, dist 0.0 m,
area 864.0 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge; NPS not digitized, style-level evidence; footprint 864m2 likely includes canopy/site, merged/oversize. Anchor = footprint ring vertex-mean (-98.31672833, 36.11623452), never the NRHP point [-98.31680699999998, 36.11613900000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.9×28.0 m block on footprint PCA axes (u at -25.9°,
   bbox scaled to footprint area), hip roof, 1 storey(s).
2. Openings: 4 front bays, 4 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 4.2 m / total 5.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): arched service bays + canopy edge/columns strengthened, stucco/tile deepened. Not-digitized + merged/oversize footprint unchanged; no new inferred detail claimed. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 100010776 Okeene Service Station (Additional Documentation)
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: NPS not digitized, style-level inferred stucco/tile hip/arched bays; footprint 864m2 likely includes canopy/site merged/oversize, roof dominates
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Mission/Spanish Colonial service station form inferred from Historical Society summary, honestly flagged. Cannot pass on style inference plus oversize footprint.
Regression/detail check: Arched openings regular sparse, no spurious dormers/chimney; signage absent.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: NPS not digitized, style-level inferred stucco/tile hip/arched bays; footprint 864m2 likely includes canopy/site merged/oversize, roof dominates
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (arched service bays + canopy edge/columns strengthened, stucco/tile deepened. Not-digitized + merged/oversize footprint unchanged; no new inferred detail claimed). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
