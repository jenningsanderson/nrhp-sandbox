---
nrhp_ref: '100010130'
name: Old South Church
state: vermont
county: Windsor
city: Windsor
address: 146 Main Street
gers_id: f09f0388-f4d1-41fa-8294-ebd1f3b1c485
status: finished
held_reason: null
lon: -72.38769205555555
lat: 43.47793793333333
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010130
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4
footprint_problem: substitute sources only; tower stages simplified, flagged
sculpt: sculpt.py
anchor:
  lon: -72.38769205555555
  lat: 43.47793793333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000f6e91d13ce1852c0a03d4d1c2fbd4540e7fba9f1d21852c07ceb68c130bd4540298c7791d31852c078de7cd92cbd4540f319f5b5d31852c0c0907af42bbd4540848a60d2ce1852c0209feb562abd4540fbbd5eabce1852c0a263624e2bbd4540c6376ff7cd1852c03dcc03fd2abd4540a94f7287cd1852c0b30a9b012ebd45407395383cce1852c083e222522ebd4540f6e91d13ce1852c0a03d4d1c2fbd4540
  bbox:
  - -72.3879218
  - 43.4778546
  - -72.3875445
  - 43.4780504
publishable: true
---

# 100010130 — Old South Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: SAH Archipedia/PTV/UCC profile 2026-12-30.
- 1798 Asher Benjamin Federal meetinghouse, white clapboard, longitudinal body + advancing entrance pavilion, c.50x80ft plus portico, tower rising c.100ft.
- Tower: clapboarded cube to arcaded block to open octagonal columnar belfry to blind lantern + inflected dome; 1922 Ionic portico + corner quoins; tall elongated side windows.

## Match decision

confident (named, point-in-footprint, score 115). Chosen f09f0388-f4d1-41fa-8294-ebd1f3b1c485 score 115.0, dist 0.0m,
area 448.5m2, Overture height 14.0, name 'Old South Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Old South Church'"]. Anchor = footprint ring vertex-mean
(-72.38769205555555, 43.47793793333333), never the NRHP point [-72.38766099999998, 43.47792700000008].
Footprint problem: substitute sources only; tower stages simplified, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 11.0m, tower 28.4m (c.100ft documented incl. dome); Overture height 14.0m under-reads steeple.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5, openings_bays 3, features 2.5, materials_color 3.5, footprint_fit 4).
Largest discrepancy: Substitute-source: longitudinal white meetinghouse, portico and tall side windows read well, but Asher Benjamin tower stages collapse to stacked cubes topped by two black cones instead of arcaded block/open octagonal belfry/blind lantern/inflected dome; portico lacks pediment/entablature and quoins.

Stage-5 changes, addressing that discrepancy first: tower restaged as arcaded block, open octagonal columnar belfry, blind lantern and two-pitch inflected dome with finial; portico entablature, pediment and corner quoins. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
