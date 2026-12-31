---
nrhp_ref: '86001154'
name: Kingman Grammar School
state: arizona
county: mohave
city: Kingman
address: Pine St.
gers_id: 65b8bd2f-c06c-4cc2-b4bb-afdebc003410
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05091552
lat: 35.19300667
eave_height_m: 7.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001154
sculpt: sculpt.py
anchor:
  lon: -114.05091552
  lat: 35.19300667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009aa03ce246835cc0b6566aacb398414041cb040d47835cc017c737cab098414022a644123d835cc0414c1d3faf98414093bd4ae33c835cc0b7b8c667b29841407542435a3e835cc0691b7fa2b29841402832ce3a3e835cc03e4ee2bdb4984140cd25b09440835cc05c1fd61bb5984140096f0f4240835cc0fa1862abba984140f0f55a7542835cc071ed9f02bb984140f06888cf42835cc0743392f3b49841400010c18245835cc0dffdf15eb5984140fa21db9e45835cc0d46f157ab39841409aa03ce246835cc0b6566aacb3984140
  bbox:
  - -114.0512116
  - 35.1928481
  - -114.0505913
  - 35.1932071
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001154 — Kingman Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1928 Kingman Grammar School, Period Revival/Palo Christi, concrete/stucco, dims c.250x60ft, hip roof flush eaves, 6/6 awning steel-frame windows with hoods, flush double-door entry with tablet/scroll over entry, portico with neo-classical columns, column-flanking entry and band course beneath 2nd-story windows, auditorium on east end (inventory pp.1-2, photo NW). Text not digitized.

## Match decision

Chosen GERS `65b8bd2f-c06c-4cc2-b4bb-afdebc003410` v1, score 39.2, dist 0.8 m,
area 1084.7 m², sources ['OpenStreetMap']. score39.2 d0.8m area1084.7; footprint includes auditorium/additions, model main long block within footprint width, identity_held merged.
Anchor = footprint ring vertex-mean (-114.05091552, 35.19300667), never the NRHP point
(-114.05084625999996, 35.19285961300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.7×20.0 m block on footprint axes (u at -5.4°,
   front at +v), hip roof, 2 floor(s), eave 7.2 m / total 10.0 m.
2. Openings/features: front bays [0.08, 0.18, 0.28, 0.38, 0.62, 0.72, 0.82, 0.92], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (portico), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): roof muted/lowered, large hooded 6/6 windows both floors, tall columned portico with pediment and double doors, lower east auditorium volume. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001154 Kingman Grammar School

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001154-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Huge red hip roof and tiny windows vs 2-story stucco school with 6/6 awning steel windows, hoods, portico and auditorium; footprint 1084.7m2 merged with additions
footprintProblem: merged

## Critique
Form: hip roof flush eaves, stucco, portico with classical columns, tablet/scroll over flush double entry, band course. Render massing is a long block under an overscaled red hip, openings far too small/sparse, portico not legible. Red roof colour unsupported.

## Regression / detail check
Bay rhythm regular but scale wrong; silhouette roof-dominated; portico/tablet details missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001154-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2/2/3/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Merged footprint 1084.7m2 with additions; windows still tiny/sparse and columned portico not legible vs 2-story stucco school
footprintProblem: merged

### Critique
Roof muted/lowered from red, hooded windows, portico/pediment/double doors and lower east auditorium volume added, but render remains roof-dominated long block with small openings and portico lost at far side.

### Regression / detail check
Roof colour regression fixed; bay rhythm regular but scale wrong, tablet/scroll and band course not legible.
