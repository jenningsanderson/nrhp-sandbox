---
nrhp_ref: '100001918'
name: Kotake, Kamekichi and Mika, Store Property
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3620 Mamane St.
gers_id: a0e8d2c8-a2a6-440d-921e-1386ae28a661
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; form inferred from type, unverifiable
lon: -155.469024833
lat: 20.0795374
eave_height_m: 4.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001918
  substitute_summary: https://www.nps.gov/places/kotake-kamekichi-and-mika-store-property.htm
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; form inferred from type, unverifiable
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.469024833
  lat: 20.0795374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003d4bebca026f63c06ac6fda25f143440d86bd509036f63c0cdbe3cae5714344032e884d0016f63c0e64efa8c55143440d05e2283016f63c0edecd0555f143440de5c5727026f63c0c3ddb4746014344052c77432026f63c0a03b1cb85e1434403d4bebca026f63c06ac6fda25f143440
  bbox:
  - -155.4691209
  - 20.0794304
  - -155.4689346
  - 20.0795968
publishable: false
---

# 100001918 - Kotake, Kamekichi and Mika, Store Property

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NOT DIGITIZED at NPS: Text and Photos PDFs are both 1,965-byte placeholder PNGs. Substitute: NPS place-page summary only (streetfront store appears one-story, actually two levels with storage below street level on down-sloping lot; building dates from at least 1914). False-front, pent awning, bracketed cornice, storefront rhythm and palette are INFERRED from Honokaa plantation-store type, labeled inferred in sculpt.py; no photo viewed.

## Match decision

Point-in-footprint a0e8d2c8 (score 90, 249 m2, 16.0 m Mamane front, NW rear notch kept in massing), east of Andrade Building (57fac888, another ref). Identity confidence: high for footprint, low for form detail pending digitized nomination.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 4.2 m, total 5.8 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

All form/opening/color detail inferred; heights estimated. Needs re-sculpt/judge against nomination when digitized or state copy obtained.

## Stage 5 (judge fix round, re-judge pending)

Judge fix 1 (obtain nomination/state copy or dated photographs) could not
be completed this round: NPS Text/Photos remain placeholder PNGs, and a
2026-12-30 check of the Historic Hawaii Foundation property page for the
Kamekichi and Mika Kotake Store Property yielded only a significance
summary — no Section 7 text or usable photo detail — so the model remains
explicitly provisional/held and no form detail is claimed as documented.
Fix 2 applied: the documented two-level section is now expressed —
streetfront flush at Mamane, side/rear walls split at the street-level
floor (1.6 m) with the exposed lower storage level recessed in trim below
the upper retail level, lower-level rear door and small storage windows,
and a rear exterior stair/landing to an upper rear door. Fix 3 applied by
removal: the invented bracketed-cornice row and invented upper side/rear
sash from stage 3 were deleted rather than added to; the minimal
streetfront remains labeled inferred/provisional. Quality verdict
unchanged (HELD, judge mean 2.50); re-judge pending, ideally against a
state nomination copy when obtained.

## Judge reviews

# Judge review — 100001918 Kotake, Kamekichi and Mika, Store Property

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: NOT DIGITIZED at NPS: cached Text and Photos PDFs are both 1,965-byte placeholder PNGs. No Section 7 and no nomination photos were available to this judge; only the README/sculpt.py summary of the NPS place page (streetfront appears one-story, actually two levels with storage below street level on a down-sloping lot, from at least 1914) plus render.png and azimuth re-renders. All form detail is labeled inferred by the sculptor.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 2.0 |
| Features | 2.0 |
| Materials / colour | 2.0 |
| Footprint fit | 4.0 |
| **Mean** | **2.50** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: footprint-shaped block + rear wing/NW notch, but roof/false-front/awning unverified and lower level not expressed. Openings/features/materials: inferred, scored low for lack of evidence rather than proven wrongness. Footprint: point-in-footprint a0e8d2c8, 16 m Mamane front, notch retained — the only well-grounded category.

## Regression / detail pass

Openings are regular but regularity here is invented, not documented — no bay rhythm can be checked. Silhouette (false front, awning, front gable) is a type guess; no sign/ornament can be verified. Over-complication risk is high precisely because the detail looks finished while resting on no evidence.

## Largest discrepancy

Almost everything that would identify this building — false front, pent awning, bracketed cornice, storefront rhythm, side/rear windows, palette, heights — is inferred from Honokaa plantation-store type with no nomination text or photo evidence, so the model cannot be verified as Kotake rather than a generic store; the one documented trait, the lower storage level on the downslope, is barely expressed (a trim box coincident with the rear wing and a ground-level rear door).

## Specific fix instructions (next round)

1. Obtain the nomination/state copy or dated photographs before further detail work; re-sculpt massing/openings/palette from that evidence and remove or confirm every inferred element. Until then keep the model explicitly provisional/held.
2. Express the documented two-level section: street level at Mamane, exposed lower storage level at the rear/slope with its own access, instead of full-height walls to grade around the whole footprint.
3. Do not add further generic storefront detail (brackets, display windows, side sash) without evidence; complexity added without evidence is a defect under the regression pass.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.0 |
| Materials / colour | 2.0 |
| Footprint fit | 4.0 |
| **Mean** | **2.70** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

NOT DIGITIZED at NPS (Text/Photos both 1,965-byte placeholders; no Section 7, no photos — Historic Hawaii check yielded significance summary only). Stage-5 correctly expresses the one documented trait — two levels, streetfront flush at Mamane with exposed lower storage level recessed in trim, lower rear door/storage windows, rear stair/landing — and removes stage-3's invented bracket row and upper side/rear sash. Regression vs stage-3: improvement by subtraction; remaining storefront rhythm is regular but still invented, not documented.

Largest remaining discrepancy: False front, pent awning, storefront rhythm, palette and heights remain inferred from Honokaa plantation-store type with zero nomination/photo evidence; the model cannot be verified as Kotake rather than a generic store until a state nomination copy or dated photographs are obtained.
