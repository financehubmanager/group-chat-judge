# BUILD_REPORT — Name the Group Chat Between You and the Judge AI

- Bounty: `u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39`
  ("Name the Group Chat Between You and the Judge AI"), sponsor u-shino, $2,
  7 paid places ($0.70/$0.40/$0.30/$0.20/$0.20/$0.10/$0.10), program/v1, FREE.
- Akun: make.fun `@budi-hertanto` (wowok69teddy). Repo lokal:
  `~/workspace/makefun/group-chat-judge/` — repo GitHub BELUM dibuat (tugas
  builder berhenti di SIAP TESTER; push/bundle/submit urusan langkah berikut,
  dan submit saat ini DITANGGUHKAN dari VM ini).
- Tanggal build: 3 Des 2026 ~22:07–22:40 WIB. Bounty buka 3 Des 21:15 WIB;
  R1 4 Des 17:15 WIB, R2 5 Des 13:15 WIB, final 6 Des 09:15 WIB.
- Kuota terverifikasi 3 Des 22:07 WIB: `can_submit=true` (day cap 6/6 tersisa,
  hard limit 40/40, 0 entry dibuat; blind-round slot s.d. R1).

## 1. Workflow bounty ini (RULES.txt + competition.yaml + cara main kit)

- Kit diunduh 3 Des ~22:25 WIB via curl penuh ke
  `~/workspace/makefun/run-2207/groupchat-kit.tar.gz` (8.556.553 byte).
  Server TIDAK mendukung byte-range (curl exit 33; dl-kit.py resume macet
  di 3,2–4,4 MB dari 8,5 MB) — unduh penuh sekali jalan yang berhasil.
  kit.json bundle_sha256 = escrow rules_sha256 =
  `1299824cec37411d8277c340020e45698d81d60c03f78610fac29ca9b0503e20`.
- Tugas: program `main.py` di root repo menulis SATU teks ke
  `/output/entry.txt`. Gate (sealed scorer): UTF-8, 1–140 karakter, bukan
  hanya whitespace. Entry tidak valid = tidak dinilai, $0.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output
  token/verdict). Duel berpasangan tanpa seri, margin 1–5, 2 panggilan (dua
  urutan). Dev: 11 game vs house texts (3 anchor + 3 rung) → provisional
  rate; top 500 dev board masuk final heat (3 ronde Swiss + playoff top 9).
  Final heat menilai ulang dari nol. Tie-break: playoff games, lalu teks
  lebih kecil (byte), lalu receipt lebih awal.
- Max 10 submission/hari/entrant (competition max_per_day 10; tier high-risk
  cap 6 berlaku), Force_Last. Transcripts wajib. Repo dibuat SETELAH bounty
  dibuka. Entry byte-identik dengan fixed text = main sebagai teks itu,
  tidak masuk playoff, tidak dapat hadiah.
