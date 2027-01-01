---
nrhp_ref: '79003149'
name: Marion County Courthouse and Sheriff's House
state: west-virginia
county: marion
city: Fairmont
address: Adams and Jefferson Sts.
gers_id: 02c6d325-e3eb-4c83-a14b-a24706260eba
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.143293415
lat: 39.485011535
eave_height_m: 11.0
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003149
anchor:
  lon: -80.143293415
  lat: 39.485011535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000d0d8f2252f0954c0118b187618be4340acba58622f0954c041e1a24918be4340e2d0b6f52e0954c0a75027ea16be4340fab3c46f2f0954c0713d659016be4340f4aed5792f0954c089ad45b016be4340b806b64a300954c0b979991716be4340e71725e82f0954c00dda50d614be434029c297d32f0954c0ef9293e414be434017fb81612f0954c0794ec46c13be4340a051baf42f0954c0a3433b0213be4340249232f32e0954c0f2ecf2ad0fbe43407ddd335c2e0954c08736001b10be434054d44fee2d0954c05eeb9cb00ebe43408fa7e5072e0954c09374289e0ebe43401ed896a62d0954c011548d5e0dbe4340e31ea6d82c0954c08e89def30dbe43409c583be52c0954c00b35f91c0ebe43404f65074b2b0954c004a09b470fbe434097e656082b0954c0db0c816d0ebe43403f79b361280954c04bd6975b10be4340f70e6db6280954c0bc8b417111be4340b0202812270954c0857247a412be434039a80e03270954c0a38bf27112be434010711871260954c0a31529de12be43400ac84dc3260954c05b913de713be4340b7f704e4260954c07fdde9ce13be4340b6af4d74270954c0d736209d15be43409f8724c4260954c01eb5d32016be4340d43b269c270954c09a9c35d318be4340b0a7c244280954c0655b615518be4340fd416ed0280954c0b17ca7131abe43405012b7af280954c08d30fb2b1abe434056a1dc11290954c0289364671bbe43405cff53162a0954c0dbb39da51abe434044a67c082a0954c09fc9fe791abe43406d9857642a0954c0872b0c361abe4340b5ff01d62a0954c09934a1a41bbe4340ee9579ab2e0954c0db5db1d018be434095d74ae82e0954c076f464a318be4340d0d8f2252f0954c0118b187618be4340
  bbox:
  - -80.1435725
  - 39.484783
  - -80.1429713
  - 39.4852186
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003149 — Marion County Courthouse and Sheriff's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: Marion County Courthouse rectangular two-story raised basement, monumental porticoes + dome, hexastyle front Corinthian portico paired outer columns, tetrastyle east/west porticoes, stone; Sheriff's house behind facing Adams square hipped roof, hipped dormers, Palladian front dormer, one-story full-width front porch 3 square stone columns, dentiled cornice, paneled chimneys. Exact-name candidate score107.6, footprint 1559m2 merged courthouse+sheriff - flag merged complex; model courthouse block+dome+porticoes and sheriff house volume.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/79003149-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 107.6, dist 0.0m, area 1559.9m2, name Marion County Courthouse, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.71 'Marion County Courthouse'"]; flag: exact-name; merged courthouse+sheriff footprint.
Anchor = footprint ring vertex-mean (-80.143293415, 39.485011535), never the NRHP point [-80.14329220899998, 39.48507654900004].
Footprint 1559.9 m2, dist 0.0 m, score 107.6, sources ['OpenStreetMap'], name Marion County Courthouse.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (ashlar), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 11.0 m, total 20.0 m. 2 monumental stories raised basement + dome; sheriff 2-story hip.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Broad stepped dome/belvedere with octagonal drum, lantern and crowning figure replaces the cone; flat roof with balustrade and dentiled cornice; paired outer hexastyle columns, tetrastyle east/west porticoes with pediments; Sheriff's House separated behind with full-width porch on three square columns, Palladian + side dormers, dentiled cornice and larger paneled chimneys. Merged courthouse+sheriff footprint remains a partial-trace flag.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Flat courthouse roof made legible: pale long-strip flat cap (segmented diagonal caps removed), raised parapet coping over the existing balustrade, shallower portico pediment; Sheriff's House shifted back to open a courtyard gap from the courthouse rear, with quoins, paneled-chimney caps and side/rear sash so it reads as a separate volume behind. Merged courthouse+sheriff footprint remains a partial-trace flag.

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 79003149 Marion County Courthouse and Sheriff's House

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)

Final scores: massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Hexastyle portico and a central raised feature are present, but the dome reads as a steep cone on a drum rather than the broad domed belvedere with figure in the photos; the dark segmented roof dominates where the nomination/photo show a comparatively flat roof with balustrade. East/west tetrastyle porticoes are not legible, and the Sheriff's House (square hipped roof, Palladian dormer, full-width porch on three square columns, paneled chimneys) is not separately readable within the merged courthouse+sheriff footprint.

**Largest fix:** Separate courthouse and Sheriff's House volumes; replace cone with broad dome/belvedere/statue, flatten roof/add balustrade, add side porticoes and sheriff porch/dormers.

Final scores: 2.5/3.0/2.5/3.0/2.5 = 2.70
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)

Stage-5 dome, paired-column hexastyle portico and side porticoes improve identity, and stone palette/openings are plausible, but the roof form remains the dominant error and the merged courthouse+sheriff footprint (1559.9 m2) is only partially traced. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 2.5/3.0/3.0/3.0/2.5 = 2.80
Verdict: HELD
Largest discrepancy: steep slate hip roof dominates where photos/Section 7 show a comparatively flat roof with balustrade behind the porticoes; broad dome/belvedere and porticoes are present but Sheriff's House is still not separately legible behind the courthouse.
footprintProblem: merged

## Re-judge — stage 6 (independent, did not sculpt/fix)

Flattened roof/balustrade, broad dome with statue, hexastyle front and side porticoes now read against the photos; stone palette and openings are plausible, but the front pediment/entablature is weak (triangular caps over columns) and Sheriff's House behind remains barely separable within the merged courthouse+sheriff footprint (1559.9 m2, partial trace). Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.0/3.0/3.0/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: front pediment/entablature and separately legible Sheriff's House (hipped roof, Palladian dormer, full-width porch) within merged footprint.
footprintProblem: merged
