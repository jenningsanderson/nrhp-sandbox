---
nrhp_ref: '99001388'
name: Faling, W.H., House
state: nebraska
county: furnas
city: Cambridge
address: 606 Parker St.
gers_id: c6ebe96b-1265-4664-94a7-317009920887
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; score17/23m merged footprint
lon: -100.16947133
lat: 40.28223
eave_height_m: 7.1
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001388
sculpt: sculpt.py
anchor:
  lon: -100.16947133
  lat: 40.28223
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006dc7d45dd90a59c09770e82d1e24444069723106d60a59c008e412471e2444400a6af816d60a59c00c056c072324444049bda772da0a59c0ca15dee52224444090831266da0a59c032772d211f24444055850662d90a59c002f390291f2444406dc7d45dd90a59c09770e82d1e244440
  bbox:
  - -100.169583
  - 40.282171
  - -100.169313
  - 40.282319
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; score17/23m merged footprint
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: 5c82eef6-3162-4b5c-b3f2-76d2673d9d67
  rejudge_agent: 32811b28-8eb3-417c-b451-d432d8a4008b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001388 — Faling, W.H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence

1909 Neo-Classical/Classical Revival, two stories plus attic, main entrance facing east, full-height entry divided by lower full-width porch, second tier of banded Corinthian columns above lower Ionic porch columns, pedimented porch/dormer, oak door with elliptical arch+sidelights, columns flanking outside second-floor front windows, enclosed south porch with columns and Ionic pilasters, box dentils/running ornament at eaves, brick foundation, tall chimneys, hip roof with dormers. Photos 1 (east) and 2 (SE) viewed. White frame.

## Match decision

identity_held: explicitly reject nearest 173.9 m2 rectangle (score 20.1, dist 19.9 m, north) - smaller than documented basement+porch areas and not on Parker/US-6&34 corner. Chosen southern candidate score 17.0, dist 23.0 m, area 346.6 m2, L-shape with south-porch protrusion on the corner lot; footprint likely merges house, porches and noncontributing rear garage, so west mass modelled lower. Assumptive match flagged.
Chosen GERS `c6ebe96b-1265-4664-94a7-317009920887` v4, score 17.0, dist 23.0 m,
area 346.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-100.16947133, 40.28223000), never the NRHP point
(-100.16909776699998, 40.28244073700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×16.4 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.1 m / total 10.4 m from nomination form, story count and
photo proportion. Wall [0.93, 0.91, 0.86, 1], roof [0.4, 0.38, 0.36, 1], accent [0.32, 0.34, 0.36, 1], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Stage 5 fix

Judge largest discrepancy: 346.6 m2 footprint merges house+porches+noncontributing rear garage, massing overscale/west-weighted, identity assumptive. Fix: west garage mass deleted entirely; main block shrunk 17.0x13.1 m -> 12.5x13.1 m anchored to footprint east porch face (u=13.4) and south edge, excess footprint west of u=-1.7 left unmodelled as merged mass; south enclosed porch shortened to small porch (u 2.0-10.8, no longer projecting east of front). Full-height entry strengthened per Photo 1: paired lower columns, two pairs upper Corinthian columns, larger pediment, columns flanking outside second-floor windows, door+sidelights+elliptical arch distinct. Regression: side dormers and second (paired) chimney removed -- Photo 1 shows one chimney, no side dormers; added columns are documented in photo/text, not invented. Identity_held and footprint too-big remain flagged for re-judge.

## Judge reviews

# Judge — 99001388

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: chosen 346.6 m2 footprint merges house+porches+noncontributing rear garage and identity is assumptive (score 17.0, 23 m, nearest rejected), so massing is overscale/west-weighted versus the documented house
footprintProblem: too-big

Independent judge ne1-0 (did not sculpt). Evidence: Section 7 + Photos 1-2 (east/SE); render-99001388.png. Identity flag: identity_held.
Massing/roof: two-story hip-roof house with south enclosed porch and lower west (garage) mass; full-height east entry reads weakly. Openings: regular front/south-porch glazing, but columns flanking outside second-floor windows and elliptical-arch door/sidelights not distinct. Features: lower Ionic porch columns, only two thin second-tier Corinthian columns, pediment entablature/dormer, dormers and tall paired chimneys present; banded capitals/dentils absent. Materials: white frame palette correct. Footprint: too-big/merged as above; L-shape/south protrusion is suggestive, not proof.
Regression/detail: windows regular; chimneys/dormers correct silhouette; pediment present but under-scaled. Fix: verify identity/footprint split house vs garage before refining columns.

## Re-judge (stage-5 fix, independent, did not sculpt/fix)
Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: identity/footprint remain assumptive and too-big/merged (score 17.0, 23 m, nearest rejected; 346.6 m2 merges house+porches+noncontributing garage), so even the shrunk house-only mass sits in an unverified footprint
footprintProblem: too-big

Evidence: Section 7 + Photo 1 (east facade) in cache-ne1-0, render-99001388-stage5.png (=candidate, hash-verified). Fix verified: west garage mass deleted, main block 12.5x13.1 m anchored east/south, south enclosed porch shortened; full-height entry strengthened with paired lower columns, two pairs upper Corinthian columns, columns flanking outside second-floor windows, oak door+sidelights+elliptical arch. Versus Photo 1 the pediment is still low/shallow with no pediment dormer window/oculus, upper columns read thin, banded capitals/dentil ornament only a plain eave band, porch railings/piers/steps under-modelled. White frame palette correct; hip roof + single chimney now match photo.
Regression/detail: side dormers and second chimney correctly removed (Photo 1 shows one chimney, no side dormers); added columns are documented, windows remain regular/symmetric, no complexity without evidence. Identity_held stands; footprint fit 2 fails pass bar.
