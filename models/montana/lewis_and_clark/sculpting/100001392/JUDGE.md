# Judge — 100001392 Montana Aeronautics Commission Operations Historic District

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: District of 2 contributing + 1 noncontributing buildings; model is operations building only: 1-story Modernist deep-red brick, flat roof deep eaves, V screen wall, pentagon canopy on 3 posts, bank of 8 windows, hangar wings/doors. Footprint 54.5x19.8 m; candidate 58.7x20.4x7.5 m (canopy/screen west).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001392.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001392.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 3.0 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.5 / 3.0 / 4.0 / 3.0 (mean 3.30)
- Largest discrepancy: Deep-red brick rendered beige (wall material had texture but no baseColorFactor, preview default beige); hangar doors in trim were invisible; screen wall/canopy barely read at west edge.
- Fix applied: Stage 4: wall baseColorFactor (deep red) + light brick pattern; accent hangar-door panels south, accent eave fascia bands, accent V screen-wall panels, trim pentagon canopy rim. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5 and district incomplete: contributing garage (70 ft south) and storage building omitted, operations building only**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 4.0 / 3.0 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Garage now present 70ft south and deep-red flat-roof ops massing reads, but canopy/V-screen/bank-of-8 barely legible, garage alignment inferred, noncontributing storage still omitted — district incomplete.
- Verdict: **HELD**
