# Sahar prototype — reference snapshot

This directory contains a source-only copy of Sahar's separate `prototypeRiSE` prototype, provided as `prototypeRiSE.zip`. It is reference material for future T03 (diagnostics/logging) and T07 (authentication) work, not integrated application code.

- Source archive SHA-256: `15c2ce54cda4a6cf7149a7d5da3f4385bac7567f64e13501c5c818b782edfefa`.
- Git metadata in the archive identifies branch `master` and commit `2f7e179fbdf79042c4d5a9aaeac145bea3035573`. The copied working-tree files have not been independently compared with that commit's tree.
- All ten included original files, including the original README and `.gitignore`, are preserved byte-for-byte.
- Runtime token data (`backend/data/tokens.json`), request logs (`backend/data/requests.log`), installed dependencies, build output, caches, macOS metadata and embedded `.git` history are excluded. The original archive is retained separately and unchanged. The original `.gitignore` already excludes `backend/data/`.
- The backend retains its original insecure example administrative-key default. Do not run or deploy this reference as part of the main application or use the example key as a real credential. The reference's admin interface is not the approved target design.
- No separate source license was found in the supplied archive. Confirm contributor rights and permission for inclusion, reuse and sharing before committing or pushing; this snapshot does not establish a license or transfer ownership.
- No tests, installs, services or model inference were executed. A limited static check for common credential patterns was performed on the included files, not a comprehensive secret/security audit. Runtime data and Git history were not inspected for secrets.

Do not treat this reference as an implemented capability of the main RISE product. Preserve existing source and use the accepted contracts and applicable card authorization when integrating selected components.
