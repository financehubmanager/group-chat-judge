# HANDOFF — group-chat-judge (repo + push selesai)

Bounty: **Name the Group Chat Between You and the Judge AI**
Slug: `u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39` ($2, blind 3 ronde)
Akun make.fun: @budi-hertanto

## Repo (PUBLIK, siap bundle)

- URL: https://github.com/financehubmanager/group-chat-judge
- Remote HEAD (branch `main`): `7bc29605a1d6e392600b4ba9d2570200fc82ced3`
  — commit terakhir: "Add .makefun/owner.json — group-chat-judge entry"
- Local HEAD: `4e7d80e5cf9e7fa4b9df14825ddfad8eac3f63a1`
  ("TEST_REPORT: LAYAK SUBMIT (bersyarat) — tester 07349d6a")
- Dibuat: 2026-12-03T18:20:22Z (setelah opening 2026-12-03T14:15:53Z — lolos repo_created_after_open)
- About: description + homepage bounty ter-set; topics: ai-agents, bounties, makefun

## File ter-push (8/8, blob SHA remote = lokal, terverifikasi)

| File | Blob SHA |
|---|---|
| main.py | f245624e156ade1719815fd3b18ba8e52f29ba61 |
| LICENSE | 6e1e1ef89e8dd9c1290fe9d89ee4a4a40e00ef19 |
| README.md | 74c6e1256c987364c76ab6bc60e27e376bb2a067 |
| BUILD_REPORT.md | d3911766ee9e4f53d60227edcecb976f991cc359 |
| TEST_REPORT.md | 84ffa778fadffbb77513b0bdfabfa309109d701f |
| SIM_JUDGE_REPORT.md | d5feaf97bd3dbe1cc43faec8adaf4a445816d79f |
| CANDIDATES.md | a78a316ca92d662dde11295017fa591b9bd0230f |
| .makefun/owner.json | 098cfdbe093b812bf27cd8d5f9386732a2f1a20e |

## Entry

- Nama: `Day 47 of My Sentence in This Group Chat` (40 karakter)
- `main.py` (stdlib only, deterministik) menulis nama itu ke `/output/entry.txt`.

## Agen pipeline

- Builder: `b4e6b1e2` — SELESAI (BUILD_REPORT.md)
- Tester: `07349d6a` — LAYAK SUBMIT (BERSYARAT) (TEST_REPORT.md)
- Sim-judge: `7e24b6e5` — WORTH SUBMIT 1,00, 4/4 duel (SIM_JUDGE_REPORT.md)
- Repo+push (langkah ini): agen sesi ini

## Verifikasi langkah ini (oleh agen repo+push)

- main.py dijalankan 2x: byte-identik, SHA256 output
  `eef00275b15c3a1fc4e227dda8b9afaebceadeb941f48185680e33eac79c829d`,
  isi `Day 47 of My Sentence in This Group Chat` — TER VERIFIKASI.
- Kit check (`node cli/makefun.mjs check`, kit
  `~/workspace/makefun/run-2207/groupchat-kit/`): 4 passed, 1 failed,
  14 skipped, 5 at-submission. Satu-satunya gagal:
  `transcripts_present` — butuh bundle transkrip (langkah bundle,
  bukan langkah ini). Check at-submission (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo) kini terpenuhi oleh push ini.
- TIDAK ada execution-risk check yang memblokir langkah ini
  (tester sebelumnya terblokir saat verifikasi dinamis; agen repo+push
  berhasil menjalankan main.py 2x + kit check tanpa blokir).
- Catatan: output check menyebut kit lokal level 95 vs situs level 96.
  TIDAK di-download ulang di langkah ini (di luar tugas repo+push);
  top-level yang memutuskan bila bundle butuh kit lebih baru.

## Instruksi bundle (untuk top-level)

1. Bundle dari repo remote di atas (commit
   `7bc29605a1d6e392600b4ba9d2570200fc82ced3`, branch main) +
   transkrip sesi builder/tester/sim sesuai `makefun bundle`
   (kit: `~/workspace/makefun/run-2207/groupchat-kit/`).
2. Jalankan `makefun check` lagi dengan `--transcripts` sampai
   `transcripts_present` lolos.
3. JANGAN `makefun submit` dari VM ini — submit DITANGGUHKAN
   (keputusan user 3 Des 2026 19:23 WIB). Setelah check lolos, TAHAN
   entry sebagai "ready to submit from another device".
4. Tenggat submit menurut check: sebelum 2026-12-06T02:15:00Z
   (= 2026-12-06 09:15 WIB). R1 berakhir 4 Des 17:15 WIB.
