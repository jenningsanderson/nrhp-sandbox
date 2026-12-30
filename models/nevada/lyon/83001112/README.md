---
nrhp_ref: 83001112
name: Lyon County Courthouse
state: nevada
county: Lyon
city: Yerington
address: 31 S. Main St.
gers_id: 09eed889-f2b3-4b97-b9d6-78513534ae4d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.16382475555555
lat: 38.9864771
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001112
sculpt: sculpt.py
anchor:
  lon: -119.16382475555555
  lat: 38.9864771
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000064a0a2c80ca5dc0b2c524123b7e43405f4d542580ca5dc020048992357e4340b8a3497375ca5dc0a3b492b1357e434065d3009475ca5dc071169bfb507e4340d4371f8d79ca5dc04e9cdcef507e43403f78488c79ca5dc060f36041507e4340039f7aff7aca5dc078352f3d507e4340862172fa7aca5dc0f14927124c7e43402ced79a37bca5dc0c7ca79104c7e434050502f9d7bca5dc07c597ff0467e434016a98b6f83ca5dc0ca24d9d9467e43408d0a9c6c83ca5dc0cb44b698447e434031be1e027dca5dc095bb2aab447e4340f60192fa7cca5dc03a419b1c3e7e434026ff93bf7bca5dc08d3ff61f3e7e4340975bb5c67bca5dc0d1ed8046447e434020e637f17aca5dc0902c0549447e4340c7cbe4e57aca5dc0293e3e213b7e4340064a0a2c80ca5dc0b2c524123b7e4340
  bbox:
  - -119.1642722
  - 38.9860099
  - -119.1634186
  - 38.9868464
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001112 — Lyon County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1911-12 DeLongchamps Beaux-Arts courthouse, 3-story 90x80 ft (27.4x24.4 m), brick skin to parapet, terra-cotta columns/window-door surrounds, wood entablature, pressed-tin cornice, bilateral symmetry, east front with full-height portico: pediment LYON COUNTY COURT HOUSE, 4 tall columns, raised entry. 1936 west half addition. Photo 1 front facade.

Heights: Eave 11.0/pediment 13.4 m: 3-story Beaux-Arts courthouse, Photo 1 proportions.

## Match decision

cand0 score 90 point-in-footprint but 3707 m2 merged courthouse complex (73.9x92.5 m) incl later annexes; historic block modelled at SE portion of outline (u 4..31, v -52..-32 rel. vertex-mean anchor), front east (+u). Anchor unverified/merged flagged.
Chosen candidate index 0: score 90.0, dist 0.0 m, area 3707.2 m2,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-119.16382475555555, 38.9864771), never the NRHP point [-119.16371862499994, 38.98623359000004].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 2.90, largest: collapsed portico pediment/thin columns in merged complex): portico rebuilt with 4 substantial terra-cotta columns, intact triangular pediment and lettering band (pyramid removed), brick/terra-cotta palette, dark glass. Historic block kept at SE portion of merged 3,707 m2 complex; later annexes not modelled, anchor still flagged. Regression: symmetric bays retained. Awaiting independent re-judge.

## Judge reviews

# Judge — 83001112 Lyon County Courthouse

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3/3.5/2.5/3/2.5
Final scores: 3/3.5/2.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Portico pediment collapsed/mangled over thin columns; historic block placed in merged 3,707 m2 complex footprint
footprintProblem: one-of-several

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Rebuild full-height portico with intact pediment+lettering and substantial terra-cotta columns; brick/terra-cotta palette; verify historic-block placement within merged complex against annex extents.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Historic block in merged 3,707 m2 complex with annexes unmodelled; rear elevation blank, parapet/roof border overscaled, lettering ticks crude
footprintProblem: one-of-several
Regression vs stage-3: portico pediment now intact on 4 substantial columns, dark glazing and brick/terra-cotta palette improved; symmetric side bays retained, rear blankness unchanged.
