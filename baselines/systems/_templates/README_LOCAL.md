# <ID> <System name> — LOCAL REPRODUCTION NOTES

**Status:** TODO | WORKING | PARTIAL | BLOCKED
**Source:** <URL opened>  **Commit/tag:** <hash>  **License:** <>  **Retrieved:** <date>
**Paper:** <bib key>

## Rebuild from scratch
```
bash setup.sh
bash run_smoke_test.sh        # expected: exit 0, prints "SMOKE OK"
```
Env lockfile: `env.lock.txt`. Python: <version>. Hardware used: <from env_report.md>.

## What this system does (3 lines, own words)

## Inputs / outputs (shapes, dtypes, classes)

## Reproduction table
| Metric | Paper | Mine | Gap | Likely reason |
|---|---|---|---|---|

## Cost (laptop, threads stated)
| Params | GFLOPs (tool) | Size MB | p50/p95/p99 ms (1 thread) | p50/p95/p99 ms (4 threads) | Peak RSS MB |
|---|---|---|---|---|---|

## Exports
ONNX opset <>, max abs diff vs PyTorch <>; NCNN/TFLite: <>

## Deviations from the original (be explicit)
-

## Known problems / errors encountered and fixes
-

## Evidence
- Smoke test log: `<path>`
- Metrics: `results/<run_id>/metrics.json`
