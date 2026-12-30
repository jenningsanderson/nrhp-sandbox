---
nrhp_ref: '100004873'
name: Awong Brothers Store
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3600 Mamane St.
gers_id: 768a5894-65aa-4041-876e-571a419c613b
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized at NPS, no photos; palette/heights
  provisional
lon: -155.4685513
lat: 20.07944865
eave_height_m: 3.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004873
  substitute_nomination: https://historichawaii.org/wp-content/uploads/Hawaii_Awong-Brothers-Store_Honokaa_Nom-Form-Parts-1-and-2.pdf
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized at NPS, no photos; palette/heights
    provisional
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.4685513
  lat: 20.07944865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e717ca2efd6e63c0de6575615a1434403fcd2445ff6e63c0c44549a35d143440fd67cd8fff6e63c05886dd1c53143440a5b27279fd6e63c072a609db4f143440e717ca2efd6e63c0de6575615a143440
  bbox:
  - -155.4686965
  - 20.0793435
  - -155.4684061
  - 20.0795538
publishable: false
---

# 100004873 - Awong Brothers Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NOT DIGITIZED at NPS: Text and Photos PDFs are 1,965-byte placeholder PNGs. Substitute: nomination Section 7 text recovered via Historic Hawaii Foundation PDF (https://historichawaii.org/wp-content/uploads/Hawaii_Awong-Brothers-Store_Honokaa_Nom-Form-Parts-1-and-2.pdf), read in full; photos not viewed, palette assumed cream/grey. Three bays: center false front concealing two-story center with lateral-running totan gable, 6-ft totan pent awning, modillion cornice, U-shaped plan end wings to rear under pent roofs, shiplap walls, inset center double-door entry with canted windows, 4-pane display windows + transoms, smaller Waipio storefront echo, Hilo bay centered door flanked by 9-pane display windows.

## Match decision

Nearest footprint 768a5894 (3.9 m, 496 m2, 27.2 m front x 18.1 m deep) fits 3-bay U-plan description and address order between Yamatsuka (east) and Kotake (west). Identity confidence: medium-high; no point-in-footprint, no photos.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 3.8 m, total 8.2 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

Colors/heights estimated without photos. U-plan rear court modeled as lower recessed storage block inside rectangular footprint.

## Stage 5 (judge fix round, re-judge pending)

Largest discrepancy fixed: the modillion bracket row now crowns the top of
the center false front only (u=-4.8..4.8 at 7.55 m); the facade-wide row
at side-bay eave height (4.35 m) is removed. A store sign field is added
on the previously blank false front, labeled provisional — no documented
upper-center openings are in the recovered Section 7 summary, so none were
invented. U-plan court opened: the stage-3 filler storage block is removed
(court floor slab only, center-section rear wall with door/windows closes
the court), so the end wings read as wings around a rear court under their
pent roofs. Side/rear invented sash reduced (two per side, rear windows
only on wing ends). Awning posts added, provisional. Judge fix 3 (obtain
photographs/state nomination copy to verify palette, heights, awning
supports, storefront detail) not completed this round — NPS PDFs remain
placeholders and no photos were obtained — so colours/heights remain
explicitly provisional in sculpt.py/README and the model stays held.
Quality verdict unchanged (HELD, judge mean 3.10); re-judge pending.

## Judge reviews

# Judge review — 100004873 Awong Brothers Store

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: NOT DIGITIZED at NPS: cached Text and Photos PDFs are both 1,965-byte placeholder PNGs. Section 7 was recovered by the sculptor via a Historic Hawaii Foundation PDF (per README/sculpt.py) and is summarized there; no nomination photos were viewed by sculptor or this judge, and palette/heights are assumed. Judged against that Section 7 summary plus render.png/azimuth re-renders; photographic verification is outstanding.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 2.5 |
| Materials / colour | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: three bays, lateral gable center, pent-roof wings, 6 ft awning — strong from text; court filled. Openings: front documented rhythm reproduced; side/rear invented. Features: cornice brackets misplaced, no sign/upper detail. Materials: shiplap/totan named in text but cream/grey palette assumed, no photos. Footprint: nearest 768a5894 (3.9 m, 27.2x18.1 m) fits 3-bay U-plan/address order; medium-high identity, no point-in-footprint.

## Regression / detail pass

Front storefront rhythm is regular and text-based (center inset entry, canted windows, display windows/transoms, Waipio echo, Hilo centered door) — no irregular-window regression. Silhouette: center two-story false front flanked by single-story bays reads well, but the misplaced bracket row and filled court are detail/silhouette errors; invented side/rear sash is complexity without evidence.

## Largest discrepancy

The modillion bracket row is run across the entire 27.2 m facade at 4.35 m — across both single-story side bays and across the middle of the two-story center false front — instead of crowning the center false front; combined with the U-plan court being filled by a lower storage block, the two most distinctive documented features (center false-front cornice, U-plan) are both misread in the model.

## Specific fix instructions (next round)

1. Move brackets/cornice to the top of the center false front only (verify against Section 7 wording/photos when obtained); remove the facade-wide bracket row at side-bay eave height. Add any documented upper-center openings/signage — the tall false front is currently blank.
2. Open the U-plan court: remove or recess the filler storage block so end wings read as wings around a rear court, with pent roofs sloping as documented; keep side/rear windows only where Section 7 supports them instead of regular invented sash on all elevations.
3. Obtain photographs/state nomination copy to verify palette, heights (center total 8.2 m assumed), awning supports and storefront detail; until then label colours/heights provisional in the README (coordinator/sculptor) and keep held.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / colour | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

NOT DIGITIZED at NPS (Text/Photos placeholders); judged against the Historic Hawaii-recovered Section 7 summary, no photos. Stage-5 fix verified: modillion brackets now crown only the top of the center false front (facade-wide 4.35 m row gone), provisional sign field added with no invented upper openings, U-plan court opened (filler block removed; wings around a court slab clear in opposite elevation), invented side/rear sash reduced, provisional awning posts added. Regression vs stage-3: front storefront rhythm regular/text-based, silhouette improved; remaining side/rear sash and posts are labeled provisional complexity.

Largest remaining discrepancy: Palette, heights (center 8.2 m assumed), awning supports and storefront detail are unverified without photographs/state copy — materials stays 2.5 and holds the model below the bar despite strong text-based massing; center roof also reads hip-like rather than a clear lateral gable in render.
