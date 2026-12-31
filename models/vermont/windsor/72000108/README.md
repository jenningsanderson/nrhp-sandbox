---
nrhp_ref: '72000108'
name: Black River Academy
state: vermont
county: Windsor
city: Ludlow
address: High St.
gers_id: 4907730a-903f-43cc-a699-0ccbfc94abae
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
  tower raised to a tall four-story stage with arched windows and crown band, recessed round-arch entrance
  on stone columns, corbeled cornice, enlarged dormers. Still held: combination roof is an oversized hip
  mass, tower cap generic, reassigned identity with inferred tower position.'
lon: -72.69781665000001
lat: 43.39701311
eave_height_m: 10.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000108
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
    tower raised to a tall four-story stage with arched windows and crown band, recessed round-arch entrance
    on stone columns, corbeled cornice, enlarged dormers. Still held: combination roof is an oversized
    hip mass, tower cap generic, reassigned identity with inferred tower position.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: assumptive-flagged reassignment, name+height converge; tower position inferred, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69781665000001
  lat: 43.39701311
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bb1e9617aa2c52c0cae2fe23d3b24540141f44d7aa2c52c0a0bf756ad3b2454007fbc09fab2c52c00d4059e7ceb245400f9656e8a82c52c04fbf55e8cdb24540aa4313cda82c52c09c700a86ceb2454015e69887a72c52c00e2cec0eceb24540282614c7a62c52c0a682e563d2b24540450b75fda72c52c0238a24d5d2b24540e6bd20d8a72c52c0f91ee4abd3b24540c7fa61dfa92c52c05e407969d4b24540bb1e9617aa2c52c0cae2fe23d3b24540
  bbox:
  - -72.6979751
  - 43.3969088
  - -72.6976793
  - 43.3971073
publishable: false
---

# 72000108 — Black River Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Black River Academy: three stories + basement + four-story tower, load-bearing brick masonry, combination gable-hip slate roof (Section 7).
- Corbeled brick cornice bracketed motif, gabled dormer each wing third story, recessed entrance framed by brick round arch on massive carved stone columns.
- Small rectangular wooden addition south wing. Photos viewed.

## Match decision

reassigned by name/height: 4907730a 'Black River Academy Museum' h17.5 tower footprint; top candidate 128m2 is neighbour, NRHP point c.197m off / points swapped with Graded School lot. Chosen 4907730a-903f-43cc-a699-0ccbfc94abae score 21.1, dist 197.0m,
area 362.3m2, Overture height 17.5, name 'Black River Academy Museum',
evidence ["name-sim 0.84 'Black River Academy Museum'"]. Anchor = footprint ring vertex-mean
(-72.69781665000001, 43.39701311), never the NRHP point [-72.69537718999999, 43.39645414800003].
Footprint problem: assumptive-flagged reassignment, name+height converge; tower position inferred, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.8m/hip 14.2m, tower 19.6m; Overture height 17.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5, openings_bays 2.5, features 2, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Four-story tower is a squat solid block with pyramid cap vs tall tower in photo; recessed round-arch entrance on stone columns becomes an applied gabled wing with arched door, gabled dormers miniature, corbeled cornice absent; reassigned identity.

Stage-5 changes, addressing that discrepancy first: tower raised to a tall four-story stage with arched windows each floor and crown band; recessed round-arch entrance on massive stone columns; corbeled cornice dentils; dormers enlarged. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
