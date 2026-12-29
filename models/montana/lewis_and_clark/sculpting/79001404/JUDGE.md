# Judge — 79001404 Hauser Mansion

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2-story red brick, steep gable/hip attic roof, raised dressed-granite basement, square SE turret, entry porch between turret and NE parlor projection, north porch, parlor triple, paired arched second-floor, gable group of four, ornate chimney pots. Footprint 24.9x19.2 m; candidate 27.1x19.7x14.6 m (steps east, chimney pots).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001404.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001404.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 3.5 (mean 2.80)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 4.0 / 3.5 (mean 3.40)
- Largest discrepancy: Red brick/granite rendered beige; square turret read as plain block, entry porch columns and chimney pots weak, roof one large slab.
- Fix applied: Stage 4: wall baseColorFactor (red brick) + light pattern; turret eave frame + SE quoin strip, chimney pots, accent entry-porch columns, accent raised-basement line. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.40 < 3.5; return for turret cap/entry-porch strengthening and roof-plane separation**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.5 / 4.0 / 3.5 (mean 3.50)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Turret cap/finial/quoins, entry-porch entablature, ridge/hip separation and red brick/granite base now read; openings still sparse/triangular in preview.
- Verdict: **PASS**
