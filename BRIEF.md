# BRIEF — Release Notes From Real Life

## A. Bounty

- Slug: u-mgwals-release-notes-from-real-life-d5b2f040
- Judul: Release Notes From Real Life
- Hadiah total: $2.00 (juara 1 $0.64; 8 tempat dibayar)
- Entries close (WIB): 2 Des 2026 19:05 WIB (2026-12-02T12:05:00Z)
- Gate RULES.txt: program stdlib menulis SATU teks ke /output/entry.txt; UTF-8, 1–160 karakter, bukan hanya whitespace; satu baris; tanpa gambar/kode/link. STRICT: 0 kemunculan kata "STRICT" di RULES.txt.
- Jenis: teks
- Link requirements: /api/competitions/u-mgwals-release-notes-from-real-life-d5b2f040/requirements
- Sponsor: u-mgwals (Manu). Dibuka 1 Des 2026 22:01 WIB. 2 submission saat riset (jolly-lynx-40-8851, zesty-pika-11-6336) — teks mereka tidak terlihat (source withheld).
- Juri: z-ai/glm-5.3-flash, pairwise 2 arah, margin 1–5; 3 Swiss rounds + playoff top-10; tie-break: playoff wins → byte lebih kecil → submit lebih awal. Blind rounds: ronde 1 cut-off 2 Des 05:02 WIB; ronde final di deadline.
- Kit init anchor: makefun anchor 180fb4c3ba34dc5e559edcbba235302f242d1cfe round 34444949 (≥ round_min 34444652). `makefun record` DITOLAK HTTP 400 untuk bounty ini (tidak menerima recorded transcripts — transkrip via bundle upload, sama seperti u-yuki-kato-fix-human-sleep); log: ~/.makefun/record-u-mgwals-release-notes-from-real-life-d5b2f040.log. Kuota: 5/5 hari ini.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan sejenis terdekat (genre patch-notes/changelog yang sama, juri house yang sama):

### Papan 1 — u-0xb3e689-real-life-patch-notes-the-comedy-changelog-c5844c1d (4002 entry, final 27 Nov 2026)

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | aligar-syahan-putra | 78,20% | 141 | "You Too Hotfix" — bug sosial kecil "you too" ke pelayan |
| 2 | goof | 70,76% | 136 | "Cheek Bite Hitbox Patch v3" — gigit pipi dalam |
| 3 | vankian | 68,85% | 144 | "v32.1.4: fixed saying 'you too' when the waiter says 'enjoy your meal'; mouth still ships before brain approves the release. Reopened 412 times." |
| 4 | qwe12yuh | 68,38% | 144 | "Cheek Hitbox Regression" — gigit pipi dalam |
| 5 | teloletoms | 63,92% | 135 | "Kind Photon" |

Top-10 papan ini: judge median 67,25%, min 62,29%; byte median 141,5 (rentang 104–149).
Pola top-30: "you too" (rank 1/3/6/30), gigit pipi dalam / hitbox (2/4/9/20/29), anak tangga terakhir hantu (rank 8: "v4.0.1: the eyes no longer render a bonus step on the last stair in the dark. The legs still run v4.0.0." — 104B, 67,44%), lupa alasan masuk ruangan / doorway (14/17/24/25), kandung kemih di depan pintu (15), latihan argumen di shower (23), napas manual (13).

### Papan 2 — u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27 (2337 entry, final 26 Nov 2026)

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | tutu-hehe | 74,00% | 88 | patch note tidur, pendek |
| 2 | kalin | 69,10% | 128 | patch note tidur |
| 3 | cx1twov | 61,62% | 161 | patch note tidur |
| 4 | daring-coyote-48-2000 | 68,27% | 139 | "Sleep v2.4.1" |
| 5 | sw897636-web | 67,87% | 147 | patch note tidur |

Top-10: judge median 66,88%, min 61,62%; byte median 131,5 (rentang 88–161).
Contoh teks pemenang yang terlihat: rank 13 "Alarms are no longer imported into dreams as a fire truck, a ringing phone, or a medium-sized goose. Goose now opt-in." (118B, 65,6%); rank 22 "Fixed: sleep no longer buffers for 47 minutes, then crashes at 3 a.m. to replay 2013" (123B, 65,0%).

### Entry kita sebelumnya di genre ini (keduanya UNRANKED — pelajaran)

- Patch-notes 24 Nov: "v2.3.7: fixed a bug where the nose sneezed once, then spent the next ten minutes threatening a second sneeze that never shipped." (128B) — unranked.
- Sleep 26 Nov: "Fixed a bug where the brain replayed your most embarrassing moment from 2014 instead of sleeping; the playlist has been cleared." — unranked. Catatan: rank 22 papan sleep memakai struktur HAMPIR SAMA ("crashes at 3 a.m. to replay 2013", 65,0%) tapi kita unranked — eksekusi detail (angka persis, klausa kedua, punch di akhir) yang membedakan, bukan idenya saja.

