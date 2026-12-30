---
nrhp_ref: '79000753'
name: St. Benedict's Catholic Church
state: hawaii
county: Hawaii
city: Honaunau
address: Off HI 11
gers_id: 2134bde4-d330-4e96-805a-bb796555af5d
status: finished
held_reason: null
lon: -155.88831045
lat: 19.4350741
eave_height_m: 4.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000753
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 613159de-c8d8-49d3-a647-b5175c1407a0
  judge_agent: 57170f3f-0fe0-4548-8720-051e48615e1a
  fix_agent: c44c4698-e285-4427-b3d4-770a11d0c5ca
  rejudge_agent: 82c8fa85-425a-457b-9e25-6f8f95a4f2cf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.88831045
  lat: 19.4350741
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000058a3682f6c7c63c02c6e92d5636f33401521d0f46d7c63c06e354646626f33402439aae46d7c63c02f3ebb325e6f334066bb421f6c7c63c0ed7607c25f6f334058a3682f6c7c63c02c6e92d5636f3340
  bbox:
  - -155.8884224
  - 19.4350311
  - -155.8881985
  - 19.4351171
publishable: true
---

# 79000753 - St. Benedict's Catholic Church

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 + 5 photos viewed: small rectangular wood church, front west, concrete steps to enclosed lattice porch with pointed-arch/tracery woodwork, Gothic steeple at entrance end with dormer-like openings around circular form, lancet side windows, 40-degree corrugated-iron gable, wood post-on-rock foundation, painted interior (not modelled). IDENTITY VERIFIED: candidate 2134bde4 named 'Saint Benedict Roman Catholic Church', 158.7 m2, 22.9x6.9 m, long axis E-W with west short end matching 'front faces west / orientation east-west, entrance at west end'; parish house is separate adjacent structure in photos, not this footprint. NRHP point 195 m NE is offset (parcel/locator), no other candidate is a named church or E-W church-form rectangle.

Identity confidence: high (exact name, E-W orientation, church proportions, Honaunau location) despite 195 m point offset.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented doors/windows/porch/steeple/lanai.
3. Materials/refinement: trim, bands, posts/rails/steps, palette.

## Palette / heights

Eave 4.2 m, total 11.5 m (see sculpt.py comments;
Overture height/floors in queue file where available).

## Gaps

Undocumented elevations use regular fenestration consistent with the
documented elevations; inferred items are labelled in sculpt.py/README.

## Stage-5 fix round (re-judge pending; verdict unchanged)

Judge's largest discrepancy addressed first: the belfry is rebuilt as
photographed — square clapboard tower with two louvered lancets on each
of its four faces, four corner pinnacles at the tower top, then a
four-sided spire carrying small dormer gablets on each face and the
cross finial; the plain cylinder-and-cone with protruding window boxes
is gone. Side lancets increased from four to the photographed five per
side. The pointed-arch lattice panel now sits on the west porch front —
lattice fields flanking the pair of doors plus a pointed-arch lattice
tympanum above them peaking in the porch gable — instead of only side
strips (retained). Roof pitch, white walls, dark roof, west porch
massing, and footprint fit are unchanged. Saved as
rounds/stage-5.gltf; render.png updated; candidate.gltf verified
byte-identical to stage-5 after a clean no-argument rebuild.

## Judge reviews

# Judge review — 79000753 St. Benedict's Catholic Church

Judge: independent judge (did not sculpt). Scored very critically against
nomination Section 7 and VIEW photos in `.cache-nrhp-match/nps-hi/`,
`render.png` plus an opposite-elevation render from `candidate.gltf`,
and `sculpt.py`/`README.md` identity and footprint caveats.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Evidence

Section 7 + 5 photos re-read: small rectangular wood church, front west, concrete steps to enclosed lattice porch with pointed-arch/tracery woodwork, Gothic steeple at entrance end with dormer-like openings around the circular form, lancet side windows, 40-degree corrugated-iron gable, wood post-on-rock foundation; detailed exterior adds pair of wooden doors, double-hung sash with pointed-arch trim. Photos show five lancet windows on the side elevation, a square clapboard belfry with two louvered lancets per face, four corner pinnacles, dormer gablets around the spire, and a cross finial. Painted interior not modelled (correct for exterior). Identity: named E-W church footprint, NRHP point offset noted in README.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean 3.30; pass bar mean >= 3.5, none < 3, footprint >= 3)

## Largest discrepancy

The signature belfry is simplified past recognition of its detail: square belfry, four corner pinnacles, and dormer gablets around the spire are missing/replaced by a plain cylinder-and-cone with protruding window boxes.

## Regression / detail pass

Roof pitch (~40 deg), white walls, dark roof, west porch massing, and cross are right; footprint fit is strong. Regression/detail: side windows are four per side vs five photographed; lattice is only side strips, so the west front lacks the large pointed-arch lattice panel that defines the porch; steeple dormer openings protrude as irregular boxes (over-complication without the documented gablet form). Window shapes themselves are regular in code; bowtie shapes in the flat render are partly painter-sorting artefact.

## Specific fix instructions

1. Rebuild the belfry as photographed: square clapboard tower with two louvered lancets per face, four corner pinnacles, then spire with small dormer gablets and cross.
2. Change side lancets from four to five per side at the photographed spacing.
3. Put the pointed-arch lattice panel on the west porch front (not only side strips) over the pair of doors.

## Re-Judge (stage-5 fix, independent re-judge)

Re-judge: independent judge (did not sculpt or fix these models).
Re-read nomination evidence in `.cache-nrhp-match/nps-hi/` (Section 7 +
photos), viewed `render.png` plus an opposite-elevation render from
`candidate.gltf` (verified byte-identical to `rounds/stage-5.gltf`),
and checked regression against `rounds/stage-3.gltf`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Evidence

Section 7 re-read (small rectangular wood church, front west, concrete steps to enclosed lattice porch with pointed-arch/tracery woodwork, Gothic steeple at entrance end with dormer-like openings around the circular form, lancet side windows, wood post-on-rock foundation) and 5 photos viewed (five side lancets, square clapboard belfry with two louvered lancets per face, four corner pinnacles, dormer gablets around spire, cross finial, belfry detail photo).

### Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.60** |

**Verdict: PASS** (mean 3.60; pass bar mean >= 3.5, none < 3, footprint >= 3)

### Regression / detail pass

Vs stage-3: belfry rebuilt square with two lancets per face, four corner pinnacles, dormer gablets and cross; side lancets four to five per side; pointed-arch lattice panel now on the west porch front over the doors. Added complexity is all documented, no regression; window regularity retained (bowtie shapes in flat render are partly painter-sorting artefact).

### Largest remaining discrepancy

Belfry and porch detail still read coarse at model scale: the square tower is partly buried in the main/porch roofs, dormer gablets are tiny, and the west lattice reads as a dark grille rather than white pointed-arch tracery, with lancets protruding from the side walls. Silhouette, counts, and identity are now right; refinement is proportion and lattice colour/fineness.
