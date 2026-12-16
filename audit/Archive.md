# AeroGuard 2.0 evidence inventory · 16 December 2026

The private D0 checkpoint corresponds to [source and analysis at 97b307f](https://github.com/hanusharan/AeroGuard/tree/97b307f2a3986896e53d6ffd184236bf26b6400b/audit). The AI-assisted packaging process checked each ZIP member, downloaded the saved copies and verified all three SHA-256 hashes again. The fitted model hash matched execution.txt. This evidence consists of regenerated simulations. No public data release, permanent repository deposit or independent replication is claimed.

File name, byte count and SHA-256

```
AeroGuard-D0-TrainingConfigs.zip 288674719 755488ef52ab0140df45a59f03503e99a984171ed906b3596791ef6e606919d3
AeroGuard-D0-TestConfigs.zip 286255211 cd0d72e615d825fcc205c632e53d31f8ac9f22c8fb0df2ea3533a1b1ea72b937
AeroGuard-D0-Model.zip 8894650 696e0b141f3ad021a3b9ca1134987cdbf29b33921f12c76bf94d24ed9151a44a
```

TrainingConfigs contains all splits for T01–T12. TestConfigs includes C00, H01–H04 and O01–O06. Together they contain 23 feature panels, 23 forest prediction arrays and 23 physics score files. Model includes fitted weights and run logs. Configuration-specific scores for T01–T12 omit training rows. Check the hashes before extraction and verify the enclosed manifests. Only deserialize trusted files. Place the extracted cache directory at the project root. Follow [the reproduction notes](Reproduce.md) for the Python environment and rebuild the shared object before using the compiled scoring path. The bundles exclude full raw trajectories, compiled executables, D1, D2 and the legacy simulator archives.

## Remaining preservation work

On December 16 GitHub still listed all three [older artifacts](../reports/PHASE4_ARCHIVE_STATUS_20261207.md) with March 1, 2027 expiry dates. The smallest download failed through the connector. Treat them as unverified until downloaded and rehashed. The previous 12 local ZIPs remain unaccounted for here. Preserve their original manifests and label any regenerated replacements separately.

Before a public deposit, confirm authorship, redistribution rights, data coverage and version metadata. Keep the previous publication intact, identify the exact source commit, separate measured and simulated evidence, and verify retrieval after deposit. A persistent identifier alone cannot establish peer review or scientific accuracy.