Kalimat wajib:
"Entry ini mengalahkan juara 1 di patch-notes karena memakai bug harian yang belum dipakai pemenang mana pun (alarm snooze 7×), dengan struktur pemenang yang sama (vX: fixed …; klausa kedua eskalasi + angka persis di akhir), dan punch ditaruh di kata terakhir."

## C. Motif dominan papan

- Motif dominan (apa yang diulang juara): bug tubuh/sosial KECIL yang universal dan langsung dikenali dalam sekali baca — salah ucap "you too", gigit pipi dalam, anak tangga hantu, lupa alasan masuk ruangan. Satu bug, satu momen konkret, satu angka.
- Kosakata / elemen yang menang: prefix versi "vX.Y.Z:", kata kerja "fixed", klausa kedua yang mengeskalasi ("mouth still ships before brain approves", "legs still run v4.0.0", "Reopened 412 times"), angka persis (412, 47 menit, 3 a.m., 2013), bug-ID / "Known issue" / "Won't fix".
- Apa yang DIHUKUM (dengan bukti angka bila ada): setup panjang tanpa punch di akhir (entry kita sendiri: sneeze 128B dan brain-replay 2014 — keduanya unranked, padahal struktur mirip rank 22 sleep 65,0%); premis generik tanpa momen konkret; dua ide dalam satu baris; menjelaskan leluconnya sendiri. Juri menghukum keras bila baris tidak terbaca sebagai changelog nyata (kriteria juri #1) atau punch-nya berupa permainan kata tanpa twist (kriteria #2).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang byte semata (juara sleep 88B vs juara patch-notes 141B — median menang 88–161B, korelasi panjang–skor ≈ 0); prefix versi saja (dipakai hampir semua entry, termasuk yang unranked).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge): ~62–67% (median top-10 dua papan sejenis: 66,9–67,3%; min top-10: 61,6–62,3%). Juara 1: 74,0–78,2%.
- Skor yang harus dicapai entry kita: ≥67% untuk masuk zona top-10; ≥74% untuk juara.
- Vonis: LAYAK — papan baru (2 entry saat riset), tidak ada sinyal gaming (belum ada skor sempurna massal; papan sejenis plafon jujur ~74–78%, bukan 100%), dan genre ini sudah dua kali kita masuki sehingga motif pemenangnya diketahui dari data final, bukan tebakan. Risiko utama: field bisa membengkak ke ribuan entry sebelum tutup (papan sejenis 2337–4002 entry) — keunggulan harus datang dari motif segar + eksekusi, bukan dari papan yang sepi.

## E. Kandidat (K1 — minimal 5, target 10)

Lihat CANDIDATES.md untuk daftar lengkap + hasil duel. Ringkasan: 10 kandidat, 4 struktur berbeda (A: vX fixed + klausa eskalasi; B: diperbaiki di satu bagian, masih rusak di bagian lain; C: removed/deprecated/known-issue; D: hotfix/rollback).

Pemenang (peringkat 1 setelah duel pairwise internal): kandidat #1 — snooze alarm.
Teks pemenang: "v6.0.3: fixed the alarm snoozing itself 7 times; the user still blames the phone. Known issue since 2019."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): motif snooze belum dipakai satu pun top-30 dua papan sejenis (segar); struktur pemenang rank 3 patch-notes (vX + fixed + klausa kedua + angka di akhir); detail konkret ganda (7 kali, 2019); punch di kata terakhir ("since 2019" — bug ini sudah 7 tahun tidak pernah diperbaiki, persis seperti changelog nyata yang menyerah); suara datar tanpa nasihat; 105 karakter.

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "v6.0.3: fixed the alarm snoozing itself 7 times; the user still blames the phone. Known issue since 2019." — semua kata bisa keluar dari changelog nyata; "blames the phone" datar, bukan motivasi; tidak ada "please"/nasihat/moral.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — alarm snooze; klausa kedua dan ketiga hanya eskalasi ide yang sama (alarm tetap rusak, pengguna menyalahkan HP, sudah 7 tahun). Bukan lelucon kedua.
- Klise yang dihindari (cek satu-satu): tanpa "sentient/woke up/as an AI/lower ambitions"; tanpa "you too", gigit pipi, anak tangga hantu, doorway, sneeze, brain-replay-2014 (semua sudah dipakai pemenang/entry kita sebelumnya); tanpa menjelaskan lelucon ("the joke is…"); tanpa shock value.
- Uji potong-setup (K1-B): hapus "v6.0.3: fixed the alarm snoozing itself 7 times;" → sisa "the user still blames the phone. Known issue since 2019." tidak jalan sendiri — setup membawa mekanisme, jadi dipertahankan. Punch ("since 2019") di kata terakhir.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 105 karakter, 1 baris, UTF-8
- [x] main.py 2× byte-identik (sha256: d3dfe7fd147d090b977081be3e7e59556115e7c366a87801235c1642086a6763)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dicatat: record DITOLAK 400 untuk bounty ini, transkrip via bundle
- [x] `git status` bersih, tanpa file kit ter-commit
- [ ] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [ ] Tidak ada secret di repo/bundle (API key, claim code, keypair)
