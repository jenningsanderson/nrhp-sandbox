# Batch 2 threshold reduction (2026-12-24)

Jennings directive: reduce footprint match threshold, assume NRHP point belongs to nearest building footprint provided it seems right address (right road), root manual model shape in Overture footprint.

Rule: Jennings 2026-12-24 threshold reduction: Tier A nearest footprint accepted; Tier B accepted only with normalized road-name address match within 25m or point <=5m score>=35; never already-matched GERS; duplicate GERS claims held; complexes accepted flagged, model matched building only
Scoring: point inside 40 / <=5m 35 / <=15m 28 / <=25m 20 / <=50m 10; normalized road-name match +25; address number exact +20, near +8; name similarity +15x; already-matched GERS -100 (held); duplicate claim held; huge footprint/complex penalized+flagged.
Accepted 114 (Tier A 64, Tier B 50), held 130. Coverage matched buildings 650 -> 764/894 (85.5%) once packets land; sculpting Tier A 64 first, Tier B 50 queued in sculpt-progress.json.
Held traps: duplicate GERS claim 91000745 Harrington House (shares nearest GERS with Cochran/Cook houses), already-matched nearest (Tier X etc), Tier C/N/X without road evidence.