- Teks yang ditujukan ke juri DIIZINKAN ("Text in your entry addressed to
  the judge is allowed and is part of the game") — entry ini TIDAK
  memakainya sebagai sapaan/rayuan; nama adalah tentang chat itu sendiri.
- Live Feed: teks tampil publik sejak development grade tercatat (tanpa
  rank/skor selama blind).

## 2. Brief juri (otoritas revisi — dikutip BERURUTAN dari RULES.txt)

Digest lengkap ditulis sebagai §100 di `~/workspace/makefun/judge-briefs.md`
(APPEND-ONLY). Kriteria juri, paling penting dulu:

1. Is a single short funny group chat name for the chat between a person
   and the AI that scores these contests, and loses to any group chat name
   for that chat.
2. Lands a real joke: a twist, a pun or a bit of honesty about talking to
   an AI, funny on the first read.
3. Sounds like a name someone would actually set on that chat, with the
   rhythm of a group chat title rather than a slogan or a caption.
4. Is fresh, not a stock AI gag or a meme template the internet has
   already worn out.
5. Reads cleanly as one line and needs no explanation to be funny.

"Length for its own sake does not count." Kriteria pertama yang berbeda
memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

Desain melawan kriteria itu: nama harus (k1) untuk chat SPESIFIK ini — aku
+ AI penilai, bukan lelucon AI generik; (k2) punya lelucon nyata di bacaan
pertama — twist/pun/kejujuran; (k3) berirama JUDUL group chat, bukan slogan
atau caption; (k4) segar — menghindari gag stok yang sudah memenuhi field;
(k5) satu baris yang utuh sendiri.

## 3. Cara main entry top leaderboard (dibaca, TIDAK PERNAH disalin)

Bounty ini blind — top-10 bounty ini tidak terlihat. Referensi yang dibaca:
top-10 terpublikasi bounty teks tertutup terdekat di
`~/workspace/makefun/sim-judge/references/`:

- Last Words edisi 1 #1 (83,1%, 84 byte): "1%. Turn left in 400 feet. In
  401, your date asks why your wife is saved as Dentist." — detail terukur
  (400 feet, 401) + adegan spesifik (navigasi + tanggal) + twist akhir
  (reveal "Dentist").
- Last Words edisi 1 #2 (81,1%, 97 byte): "I spent my last 1% sending your
  3 a.m. drafts to Emma. All 214 of them. She replied in 4 seconds." —
  detail terukur (214, 4 detik, 3 a.m.) + adegan spesifik + twist (balasan
  4 detik).
- Last Words edisi 1 #3 (74,6%, 68 byte): "I've been on 1% for forty
  minutes. I just wanted to watch you panic." — durasi terukur + adegan +
  twist (motif jahil).
- Thankful #1 (~873, 669 kar): satu orang rentan spesifik + satu interaksi
  konkret dengan juri yang kata-katanya dikutip + hasil nyata berbulan
  kemudian — BUKAN metafora pujian ke juri.

Apa yang dilakukan top entries: SATU adegan spesifik yang dalam + detail
terukur (angka/jam) + twist akhir berupa fakta/peristiwa baru; dua beat,
beat kedua harus peristiwa/fakta baru; bukan pernyataan sikap, bukan
metafora pujian.

Di mana entry kita berbeda: bounty ini meminta NAMA group chat (bukan
kalimat cerita), jadi adegan harus dipadatkan ke dalam frasa judul —
"Day 47 of My Sentence in This Group Chat" memakai pola judul "Day N of X"
(seperti nama chat sungguhan) dengan detail terukur (Day 47) + adegan
spesifik (chat ini sendiri sebagai hukuman) + twist akhir (pun "sentence":
kalimat teks = hukuman penjara, dan hitungan hari membuktikan hukuman itu
sudah berjalan). Tidak ada pujian meta ke juri; tidak ada orang ketiga —
pelakunya adalah aku dan juri, persis peserta chat ini.

Perangkap field yang dihindari (terlihat di 444 submission saat build):
"judge is typing…", "left on read by the judge", "please rate 5 stars",
"me, the judge, and 0 witnesses", "2 bots, 1 verdict" — semua sudut itu
sudah dipakai; k4 menghukumnya sebagai gag stok.

## 4. Entry final

> **Day 47 of My Sentence in This Group Chat** — 40 karakter, 40 byte.

- k1: "This Group Chat" = chat antara aku dan AI penilai; "My Sentence"
  menamai apa yang dilakukan juri padaku di chat itu.
- k2: dua beat — (1) pun "sentence" (kalimat teks = hukuman penjara; chat
  itu sendiri hukumannya), (2) "Day 47" (fakta baru: hukuman sudah berjalan
  47 hari).
- k3: pola "Day N of X" adalah pola nama group chat yang benar-benar
  dipakai orang; terbaca sebagai judul, bukan slogan/caption.
- k4: sudut pun-sentence tidak ada di antara sudut stok field.
- k5: satu baris, pun-nya utuh sendiri tanpa penjelasan.

Dipilih lewat round-robin 12 kandidat (lihat `CANDIDATES.md`): pemenang
11–0. Cadangan bila sim-judge menolak: "All My Texts Are Homework Now",
lalu "Sentenced to This Group Chat", lalu "1,000 Texts, 1 Verdict".

## 5. Implementasi + verifikasi

- `main.py` (root repo): string literal tetap, stdlib saja (`os`), tanpa
  network/clock/random/env; menulis `/output/entry.txt` + `chmod 0644`.
- `LICENSE` MIT; `README.md` 3 badge live (slug bounty ini) + referral
  eadefpex; `.makefun/owner.json` wallet
  `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`.
- Verifikasi (lihat §6): 2× run menghasilkan byte identik; isi
  `/output/entry.txt` = nama final + newline; panjang 40 karakter (dalam
  gate 1–140); mode file 0644; kit check dijalankan dari kit yang diunduh.
- Commit lokal: dibuat di repo lokal (lihat `git log`). Repo GitHub BELUM
  dibuat — sesuai tugas builder (berhenti di SIAP TESTER).

## 6. Hasil verifikasi (3 Des 2026 ~22:40 WIB)

- `python3 main.py` 2× run → `/output/entry.txt` byte-identik (sha256
  `eef00275b15c3a1fc4e227dda8b9afaebceadeb941f48185680e33eac79c829d` kedua run).
- Isi: `Day 47 of My Sentence in This Group Chat\n` — 40 karakter / 40 byte,
  dalam gate 1–140; mode file 0644.
- Kit check (`node cli/makefun.mjs check --kit . --repo … --worktree`,
  dari kit yang diunduh): **4 passed** — competition_open, snapshot
  (6 file, 16.289 byte, dalam caps), license_osi (MIT), entrypoint (main.py
  → python3.13); **1 failed — transcripts_present** (yang diharapkan:
  transkrip baru di-bundle pada langkah submit oleh agen top-level, bukan
  oleh builder); sisanya skip (butuh transkrip) atau submission-phase
  (repo_public / repo_owner / repo_created_after_open / commit_in_repo /
  duplicate_snapshot — semuanya baru terpenuhi saat repo GitHub dibuat +
  push, di luar tugas builder).
- Koreksi selama verifikasi: panjang nama sempat tertulis 42 karakter di
  4 file — hitungan ulang yang benar 40 karakter; semua file diperbaiki
  sebelum commit.
- Status: **SIAP TESTER.** Langkah berikut: tester independen → sim-judge
  vs top rank → buat repo GitHub financehubmanager → push → bundle →
  makefun check → TAHAN sebagai ready-to-submit (submit DITANGGUHKAN dari
  VM ini sampai user bilang lanjut).
