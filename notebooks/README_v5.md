# Skripsi NIDS v5 — Petunjuk implementasi

Empat notebook v5 adalah **salinan revisi v4**, ditulis ke folder baru. Dataset dan label tetap Normal-vs-DoS, bukan DDoS.

## Cara menjalankan
1. Unggah empat `.ipynb` ke Colab/Drive di folder `Skripsi_NIDS` (berkas v4 jangan diganti).
2. Pertahankan dataset pada jalur yang digunakan v4. Pakai lingkungan CPU/GPU dan versi library yang sama untuk seluruh preset yang dibandingkan.
3. Jalankan preset B_NOSMOTE, B_SMOTE di ketiga dataset; CW 10 seed di UNSW-NB15 dan CICDoS2017; varian lain opsional namun notebook 4 masih mengharapkan 22 kombinasi preset v4.
4. Jalankan notebook 4 setelah skor `*_scores.npz` terkumpul. Gunakan laporan `v5_score_based_metrics.csv`, `v5_primary_paired_results.csv`, dan `v5_quality_assurance.csv`.
5. Tinjau berkas `*_check_determinism.csv`, `*_full_replay.csv`, `*_v5_rnn1_dense_proof.csv`, dan `*_matched_dense.csv`.

## Aturan metodologi
- Dataset NSL/UNSW mengikuti random resplit setelah concat official files; tidak boleh diklaim sebagai official evaluation.
- Threshold untuk evaluasi operasional **dipilih dari VALIDASI**, kemudian dipakai satu kali pada TEST. FPR aktual TEST dapat melebihi 1%.
- `test_tpr_at_test_fpr_1pct_descriptive` memakai kurva test hanya untuk deskripsi ranking; jangan digunakan memilih threshold.
- `V5_PR_AUC_EQUIVALENCE_MARGIN=0.01` adalah margin eksploratif, **bukan preregistrasi dan bukan bukti bahwa model sama**.
- Uji statistik 10 seed mengukur variasi seed/split, bukan generalisasi ke lingkungan dunia nyata.
- Uji determinisme full replay otomatis untuk seed pertama model DNN pada baseline B_NOSMOTE. Membutuhkan pelatihan ulang sekali.
- `results_v4` harus tetap tidak berubah; jalankan semua eksperimen ke `results_v5`.
- Script diuji **kompilasi statis**, belum dieksekusi end-to-end karena dataset asli dan TensorFlow tidak ada di lingkungan lokal ini.


## Lokasi Google Drive (25 November 2026)

Folder induk: `Skripsi_NIDS`

- Folder notebook: `Skripsi_NIDS/kode V5/`
- Folder output baru: `Skripsi_NIDS/results_v5/`

Keempat notebook memakai variabel `DRIVE_MOUNT`, `PROJECT_ROOT`, dan `RESULTS_DIR` (dapat diatur melalui `os.environ` sebelum sel konfigurasi dijalankan). Default: `/content/drive`, `MyDrive/Skripsi_NIDS` di bawah mount, dan `results_v5` di bawah ROOT. Folder sumber historis di Drive bernama `results V5`; untuk membaca salinan lama, atur `RESULTS_DIR` secara eksplisit, dan gunakan folder output terpisah untuk pelatihan baru. Pasang dependensi dari `requirements-train.txt` (versi tercatat, belum diuji sebagai lockfile).
Jalankan notebook eksperimen 1–3 sampai selesai, kemudian jalankan notebook ringkasan 4.
Gunakan `RUN_PRESET` untuk setiap preset yang diperlukan; folder output akan terisi otomatis tanpa mengubah `results_v4`.

Jika `SMOKE_TEST=True`, file diagnostik disimpan pada `results_v5_SMOKE`, bukan pada folder hasil penelitian utama.

## Preset default saat pertama kali dijalankan

Pada ketiga notebook eksperimen, `RUN_PRESET = 'B_SMOTE'` secara default.
Klik **Run all** untuk menjalankan baseline B_SMOTE (10 seed per model).
Untuk mengisi SEMUA skenario v5, ubah `RUN_PRESET` satu per satu mengikuti `PRESETS` yang valid pada dataset dan jalankan ulang notebook; output setiap preset memiliki nama unik. Setelah seluruh preset yang dibutuhkan selesai, baru jalankan notebook 4 untuk ringkasan.
**Tidak ada auto-queue semua preset sekali klik** pada paket ini.
