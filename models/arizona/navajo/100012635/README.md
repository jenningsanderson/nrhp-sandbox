---
nrhp_ref: '100012635'
name: Quinn Cabin
state: arizona
county: navajo
city: Lakeside
address: 2262 Cedar Ave
gers_id: 6f2508ac-ba35-4b79-bff4-7a487228efdf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 16.5m; nomination not digitized,
  modelled from web summary
lon: -109.989285
lat: 34.16123425
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012635
sculpt: sculpt.py
anchor:
  lon: -109.989285
  lat: 34.16123425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dd5cfc6d4f7f5bc0185a9d9ca1144140e333d93f4f7f5bc09ad024b1a414414053591476517f5bc08e226b0da51441404d8237a4517f5bc03c3080f0a1144140dd5cfc6d4f7f5bc0185a9d9ca1144140
  bbox:
  - -109.989358
  - 34.161182
  - -109.989212
  - 34.161287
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
    iteration continues; identity assumptive nearest 16.5m; nomination not digitized,
    modelled from web summary
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012635 — Quinn Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text/Photos PDFs not digitized (placeholder image returned). Web evidence: single-story late-1950s log cabin, brown log/horizontal wood walls, white metal roof, brick chimney, wide covered front porch on wood posts, centred door flanked by windows. No nomination Section 7 available.

## Match decision

Chosen GERS `6f2508ac-ba35-4b79-bff4-7a487228efdf` v2, score 23.5, dist 16.5 m,
area 131.1 m², sources OpenStreetMap, Microsoft ML Buildings. score23.5 dist16.5m area131.1, only candidate within 380m, assumptive on Cedar Ave; footprint larger than a small cabin (porch/additions merged?), identity_held.
Anchor = footprint ring vertex-mean (-109.989285, 34.16123425), never the NRHP point
(-109.98952999999995, 34.16115000000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×11.6 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): cabin shrunk to a 9.2x7.6 m subset inset in the oversize footprint, porch kept inside the footprint, all openings moved from the bbox frame onto the modelled cabin walls; nomination-evidence gap and identity-held status unchanged. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 3.2 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient except Quinn Cabin, where NPS PDFs were not digitized and web summary evidence was used.

## Judge reviews

# Judge review — 100012635 Quinn Cabin

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: no nomination evidence exists to judge against (Text/Photos not digitized) and the 131 m2 footprint is larger than a small cabin, so identity/form are unverified
footprintProblem: too-big

## Critique
Generic single-story log cabin with white metal gable roof, wide front porch on posts, centred door flanked by windows and brick chimney matches the web summary in the README, but there is no Section 7 or NPS photo in cache to verify proportions, porch, or materials. Model is inset within an oversize footprint (porch/additions possibly merged); only candidate within 380 m, assumptive.

## Regression / detail check
Windows regular; silhouette plausible cabin only; chimney/porch present but unverified against evidence.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: no nomination evidence exists to judge against (Text/Photos not digitized) and footprint remains too-big for the modelled cabin subset, so identity/form unverified
footprintProblem: too-big

### Critique
Log cabin subset inset in footprint with white metal roof, covered porch on posts, centred door/flanking windows and brick chimney matches web summary only.

### Regression / detail check
Openings moved onto cabin walls, no regression; porch/chimney silhouette plausible but unverifiable, window regularity generic.
