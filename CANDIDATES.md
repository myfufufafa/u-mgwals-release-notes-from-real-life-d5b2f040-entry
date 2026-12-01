# CANDIDATES — Release Notes From Real Life (K1 audit)

Papan: u-mgwals-release-notes-from-real-life-d5b2f040. Benchmark: dua papan patch-notes
final (0xb3e689, 4002 entry, juara 78,20% / 141B; yuki-kato sleep, 2337 entry, juara
74,00% / 88B). Motif pemenang: bug tubuh/sosial kecil universal + "vX: fixed …" +
klausa kedua eskalasi + angka persis di akhir. Motif yang SUDAH jenuh di top-30
(dilarang pakai): "you too" ke pelayan, gigit pipi dalam, anak tangga terakhir hantu,
lupa alasan masuk ruangan/doorway, kandung kemih di pintu, sneeze + brain-replay-2014
(entry kita sendiri yang unranked).

Struktur (K1-G, 4 struktur berbeda dipakai):
- A: vX + "fixed [bug]" + klausa kedua eskalasi + angka di akhir (struktur juara rank 3 patch-notes)
- B: diperbaiki di satu bagian, masih rusak di bagian lain (struktur rank 8 patch-notes)
- C: removed / deprecated / known-issue + "Won't fix" / "Fix scheduled for never"
- D: hotfix / rollback + personifikasi ringan
- E: autocorrect + bug-ID

## Daftar kandidat (12)

| # | Kandidat | Panjang | Struktur | Premis | Detail konkret | Status |
|---|---|---|---|---|---|---|
| A1 | v6.0.3: fixed the alarm snoozing itself 7 times; the user still blames the phone. Known issue since 2019. | 105 | A | alarm snooze | 7 kali, 2019 | **PEMENANG #1** |
| A2 | v1.4.2: fixed opening the fridge and forgetting why; the door now closes on the reason. Reopened 214 times. | 107 | A | lupa alasan buka kulkas | 214 kali | ELIMINASI — motif jenuh (doorway-forgetting sudah rank 14/17/24/25) |
| A3 | v3.1.0: fixed waving back at strangers; the arm now waits for confirmation. Shipped to the wrong person 9 times. | 112 | A | melambai ke orang asing | 9 kali | ELIMINASI — klausa akhir membingungkan ("shipped" apa?), twist tidak mendarat |
| B1 | v5.2.0: the eyes now find the phone before leaving. The hands still put it in the fridge. | 89 | B | HP masuk kulkas | kulkas (objek) | Finalis #3 |
| B2 | v1.9.4: fixed the charger reaching the bed. The battery still dies at 1% during the good part. | 94 | B | baterai mati 1% | 1% | ELIMINASI — "the good part" kabur (bagian bagus dari apa?), detail tidak konkret |
| B3 | v2.7.1: fixed the brain remembering every password except the one needed now. That one expired in 2019. | 103 | B | lupa password yang dibutuhkan | 2019 | ELIMINASI (babak 2) — punch bagus tapi gagasan password sudah umum; kalah detail vs A1 (A1 punya 2 angka, B3 cuma 1) |
| C1 | v9.9.9: removed the 'one more episode' button; users now watch four. Won't fix. | 79 | C | nonton "satu episode lagi" | empat episode | Finalis #2 |
| C2 | v4.4.4: known issue — the laundry eats one sock per cycle. Fix scheduled for never. | 83 | C | kaus kaki hilang di laundry | satu per siklus | ELIMINASI — klise generik AI (kaus kaki hilang = lelucon paling basi laundry); juri menghukum klise |
| C3 | v0.0.2: deprecated the snooze button. It filed an appeal and won. | 65 | C | tombol snooze | — | ELIMINASI — tombol dipersonifikasi (mengajukan banding) = premis benda sadar, dilarang riset toaster; juga bentrok motif dengan A1 |
| D1 | v7.3.1: hotfix — the elevator doors no longer close on the user running toward them. They wait. They judge. | 107 | D | pintu lift menutup | — | ELIMINASI — dua lelucon ("They wait. They judge." = lelucon kedua + personifikasi pintu) |
| D2 | v8.0.0: fixed the umbrella staying home on the one day it rains. The forecast still blames the user. | 100 | D | payung tertinggal saat hujan | satu hari hujan | ELIMINASI — eskalasi lemah ("blames the user" datar tanpa twist); kalah vs A1 |
| E1 | v3.3.3: fixed autocorrect changing 'meeting' to 'melting'; the ducking problem remains. See bug #4821. | 102 | E | autocorrect | bug #4821 | ELIMINASI — lelucon sebenarnya ("ducking") terkubur di tengah, bukan di akhir; "meeting→melting" bukan fail autocorrect yang dikenali |

## Duel pairwise (K1-E: 1 lolos screen → 2 satu ide → 3 detail konkret → 4 twist di akhir → 5 terpendek + eskalasi paling logis-absurd)

Babak 1 (12 → 6): A1 kalahkan A2 (motif segar vs jenuh); A1 kalahkan A3 (twist mendarat vs membingungkan);
B1 kalahkan B2 (detail konkret "fridge" vs "good part" kabur); B3 kalahkan D2 (punch akhir "expired in 2019" vs eskalasi lemah);
C1 kalahkan C2 (eskalasi "watch four" vs klise kaus kaki); C1 kalahkan C3 (satu ide vs personifikasi tombol);
D1 kalah E1 (keduanya lemah — D1 kalah di babak 2 karena dua lelucon; E1 kalah karena punch bukan di akhir).
Lolos babak 1: A1, B1, B3, C1, D1, E1 — lalu D1 dan E1 gugur di uji (2)/(4): D1 dua lelucon, E1 twist di tengah.

Babak 2 (6 → 3): A1 kalahkan B3 (2 angka konkret vs 1; eskalasi 3 lapis vs 1 lapis);
C1 kalahkan B1 (punch "Won't fix" di kata terakhir vs twist B1 yang mendarat di tengah kalimat kedua);
B1 kalahkan D1/E1 (satu ide utuh vs dua lelucon / twist di tengah).
Finalis: A1, C1, B1.

Final (3 → 1):
- A1 vs C1 → A1 menang. C1 lebih pendek (79 vs 105) tapi A1 unggul di kriteria (3) dan (4):
  dua angka konkret (7, 2019) vs satu (empat); eskalasi tiga lapis (diperbaiki → tetap menyalahkan HP →
  sudah jadi known issue sejak 2019, changelog-nya sendiri menyerah) vs satu lapis C1.
  Premis A1 juga lebih "minor life bug" (alarm) dibanding C1 (kebiasaan binge-watching).
- A1 vs B1 → A1 menang. Setup B1 ("the eyes now find the phone") bukan bug itu sendiri;
  A1 setiap klausanya mengeskalasi bug yang sama.
- C1 vs B1 → C1 menang (punch di kata terakhir, B1 twist di tengah).

## Pemenang

**#1 — A1 (105 karakter):**
`v6.0.3: fixed the alarm snoozing itself 7 times; the user still blames the phone. Known issue since 2019.`

Alasan menang: motif snooze tidak muncul satu pun di top-30 dua papan sejenis (segar);
struktur juara rank 3 patch-notes; detail konkret ganda (7, 2019); punch di kata terakhir;
satu ide; suara changelog datar; lolos uji potong-setup K1-B (hapus kalimat pertama → lelucon mati,
jadi setup dipertahankan).
