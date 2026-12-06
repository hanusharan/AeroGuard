# Phase 4 evidence custody status — 2026-12-07

Status: OPEN. This is an inventory, not a permanent archive or a byte-level verification. GitHub API metadata was read on December 7. The connector rejected the smallest download (1,385,721,189 bytes) because its limit is 536,870,912 bytes; both larger artifacts exceed that limit too. No evidence bytes were downloaded, moved or rehashed in this session. The earlier report says persistent upload of local bundles failed. The existing GitHub release v1.1.0 has no assets.

| Artifact ID | Run ID | Bytes | GitHub-reported SHA-256 of outer ZIP | Expiration UTC |
|---|---|---:|---|---|
| 15482647776 | 46605251819 | 4946369425 | a6182204385898ac2e85bbb2a2a36360c61a073a512a00c6967b6881af77a0cd | 2027-03-01 08:15:17 |
| 15475153601 | 46604688383 | 2521324134 | 378ceee89e7d2788a17a9ba43b01c6f4ac65d41995add9f836a29d42e48937d3 | 2027-03-01 08:11:27 |
| 15468631184 | 46607226848 | 1385721189 | f4ce8090e8397149bb66b61634375181e12b7f91e18162a2693fc758c5771b65 | 2027-03-01 08:28:17 |

Downloads: [run 46605251819](https://github.com/hanusharan/AeroGuard/actions/runs/46605251819), [run 46604688383](https://github.com/hanusharan/AeroGuard/actions/runs/46604688383), [run 46607226848](https://github.com/hanusharan/AeroGuard/actions/runs/46607226848). Outer archive digests are API metadata, not newly measured digests. The contents of the two similarly named artifacts have not been enumerated; do not presume they cover all local ZIPs.

## Expected local packages (historical recorded checksums)

```
9b9e5c370a953f0ac2c57ea11fd26792773531604dbc0b8ef74b993903c717d9  AeroGuard-Phase4-D0-01.zip
2d855d71e0b163bda9cc03d73b8b2adb26078ed4c6287cd08bf065a475f46c7f  AeroGuard-Phase4-D0-02.zip
519efeaa802b5203020fb00a14898b91cdd4016e4e496362ed2a38705921327e  AeroGuard-Phase4-D1-01.zip
d39489d9dc5a2ec41478206ed194e132cf860be7ecd22a964251ba051216365d  AeroGuard-Phase4-D1-02.zip
d9215c622ffc566d06896ccd60aa3bb70a2b937602fc9aa0dfb5110a6d5e3823  AeroGuard-Phase4-D2-01.zip
656eef64ff214ed8c7870cbb7cd7754e44e756c128a0975d2b855df3d433688f  AeroGuard-Phase4-D2-02.zip
8f2b6d9806e264597db714176c6d3f40789a511d347e1a9af6b372a601ce58b9  AeroGuard-Phase4-primary-01.zip
d7c4af4b8999533943739bd0ed61f160a36277e800ce72d8a7dd3012b2d13833  AeroGuard-Phase4-primary-02.zip
1dfbca689917ce0b693ec13212a849c2227cbd1f44b68b8577191152e542c626  AeroGuard-Phase4-additional-01.zip
160238df322a8d72f4e300e8dd67dbbfced3c48f85f09aac5ae3fca50bc9bed6  AeroGuard-Phase4-robustness-01.zip
ba4e3fe290afd5f9b081ef4325c865d412a57a10919f0983fe53a1e5f34d1703  AeroGuard-Phase4-robustness-02.zip
a03098d6e8c3c441b7317c3a7fafcb7f4cd1de4b94aff7a982963b196d7ca749  AeroGuard-Phase4-robustness-03.zip
```

The JSBSim outer archive is separately recorded above. Internal manifests: [273 local files](phase4_recovery_20261201/local_files_SHA256SUMS.txt), [JSBSim files](phase4_recovery_20261201/jsbsim_files_SHA256SUMS.txt). Original records and source are pinned at the [measured replay report](PHASE4_MEASURED_REPLAY_20261201.md).

## Closure criteria

- Download the three unexpired artifacts using an authorized environment without the connector size limit; verify each outer SHA-256 against the metadata above.
- Locate all 12 expected local ZIPs in retained local storage or other verified archives; record missing packages explicitly. Do not substitute regenerated evidence without a new provenance record.
- Verify every package and member against its appropriate historical manifest; record differences and archive file coverage.
- Deposit the verified data in durable storage controlled by the author, with access/license review and non-expiring links; verify retrieved bytes and link access. Only then mark archiving complete. Do not claim recovery of the original historical raw data.
