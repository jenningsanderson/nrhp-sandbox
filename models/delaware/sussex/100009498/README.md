---
nrhp_ref: '100009498'
name: Prospect A.M.E. Church
state: delaware
county: sussex
city: Georgetown
address: 220 South Railroad Ave.
gers_id: 960c3cd2-c630-4060-b8b7-b3267112e543
overture_version: 2
status: held
lon: -75.380246
lat: 38.690855825
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009498
anchor:
  lon: -75.380246
  lat: 38.690855825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d96653e56d852c020c319b270584340c2ce030e57d852c0f3f400cc6b5843404ba13da855d852c05e7de13a6b584340e6689fd854d852c0200bd121705843405d96653e56d852c020c319b270584340
  bbox:
  - -75.3803134
  - 38.6907724
  - -75.3801786
  - 38.6909392
publishable: false
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; form unverified: NPS text/photos not digitized, Delaware HCA
  nomination needed'
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; form unverified: NPS text/photos not digitized, Delaware
    HCA nomination needed'
  sculptor_agent: a56a741c-fb98-442c-ab94-13bcb97ae9c9
  judge_agent: 9007a949-e213-4d24-8c75-247268b664b0
  fix_agent: 47835870-f2d7-4c42-b8aa-25bc8aa8bc1c
  rejudge_agent: 7d11c454-e2d1-4c06-97d4-eb1950839a22
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009498 — Prospect A.M.E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1/2/3.gltf` saved; stage-3 = candidate geometry.

## Evidence
NPS Text+Photos PDFs BOTH not-digitized placeholders. Delaware HCA 2023 summary (built 1866, expansions, facade cornerstones) + secondary synthetic-siding note. Mapillary pano search 300m: none. No Mapillary imagery used. Quoted specifics are in the sculpt.py docstring.

## Match decision
Chosen top candidate 960c3cd2 score 113.8, dist 0 (point-in), 130.3m2, name Prospect AME Church. Identity confident, FORM provisional.
Anchor = footprint ring vertex-mean (-75.380246, 38.690855825), never the NRHP point.

## Stages / uncertainties
1 massing: gable-front nave in footprint. 2 openings: PROVISIONAL center double door, 4 tall windows/side, gable arch. 3 materials: pale synthetic siding courses, dark roof, cornerstones. BLOCKER: nomination/photos needed from Delaware HCA to confirm bays/porch/tower/colors; no steeple invented.

Stage 5 fix: evidence add from Delaware HCA listing page (photo: white siding, brick foundation, red door; cornerstones 1866/1907/1956/1973) — brick-red foundation/door accent, four facade cornerstones, invented gable arch removed. Full HCA nomination document was not readable via browser fetch and NPS PDFs remain not-digitized, so bay count/porch/tower/expansions remain PROVISIONAL and unconfirmed; no steeple invented. Render checked; form still provisional.

## Judge reviews

# Judge review — 100009498 Prospect A.M.E. Church (independent judge, did not sculpt)

Final scores: 2.5/2.0/2.0/2.5/3.5 = 2.5
Verdict: HELD
Largest discrepancy: No nomination text or photos exist in the cache (both NPS PDFs are not-digitized placeholders), so every opening/feature is invented — obtain the Delaware HCA nomination/photos before this can pass.
footprintProblem: none

Identity: Right footprint with confidence (point-in, name match "Prospect AME Church", 130.3 m2 rectangle at 220 South Railroad Ave), but the building's actual form is unverified — porch, tower/belfry, bay count, and colours are all unknown. Correctly, no steeple was invented.

- Massing/roof 2.5: A gable-front nave filling the 7.7x17.1 m rectangle is a plausible church-type inference, nothing more; eave 4.2 m/ridge 6.8 m are guessed and Overture's 3.13 m height was (reasonably) rejected, but expansions documented by HCA are not represented.
- Openings/bays 2.0: Centre double door, flanking facade windows, gable arch, and 4 tall windows per side are entirely provisional with no photographic evidence; rhythm is regular but regularity here is fabrication, not fidelity.
- Features 2.0: Facade cornerstones (the one HCA-documented feature) and steps are modelled; everything else that would identify this church is absent because it is unknown.
- Materials/color 2.5: Pale synthetic siding and dark roof follow the secondary summary; trim/cornerstone colours are guessed.
- Footprint fit 3.5: Exact fill of the Overture rectangle and identity is sound; held back only because the rectangle may merge porch/additions the evidence cannot confirm.

## Re-Judge (stage 5, independent re-judge, did not sculpt or fix)
Re-Judge scores: 2.5/2.0/2.5/3.0/3.5 = 2.7
Verdict: HELD
Largest discrepancy: Form and openings remain unverified — no nomination text or photos are in the cache (both NPS PDFs are not-digitized placeholders and the stage-5 HCA listing photo is not cached), so bay count, porch/tower presence and window rhythm are still invented.
footprintProblem: none

Stage-5 fixed the initial largest discrepancy: no — it removed the invented gable arch and added a brick foundation, red accent door and four facade cornerstones (1866/1907/1956/1973 per the sculpt.py docstring's HCA summary), but the underlying evidence gap is unchanged and the claimed HCA photo could not be viewed in the sculptor cache to verify colours/form. Massing/roof 2.5: gable-front nave filling the 7.7x17.1 m rectangle is plausible church-type inference only; eave 4.2 m/ridge 6.8 m guessed, documented expansions not represented, correctly no steeple/belfry invented. Openings/bays 2.0: centre double door, flanking facade windows and 4 tall windows per side are provisional with regular-but-fabricated rhythm. Features 2.5: four cornerstones and steps modelled, placement invented; everything else identifying is absent because unknown. Materials/color 3.0: white/pale siding, dark roof, brick foundation and red door follow the secondary/HCA summary as recorded in sculpt.py, unverified against a cached photo. Footprint fit 3.5: exact fill of the Overture rectangle, identity confident (point-in, name match), rectangle may merge porch/additions the evidence cannot confirm. No regression/complexity without evidence beyond the pre-existing provisional openings; obtain the Delaware HCA nomination/photos before this can pass. Note: no stage-5 note was appended to README (stage-5 changes are documented in sculpt.py comments only).
