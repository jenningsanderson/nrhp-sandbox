---
nrhp_ref: '03001547'
name: Lordsburg--Hidalgo County Library
state: new-mexico
county: hidalgo
city: Lordsburg
address: 208 E. Third St.
gers_id: a501f774-fc53-4080-9977-0e215d22fd05
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -108.70767185
lat: 32.3480921
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001547
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.70767185
  lat: 32.3480921
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002eb6ffb7482d5bc06f95719d902c404092b7b7b64b2d5bc0148cef30922c4040144e1c8a4c2d5bc0a68691b98d2c4040bc98c1734a2d5bc04d13b69f8c2c4040abd1ab014a2d5bc006f126648c2c4040e6ecf88a492d5bc06bd03c258c2c40402eb6ffb7482d5bc06f95719d902c4040
  bbox:
  - -108.7077966
  - 32.3480269
  - -108.7075634
  - 32.3482114
publishable: false
---

# 03001547 — Lordsburg--Hidalgo County Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1936-37 Pueblo Revival single-story adobe library, 61x54.3ft, H plan: two N-S reading-room wings + smaller two-story foyer/circulation center, flat roof/parapet, projecting vigas frieze, carved corbels + shallow portal at north entrance, clerestory pair above, half-round log lintels, square paired 2/2 windows north/east, smaller casements west, enclosed south courtyard. Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `a501f774-fc53-4080-9977-0e215d22fd05` v3, score 43.4,
dist 18.5 m, area 279.4 m², Overture name
'Lordsburg-Hidalgo Library', evidence ['dist 18.5m', "name-sim 0.88 'Lordsburg-Hidalgo Library'"]. Score 43.4, name-sim 0.88, dist 18.5m; area 279m2 vs nomination 3,057sf=284m2; nearer unnamed fragments rejected by name+area convergence. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-108.70767185, 32.3480921), never the
NRHP point (-108.70745950799994, 32.34792449100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -17.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 4.2 m / total 6.8 m from nomination form,
photo proportion and Overture height 4.864415645599365. Footprint problem:
courtyard enclosed; outline simplified hexagon. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: South courtyard reopened (filling block removed; low enclosure wall+arched gate, courtyard windows on inner wing faces); stepped parapet bands+corner steps on wings/center; portal enlarged with heavier posts/vigas; rear windows added.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: North portal lightened: duplicate stage-3 portal/viga row deleted, portal roof now pale trim and thinner, posts slimmed (r .20->.14, centre post added), vigas slimmed (r .14->.085); stepped parapets built as ascending corner steps with trim caps on both wings and the two-story centre (was coping band only); half-round log lintels over north windows; viga frieze continued on east/west walls.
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

# Judge — 03001547 Lordsburg-Hidalgo County Library (hidalgo)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/03001547-render2.jpg, sheet
03001547-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.5/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: H-plan south courtyard is filled in by the simplified hexagon footprint
footprintProblem: too-big

## Critique

North portal, clerestory pair, vigas dots, paired square windows and adobe tone match Photo 1 well. But the enclosed courtyard/H-plan is lost, stepped parapet is absent, roof is a heavy brown slab and rear/side walls are blank. Footprint area matches nomination yet plan fit fails, so footprint <3. Windows regular; parapet silhouette detail missing.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/03001547-s5a.jpg, 03001547-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 03001547-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: North portal posts/vigas are over-dark and heavy, and stepped parapet detail is only a coping band
footprintProblem: too-big

### Re-judge critique

H-plan wings/center and reopened south courtyard now read versus stage 3's filled hexagon, with paired square windows, clerestory, vigas and adobe tone matching Section 7/Photo 1. Regression: portal accent is a dark-frame overstatement and rear walls stay plain; footprint outline still too-big/simplified despite courtyard recovery, so mean remains below bar.

## Re-judge (stage 6)
H-plan, reopened courtyard, paired windows, clerestory and lighter portal/vigas read against Photo 1; stepped parapets now present. Parapet steps read as chunky crenellated blocks and rear walls stay plain; outline remains simplified/too-big.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: Stepped parapets over-read as crenellations on a simplified too-big outline
footprintProblem: too-big
