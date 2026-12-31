---
nrhp_ref: '83001624'
name: Deming Armory
state: new-mexico
county: luna
city: Deming
address: 301 S. Silver Ave.
gers_id: 5e82a21e-8baf-4fc6-97ba-2b7126e10f3f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -107.75665138571428
lat: 32.26655758571429
eave_height_m: 8.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001624
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.75665138571428
  lat: 32.26655758571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000c91ccbbb6af05ac05e6d20b8252240408412c19371f05ac0eeff2d12242240407362b43371f05ac0fc77d89f1f2240406f9d7fbb6cf05ac043aed4b3202240408710fc146cf05ac0c449f5f8182240406a1492cc6af05ac06aa2cf4719224040d0df3ab569f05ac0ed80eb8a19224040c91ccbbb6af05ac05e6d20b825224040
  bbox:
  - -107.7569322
  - 32.2663871
  - -107.7564519
  - 32.2667761
publishable: false
---

# 83001624 — Deming Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1915-16 Trost & Trost two-story brick armory 132x50ft on poured concrete foundation/full basement, main arched entrance/lobby at head of concrete steps with brick guards, decorative concrete stepped parapet + coats of arms, belt courses/niches, pitched single-ridge asphalt-shingle roof draining inside parapets, two window rows main/balcony levels, west-end doors. Photo 1 viewed (Deming Armory/Luna Mimbres Museum facade).

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `5e82a21e-8baf-4fc6-97ba-2b7126e10f3f` v2, score 50.4,
dist 2.4 m, area 946.5 m², Overture name
'Deming-Luna-Mimbres Museum', evidence ['dist 2.4m', "name-sim 0.51 'Deming-Luna-Mimbres Museum'"]. Score 50.4 dist 2.4m named Deming-Luna-Mimbres Museum (armory reuse); footprint L 39.8x41.5m merges 40x15.2m armory strip north + museum addition southeast; modelled armory strip, addition lower. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-107.75665138571428, 32.26655758571429), never the
NRHP point (-107.75645573099996, 32.26657044700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   8°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 8.8 m / total 11.2 m from nomination form,
photo proportion and Overture height 6.171226501464844. Footprint problem:
merged museum addition southeast. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Projecting lobby bay with 5.4m-wide arched entrance, pilasters, three-step decorative parapet with coat-of-arms discs, wide steps with brick guards; parapet coping hiding pitched roof, belt courses retained; addition fenestrated; dark sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Castellated parapet built at scale: merlons along the lobby-bay top and both long parapets; coats of arms enlarged as dark discs with pale centres on the stepped parapet; arched niches flanking the main arch and a niche row on the long facade; pitched roof lowered and tucked inside the parapets (ridge 11.2->10.5, minimal overhang) so the parapet silhouette dominates the narrow-end facade.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 83001624 Deming Armory (luna)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/83001624-render2.jpg, sheet
83001624-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.5/1.5/3.0/2.5 = 2.4
Verdict: HELD
Largest discrepancy: Main arched entrance shrunk to a token arch at the side junction; stepped parapet/coats of arms absent
footprintProblem: merged

## Critique

Long brick armory strip, pitched roof behind parapet idea, side window rows and brick texture are plausible. Photo 1 main facade—large arch, lobby, steps with brick guards, decorative stepped parapet, belt courses/niches—is not reproduced; museum addition blank. Footprint merges armory + southeast addition.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/83001624-s5a.jpg, 83001624-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 83001624-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Main facade is compressed into the narrow end; castellated parapet/coats of arms are token
footprintProblem: merged

### Re-judge critique

Projecting lobby bay with large arched entrance, pilasters, stepped parapet/discs, wide steps/guards, side window rows, belt courses and brick texture now read versus Photo 1, fixing stage 3's token arch. Regression: addition remains blank-ish and pitched roof/parapet relationship is simplified; footprint merges armory plus southeast addition.

## Re-judge (stage 6)
Projecting lobby bay, large arch, pilasters, discs, steps and side window rows read against Photo 1. Merlon rows along the long parapets overstate the castellated detail, main facade is compressed into the narrow end, and footprint merges the southeast addition.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Facade compressed into narrow end; merged addition footprint
footprintProblem: merged
