---
nrhp_ref: 80003907
name: Moab LDS Church
state: utah
county: grand
city: Moab
address: Off U.S. 160
gers_id: 7f1a2acc-6051-481a-9104-820a8760ef14
overture_version: 1
status: held
lon: -109.5456484
lat: 38.5741898
eave_height_m: 4.2
total_height_m: 8.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003907
anchor:
  lon: -109.5456484
  lat: 38.5741898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5f8f884ec625bc0b8acc26680494340a5f8f884ec625bc0e4dbbb067d494340643db5faea625bc0e4dbbb067d494340643db5faea625bc0b8acc26680494340a5f8f884ec625bc0b8acc26680494340
  bbox:
  - -109.545686
  - 38.574128
  - -109.545592
  - 38.574231
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 80003907 — Moab LDS Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Moab LDS Church (1888-89, rear T extension), 45 N 200 East, Moab (DUP building). Section 7 + Photos pp.1-4 viewed. One-story stuccoed adobe, rock foundation, I-plan extended to T, gable end to road (south), boxed cornice returns, belfry on ridge over main entrance with pyramidal cap + bell, slender decorative brick chimneys at extension ends, 3 two-over-two windows each side original, pedimented single door, circular window over door lost. Log cabin at SE corner of lot is separate NRHP Moab Cabin, NOT modelled.

## Match decision

REASSIGNED/identity-held: top 675f5f61 (49m2 9.3x5.3m, 13.2m) rejected as too small for T-plan church (extension/cabin-scale trace); chosen 7f1a2acc 93m2 8.2x11.4m N-S rectangle 28.8m east, orientation/size converge gable-to-road stem; 8bbe0489 96m2 square north may be rear T-extension split trace (not chosen, gap between traces). Anchor unverified.
Anchor = footprint ring vertex-mean (-109.5456484, 38.5741898), never the NRHP
point [-109.54594695799994, 38.57419992600006]. Footprint 93.1 m2, dist 28.8 m,
score 11.2, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.8 m. Eave 4.2/ridge 6.8, belfry cap 7.8m from photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Belfry rebuilt tall on ridge over entrance with open bell stage, visible bell, pyramidal cap; lost circular window deleted; pedimented door, boxed cornice returns, rock foundation under stem/bar only (no slab), slim decorative chimneys. Split-trace match still unverified (rear extension trace north not chosen, see match notes). Regression/detail: 3 windows/side, centred door, T massing retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 80003907 Moab LDS Church (Utah, grand)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint-fit: 2/5

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The belfry — on the ridge over the main entrance with pyramidal cap and bell in the photo — is a low solid box with no bell opening, and a circular window is modelled over the door even though Section 7 says it is lost.
footprintProblem: unsure-match

## Critique

- I-to-T plan massing (gable stem to road + rear bar) is attempted, but it is assembled inside a rectangular slab from a chosen partial trace while a possible split rear-extension trace to the north is ignored; footprint fit is therefore unverified.
- Three 2/2 windows per side and centred pedimented door position are right in count, but pediment, boxed cornice returns and rock foundation are absent/token.
- Stuccoed adobe colour is plausible but featureless; slender decorative brick chimneys at extension ends render as two oversized brick blocks.

## Fix instructions (next round)

- Rebuild belfry tall on the ridge over the entrance with open bell stage, bell and pyramidal cap; delete the lost circular window.
- Resolve the split-trace match (stem + rear extension) with evidence before filling a slab; add pedimented door, cornice returns, rock foundation and slim chimneys.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Split-trace match remains unverified: the T-plan is assembled in a chosen partial trace while the possible rear-extension trace to the north is unchosen, so footprint fit cannot pass.
footprintProblem: unsure-match

- Belfry on the ridge over the entrance now has open bell stage and visible bell, lost circular window deleted, pedimented door, cornice returns, rock-foundation band and slim chimneys present; three windows per side and centred door correct.
- Belfry cap is a shallow pyramid vs the photo's steep pyramidal cap, door renders as double glazing, stucco is featureless pale, and foundation is a uniform dark band rather than rock.

Regression check: Stage-3 to stage-5: improvement (solid belfry box/lost window/slab removed); no regression — T massing, window rhythm and centred entry retained.
