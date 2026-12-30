---
nrhp_ref: '16000543'
name: Seishiro Hasegawa Ltd. Store Building
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3787 Mamane St.
gers_id: 0390e2ab-bc0d-4221-8e2b-d924a113026a
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; roof/storefront inferred
lon: -155.467958275
lat: 20.078960525
eave_height_m: 6.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000543
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; roof/storefront inferred
  sculptor_agent: 613159de-c8d8-49d3-a647-b5175c1407a0
  judge_agent: 57170f3f-0fe0-4548-8720-051e48615e1a
  fix_agent: c44c4698-e285-4427-b3d4-770a11d0c5ca
  rejudge_agent: 82c8fa85-425a-457b-9e25-6f8f95a4f2cf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.467958275
  lat: 20.078960525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ec681ceaf76e63c0de567a6d361434407ad278d8fa6e63c0b7d8486d3d1434402630421dfb6e63c02503401537143440b416b02ef86e63c076001f1730143440ec681ceaf76e63c0de567a6d36143440
  bbox:
  - -155.4681536
  - 20.0788588
  - -155.467763
  - 20.0790623
publishable: false
---

# 16000543 - Seishiro Hasegawa Ltd. Store Building

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

NPS Text+Photos PDFs are 1,965-byte placeholder PNGs (not digitized). Evidence: Historic Hawaii Foundation summary of nomination (two-story wood plantation commercial, concrete foundation, horizontal bevel siding, single/double double-hung windows upper facade and sides both stories, roof extends as cornice with evenly spaced wooden decorative supports, commercial ground/two apartments above) + point-in-footprint 442.5 m2, 39.3x11.2 m. Roof form/storefront bays inferred and labelled.

Identity confidence: high (point-in-footprint, address point, size fits two-story store).

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented doors/windows/porch/steeple/lanai.
3. Materials/refinement: trim, bands, posts/rails/steps, palette.

## Palette / heights

Eave 6.4 m, total 8.0 m (see sculpt.py comments;
Overture height/floors in queue file where available).

## Gaps

Undocumented elevations use regular fenestration consistent with the
documented elevations; inferred items are labelled in sculpt.py/README.

## Stage-5 fix round (re-judge pending; verdict unchanged)

Addressing the independent judge's largest discrepancy first: the three
front doors no longer overlap/intersect the storefront glazing — glazing
narrowed 3.4 m to 2.6 m and doors narrowed to 1.0 m centred in the piers
between bays, leaving clear wall on both sides of each door. The
undocumented storefront piers (three sat directly in front of the doors)
and the sign/floor band were removed as complexity without evidence;
documented cornice brackets, upper single/double window rhythm, and side
windows both stories are unchanged. The judge's first instruction —
obtain digitized nomination photos / full nomination text to verify roof
form, storefront bays, and colour — cannot be carried out from the
available evidence: both NPS PDFs in cache are 1,965-byte placeholder
PNGs (not digitized), so the low hip roof and 7-bay storefront remain
explicitly **inferred** (labelled in sculpt.py and here) rather than
presented as documented form, and no score change is claimed. Saved as
rounds/stage-5.gltf; render.png updated; candidate.gltf verified
byte-identical to stage-5 after a clean no-argument rebuild.

## Judge reviews

# Judge review — 16000543 Seishiro Hasegawa Ltd. Store Building

Judge: independent judge (did not sculpt). Scored very critically against
nomination Section 7 and VIEW photos in `.cache-nrhp-match/nps-hi/`,
`render.png` plus an opposite-elevation render from `candidate.gltf`,
and `sculpt.py`/`README.md` identity and footprint caveats.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Evidence

NPS Text and Photos PDFs in cache are both 1,965-byte placeholder PNGs — **not digitized / text-only substitute evidence**. Judged against the README's Historic Hawaii Foundation summary (two-story wood plantation commercial, concrete foundation, horizontal bevel siding, single/double double-hung windows on upper facade and sides both stories, roof extending as cornice on evenly spaced wooden decorative supports, commercial ground floor / two apartments above) plus footprint. No nomination photo was available to verify roof form, storefront, or colour.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean 3.30; pass bar mean >= 3.5, none < 3, footprint >= 3)

## Largest discrepancy

Unverified invention presented as form: the low hip roof and 7-bay plate-glass storefront have no nomination evidence behind them (PDFs not digitized), and the three front doors overlap the adjacent 3.4 m storefront windows in plan.

## Regression / detail pass

Window rhythm upstairs (alternating single/double widths) and side windows both stories match the summary; cornice brackets are present and evenly spaced. Regression/detail: door/window overlap on the front is a real geometry defect, not just render triangulation; storefront piers/sign band are added complexity without evidence. Silhouette (hip roof) is a guess — no spire/finial-type detail is documented, and none is invented, which is correct restraint.

## Specific fix instructions

1. Obtain digitized nomination photos or the full Historic Hawaii Foundation nomination text/photos and re-verify roof form (hip vs gable), storefront bay count/width, and siding/roof colour before any pass.
2. Remove front door/storefront-window overlap: narrow storefront glazing or move doors into bay centres so openings do not intersect.
3. Label roof and storefront as inferred in README until photo evidence lands; do not raise scores on summary evidence alone.

## Re-Judge (stage-5 fix, independent re-judge)

Re-judge: independent judge (did not sculpt or fix these models).
Re-read nomination evidence in `.cache-nrhp-match/nps-hi/` (Section 7 +
photos), viewed `render.png` plus an opposite-elevation render from
`candidate.gltf` (verified byte-identical to `rounds/stage-5.gltf`),
and checked regression against `rounds/stage-3.gltf`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Evidence

NPS Text+Photos in cache are still 1,965-byte placeholder PNGs — **not digitized**, re-verified this round. Judged against the Historic Hawaii Foundation summary in README (two-story wood plantation commercial, bevel siding, single/double double-hung upper windows, side windows both stories, bracketed cornice) plus footprint; no nomination photo/text exists in cache to verify roof, storefront, or colour.

### Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.40** |

**Verdict: HELD** (mean 3.40; pass bar mean >= 3.5, none < 3, footprint >= 3)

### Regression / detail pass

Vs stage-3: door/storefront overlap is genuinely fixed (glazing 2.6 m, 1.0 m doors centred in piers, clear wall both sides, verified in sculpt.py and opposite render); undocumented piers/sign band removed, triangle count fell — simplification, no regression. Upper single/double rhythm, side windows, and evenly spaced brackets retained (brackets also on the undocumented rear, a minor invention).

### Largest remaining discrepancy

Unverifiable form remains the ceiling: the low hip roof and 7-bay plate-glass storefront are still inferred with no digitized nomination evidence behind them, so this cannot pass on summary evidence alone however clean the geometry now is. Next step is evidence, not geometry: obtain digitized nomination photos/full text and re-verify roof form, storefront bays, and colour.
