---
nrhp_ref: '70000369'
name: Neihardt, John G., Study
state: nebraska
county: cuming
city: Bancroft
address: NW corner of Washington and Grove Sts.
gers_id: 86681704-4830-4a64-87d6-a5072e6112f9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; low-margin/reassigned match, see README
lon: -96.5779285
lat: 42.011545
eave_height_m: 2.9
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000369
sculpt: sculpt.py
anchor:
  lon: -96.5779285
  lat: 42.011545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af27ba2efc2458c0f1bdbf417b014540e44ee960fd2458c0f1bdbf417b014540e44ee960fd2458c0bcb0355b79014540af27ba2efc2458c0bcb0355b79014540af27ba2efc2458c0f1bdbf417b014540
  bbox:
  - -96.577965
  - 42.011516
  - -96.577892
  - 42.011574
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; low-margin/reassigned match, see README
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000369 — Neihardt, John G., Study

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 4/3/4/4/2=3.4, largest discrepancy: footprint identity unverified (score 7.1/32.9 m, identity_held stands). Stage-5 geometry fix per judge direction: chimney slimmed (0.62->0.42 m) with small cap, roof pitch lowered (total 4.9->4.55 m). No other complexity added.

## Evidence (Section 7 read; Photos PDF viewed)

Early-1890s one-story one-room frame study, gable roof, veranda extending from east facade, restored 1967, circular prayer garden south. Photo 1 viewed: white clapboard, shingled gable, east veranda on posts, brick chimney at gable end.

## Match decision

Rejected nearest 8264e9ba 338.2m2 30x11.5m north (far too large for one-room study). Chosen 86681704 score7.1 dist32.9m area39.0 6.0x6.4m NW of point, size/form convergence for one room+veranda, identity_held.
Chosen GERS `86681704-4830-4a64-87d6-a5072e6112f9` v4, score 7.1, dist 32.9 m,
area 39.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-96.57792850, 42.01154500), never the NRHP point
(-96.57754210999997, 42.01137543800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.0×6.4 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 2.9 m / total 4.55 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.88, 0.86, 0.8, 1], ROOF [0.38, 0.36, 0.34, 1],
ACCENT [0.3, 0.32, 0.34, 1], texture clapboard, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 70000369 Neihardt, John G., Study (independent judge ne1-1, did not sculpt)

Scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: footprint identity is unverified — the chosen 6.0x6.4 m footprint scored only 7.1 at 32.9 m from the NRHP point, chosen by size convergence after rejecting the oversize nearest building.
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (one-story, one-room frame dwelling, gable roof, veranda extending from the east facade, circular prayer garden south) and Photos PDF Photo 1 (view from the northeast) from cache-ne1-1, against a fresh render of candidate.gltf. Materials scored from palette/texture (white clapboard, dark shingle); render wall tint is a texture-default artifact.

Critique: As a portrait it matches well: small one-room gabled block, east veranda on posts with deck, rail and steps contained within the footprint, brick chimney at the gable end, white clapboard with dark shingled roof. Deductions: the chimney renders oversized, the roof pitch is steep, and the west/north/south window rhythm is inferred (photo shows the veranda side and one clapboard side). The circular prayer garden is correctly not modelled as building. The hold is the match, not the sculpt: a 39 m2 one-room footprint is plausible, but at score 7.1 / 32.9 m with the nearest candidate rejected, identity_held stands.

Regression/detail check: openings regular and sparse as documented; veranda posts/rail are correct silhouette details; no dormers, signage, or invented ornament; chimney size is the one exaggerated detail.
Fix direction: verify identity (imagery/address) first; then slim the chimney.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: footprint identity is still unverified — chosen 6.0x6.4 m footprint scored 7.1 at 32.9 m, chosen by size convergence after rejecting the oversize nearest building.
footprintProblem: unsure-match

Regression/detail check vs stage-3: chimney slimmed and roof pitch lowered with no other complexity added; veranda posts/rail/steps and sparse regular openings match Photo 1, prayer garden correctly not modelled, no dormers/signage invented. Chimney cap still reads large/tall in render (stack coded to 4.9 m vs stated total 4.55 m). Hold is identity.
