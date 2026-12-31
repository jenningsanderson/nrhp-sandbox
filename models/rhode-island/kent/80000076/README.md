---
nrhp_ref: '80000076'
name: Isaac Bowen House
state: rhode-island
county: Kent
city: Coventry
address: Maple Valley Rd. at RI 102
gers_id: 4b65a147-13a3-4a39-b252-4d7873ab15cd
overture_version: 2
status: held
lon: -71.698799875
lat: 41.71670655
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000076
sculpt: sculpt.py
anchor:
  lon: -71.698799875
  lat: 41.71670655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef5f0fdcb7ec51c07b19202cbedb4440ad7eb61fbaec51c081d657b2bedb4440a1b9f369baec51c0befa78e8bbdb4440aefab726b8ec51c0b83d4162bbdb4440ef5f0fdcb7ec51c07b19202cbedb4440
  bbox:
  - -71.6988778
  - 41.716656
  - -71.6987219
  - 41.7167571
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; assumptive/reassigned/merged-or-partial-complex identity
    per README match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000076 — Isaac Bowen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-80000076.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1795 main block two-and-one-half-storey gable-roof centre-chimney timber frame, clapboards, five-bay facade facing south on Maple Valley Rd; mid-18th-c. ell at northeast corner (not in chosen footprint, flagged).
- Six-panel entrance, fluted Ionic pilasters, raised pediment with dentils round semicircular fanlight with keystone; splayed lintels except under eaves, second-storey front/rear windows abut eaves cornice mitered round frames; fieldstone foundation.
- Photos viewed: barn/garage from south (ph.1), farmyard/barn (ph.3), interior parlour (ph.5); exterior house form from Section 7.

## Match decision

REASSIGNED/UNMATCHED in candidates file (0 candidates; nearest Overture footprint 273m from NPS centroid of huge circumscribed polygon 490x714m). Chosen from overture-ri-candidates.json: 4b65a147 v2, 11.6x9.5m rectangle h7.72m at (-71.69880,41.71671), inside NPS polygon, at published Isaac Bowen House coords 41.7167,-71.6990 / 1670 Maple Valley Rd (Parker Woodland caretaker house), size/height converging with 2.5-storey five-bay main block; barn cluster footprints immediately north (11bf8c6a, 2e3569d7). NE ell not in footprint. Identity provisional/unverified, held.
Chosen GERS 4b65a147-13a3-4a39-b252-4d7873ab15cd (Overture version 2, area 109.0m2).
Anchor = footprint ring vertex-mean (-71.698799875, 41.71670655), never the NRHP
point (-71.6976139488958, 41.71936653042471). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.2m /
   total 9.0m from documented storeys/form and photos
   (Overture height: 7.719456672668457).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.10; largest discrepancy is the absent NE ell / unverified
identity. The ell was NOT invented outside the chosen footprint: no footprint
or exterior-photo evidence in cache-kent-4 supports its dimensions, so
identity remains held/provisional for re-judge. Fixes made: fluted Ionic
pilasters with capitals, dentil row, flattened raised pediment, fanlight
shrunk/cleared from door and centre upper window (raised to 4.3 m), west-end
fenestration now matches east on both floors, fieldstone-grey foundation.
Regression: bbox unchanged vs stage 3, five-bay rhythm regular.
`rounds/stage-5.gltf` = candidate, verified with `~/.local/bin/uv run python
sculpt.py`; re-rendered `judge-render.png`. Awaiting independent re-judge;
no new score claimed, front matter unchanged.

## Judge reviews

# Judge review — 80000076 Isaac Bowen House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Documented mid-18th-century NE ell is absent (not in chosen footprint), so model is main block only and identity remains unverified
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: 2.5-storey five-bay centre-chimney gable main block (11.6x9.4 m, eave 6.2/ridge 9.0 m) matches Section 7; exterior form is text-only (photos show barn/garage, farmyard, interior - no house exterior), correctly labelled. Deduction: no ell massing at all.
- Openings/bays 3.5/5: South five bays x 2 floors + central door, north 5x2, end walls 3 bays regular; second-storey windows abut eaves. Deductions: west end only upper windows modelled vs east both floors - invented asymmetry; fanlight arch overlaps door head/second-storey centre window zone.
- Features 3/5: Raised pediment (pyramid) + fanlight arch + lintel boxes + steps present. Deductions: fluted Ionic pilasters, dentils, keystone absent; pediment is a pyramid blob, not raised pediment profile.
- Materials/color 3/5: Light clapboard wall texture, dark roof, brick-brown chimney/foundation accent - plausible for text description. Deduction: foundation accent brown vs fieldstone grey; no photo colour evidence (text-only exterior).
- Footprint fit 2.5/5: Main block inset ~0.2-0.4 m inside rectangular footprint (u -6..6, v -4.9..4.9) - plan fit of modelled part good, but footprint itself lacks NE ell, so whole-building fit partial.

## Identity assessment

Reassigned outside candidate list, provisional/unverified: published coords/address + size/height converge and barn cluster sits north as in photos, but no exterior photo confirms this footprint is the house vs another farm building. Keep held identity flag regardless of form score.

## Regression/detail check

No regression; bay rhythm regular. Detail: fanlight/pediment not confused with spire/signage. Added arch overlapping door/window is the one over-complication to fix.

## Concrete fix instructions (fix round)

1. Verify identity (street imagery/site) and rematch/remodel NE ell if footprint can be extended or second footprint added.
2. Add Ionic pilasters/dentils, reshape pediment, clear fanlight overlap.
3. Make west end fenestration match east or document asymmetry; fieldstone-grey foundation.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4 (no house-exterior
photo; text-only exterior), `judge-render.png`; candidate.gltf hash-identical
to rounds/stage-5.gltf. Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Scores are massing/openings/features/materials/footprint. Renderer
ignores baseColorTexture (walls beige); materials scored from sculpt.py.

Re-judge scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Documented mid-18th-century NE ell is absent (not in the
chosen footprint and rightly not invented), so the model is main block only
and identity remains unverified
footprintProblem: partial

- Massing/roof 3.5/5: 2.5-storey five-bay centre-chimney gable main block as
  documented; unchanged from stage-3, so no score regression. Deduction: no
  ell massing at all.
- Openings/bays 4/5: South/north five bays x 2 floors, both end walls now
  3 bays x 2 floors (invented asymmetry removed), second-storey windows abut
  eaves, fanlight clear of door and centre upper window. Rhythm regular.
- Features 3.5/5: Fluted Ionic pilasters with capitals, dentil row, flattened
  raised pediment, fanlight arch, lintel boxes, steps. Keystone still absent.
- Materials/color 3.5/5: Light clapboard, dark roof, brick-brown chimney,
  fieldstone-grey foundation band. No photo colour evidence (text-only).
- Footprint fit 2.5/5: Modelled main block 100% inside its rectangular
  footprint, but the footprint itself lacks the NE ell, so whole-building fit
  is partial and identity provisional. Below the bar regardless of form.
- Regression/detail: Bbox unchanged vs stage-3; five-bay rhythm regular,
  fanlight overlap fixed, no invented silhouette detail. HELD on footprint/
  identity, not on stage-5 workmanship.
