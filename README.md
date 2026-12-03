# ConvTool v1.9.10

Aplikasi desktop Windows untuk 6 alat konversi & resize — dipakai lewat
**klik kanan di Windows Explorer**. Dibangun dengan Python + tkinter
(bawaan Python) + Pillow + PyMuPDF, dibungkus jadi satu file
`ConvTool.exe` dengan PyInstaller.

Bahasa UI: Indonesia (nama ukuran tetap Inggris: Small / Medium / Large /
Phone / Custom, seperti dialog "Image Resizer for Windows").

## Perubahan v1.9.10 (3 Des 2026)

- **Maximize lebih mantap + versi terlihat di judul dialog.** Bila
  state zoomed tidak menempel, dialog memasang sendiri geometri
  selayar penuh 250 ms sesudah dibuka — jadi tetap terbuka besar
  walau window manager menolak zoom. Judul dialog kini menampilkan
  versi (`Edit EXIF — Foto 1 dari 1 (ConvTool v1.9.10)`), supaya
  langsung kelihatan versi berapa yang sedang berjalan.
- **install.bat lebih jelas:** bila `ConvTool.exe` lama masih
  berjalan, install berhenti dulu dan menyuruh menutup semua
  jendela ConvTool (sebelumnya copy gagal diam-diam); pesan gagal
  salin juga menyebut kemungkinan itu.
- Uji GUI 119/119, termasuk pengecekan baru: cadangan maximize
  memakai geometri selayar dan judul menampilkan versi.

## Perubahan v1.9.9 (3 Des 2026)

- **EXIF Editor + Watermark kini buka langsung maximize.** Atas
  permintaan Rif ("mending buka langsung maximize saja"): dialog
  langsung layar penuh saat dibuka, jadi ketiga kolom (daftar |
  pratinjau | form) berdampingan dan form langsung terlihat — tidak
  lagi membuka kecil lalu menumpuk. Bila jendela dikecilkan manual,
  susunan responsif v1.9.7/v1.9.8 tetap berlaku (menumpuk, tanpa
  scrollbar horizontal).
- Uji GUI 115/115, termasuk pengecekan baru: dialog meminta state
  zoomed saat dibuka.

## Perubahan v1.9.8 (3 Des 2026)

- **EXIF Editor kini benar-benar pas di layar sempit berskala DPI.**
  Perbaikan v1.9.7 masih menyisakan scrollbar horizontal di jendela
  798 px pada skala DPI 1.25 (screenshot Rif 3 Des 2026): tabel tag
  EXIF dengan kolom tetap 180+480 = 660 px memaksa isi selebar 686 px
  padahal canvas cuma 623 px, sehingga pratinjau tampak bergeser ke
  kanan dengan ruang kosong di kiri. Kini di mode sempit kolom tabel
  mengecil mengikuti lebar jendela (dan kembali 180/480 di mode lebar),
  dan isi dipas selebar jendela — tidak ada lagi scrollbar horizontal
  di mode sempit, di kedua dialog (EXIF + Watermark).
- Uji GUI 113/113, termasuk skenario baru: dialog EXIF + Watermark
  pada skala DPI 1.25 di jendela 638x584 (setara 798x730 fisik),
  digeser lebih sempit, lalu kembali lebar.

## Perubahan v1.9.7 (27 Nov 2026)

- **EXIF Editor + Watermark responsif.** Di layar sempit, kolom-kolom
  dialog menumpuk ke bawah (daftar di atas, pratinjau, lalu form)
  supaya form tidak terpotong di luar layar — di layar lebar tetap
  berdampingan seperti semula. Susunan berubah otomatis saat jendela
  di-resize. Scrollbar horizontal ditambahkan sebagai jaring
  pengaman bila isi tetap lebih lebar dari jendela.
- Perbaikan `fit_to_screen`: ukuran jendela dihitung dari isi
  sebenarnya, dan jendela yang sudah tampil tidak disusutkan di
  bawah ukurannya saat ini.
- Uji GUI 100/100 di layar 1024x600, 800x600, dan 1366x768.

## Update otomatis (baru di v1.9.6)

- **Exe jadi dari GitHub, tanpa Python.** Tiap versi baru di-build
  otomatis di GitHub (GitHub Actions, `.github/workflows/build.yml`)
  dan dilampirkan di halaman **Releases** sebagai `ConvTool.exe`
  + paket zip `ConvTool-vX.Y.Z.zip` (exe + install.bat +
  uninstall.bat + README + CHANGELOG). Pengguna cukup unduh zip,
  ekstrak, lalu `install.bat` sebagai Administrator — tidak perlu
  install Python sama sekali. `install.bat` kini menerima
  `ConvTool.exe` di sampingnya (paket zip) atau di `dist/`
  (hasil `build.bat` lokal).
- **Notif pembaruan.** Tiap kali ConvTool dibuka, aplikasi mengecek
  rilis terbaru di GitHub (repo publik, tanpa login) di thread latar,
  maksimal sekali sehari. Offline = diam saja, tool tetap jalan.
  Ada versi baru -> dialog "Versi baru tersedia" (sekali per versi)
  berisi catatan perubahan. Pilih **Perbarui**: exe baru diunduh,
  aplikasi menutup, updater PowerShell mengganti exe lama (minta
  izin UAC bila perlu, mis. terpasang di `C:\Tools`), lalu aplikasi
  dibuka lagi. Pilih **Nanti**: tidak ditanya lagi untuk versi itu.
- **Periksa manual.** Launcher punya tombol "Periksa Pembaruan" +
  label versi. Launcher kini grid 2 kolom supaya muat di layar kecil
  (1024x600) — daftar 1 kolom + tombol bawah dulu terpotong.
- **Cara rilis baru.** Naikkan `APP_VERSION` di `update_check.py`
  (+ tulis catatan di `CHANGELOG.md`), push ke `main` — workflow
  otomatis build exe + buat GitHub Release `vX.Y.Z`. Bila rilis
  untuk versi itu sudah ada, workflow berhenti tanpa membuat ganda.
  Pengecualian rilis pertama (v1.9.6): file workflow
  (`.github/workflows/build.yml`) tidak bisa dibuat lewat API
  GitHub, jadi ditambahkan lewat web UI — sesudah itu jalankan
  sekali manual dari tab Actions (Run workflow), selanjutnya
  otomatis.
- Catatan: v1.9.6 adalah instalasi manual terakhir — sesudah
  terpasang, versi berikutnya datang lewat notif di atas.

## Perubahan v1.9.6 (19 Nov 2026)

- Notif + self-update exe dari GitHub Releases (lihat atas).
- Launcher grid 2 kolom + tombol "Periksa Pembaruan" + label versi.
- `install.bat` menerima exe di sampingnya atau di `dist/`.
- Uji baru: `tests/test_update_check.py` (20 uji: banding versi,
  parsing rilis, sekali-sehari, sekali-per-versi, unduh + cek ukuran,
  isi skrip updater, cek latar) + uji GUI (dialog update sekali per
  sesi, Nanti menandai versi, Perbarui memanggil pemasang; launcher
  muat di 1024x600).

## Perubahan v1.9.5 (19 Nov 2026)

- **Edit EXIF: daftar foto jadi sidebar kiri — Varian B (mockup
  19 Nov, dipilih Rif).** Susunan: daftar foto | pratinjau |
  form + peta. Daftar selebar jendela di atas (v1.9.4) dihapus —
  jelek, menutupi dan memanjang. Daftar memanjang mengikuti tinggi
  kolom pratinjau/form, dengan scrollbar bila foto tidak muat.
- **Toggle sembunyi/tampil untuk daftar foto.** Tombol « di kepala
  sidebar menyembunyikan daftar (jendela menyempit mengikuti);
  tombol » di tepi kiri menampilkannya lagi di posisi semula.
  Watermark tidak berubah (daftarnya sudah di atas kolom kiri).
- Uji GUI bertambah: sidebar anak pertama main, judul "Foto (N)",
  sembunyikan/tampilkan (pack/unpack + posisi kembali paling kiri).

## Perubahan v1.9.4 (19 Nov 2026)

- **Daftar foto pindah ke ATAS (EXIF Editor + Watermark).** Penyebab
  daftar di bawah: daftar dulu dibuat hanya bila >1 foto, dan bila
  dibuat belakangan dari `add_files` (foto kiriman single-instance)
  ia ter-pack PALING BAWAH, di bawah tombol — persis screenshot Rif
  19 Nov 09:01. Kini daftar dibuat SELALU sejak init, di atas dialog
  (EXIF: di luar area scroll, di atas pratinjau + form, tombol tetap
  paling bawah; Watermark: di bawah label jumlah, di atas form).
  Daftar juga punya scrollbar vertikal (foto >5 bisa di-scroll).
  `add_files` kini hanya menambah baris, posisi tidak pernah pindah.
- Uji GUI bertambah: daftar sudah ada sejak 1 foto, ter-pack pertama
  (EXIF) / di atas form (Watermark), dan tetap di atas sesudah
  `add_files`.

## Perubahan v1.9.3 (19 Nov 2026)

- **Perbaikan single-instance yang beneran di Windows.** v1.9.2
  TETAP membuka banyak jendela di PC Rif (screenshot 19 Nov 08:48)
  karena bug saya: `SO_REUSEADDR`. Di Linux nilai itu TIDAK
  mengizinkan dua socket bind port yang sama (makanya semua uji di
  sini lolos), TAPI DI WINDOWS MENGIZINKAN — jadi ketiga proses
  berhasil bind 127.0.0.1:49190 dan ketiganya mengira dirinya primary.
  v1.9.3: `SO_REUSEADDR` DIHAPUS, dan election di Windows kini memakai
  **named mutex** (`CreateMutexW`, nama `ConvToolSingleInstance_v1`)
  — mekanisme standar Windows untuk single-instance. Socket localhost
  hanya dipakai untuk meneruskan daftar file, bukan untuk election.
  Kiriman ke primary dicoba ulang 4x (tiap percobaan maks 0,5 detik)
  untuk menutup jeda antara primary merebut mutex dan listener-nya
  siap; bila bind listener gagal sesudah menang mutex, mutex dilepas
  lagi supaya proses berikutnya tidak terkunci.
- Kait diagnostik `CONVTOOL_STATE_FILE`: bila env var ini diset,
  `_poll_ipc` menulis daftar file dialog aktif ke berkas itu tiap
  tick — dipakai uji E2E untuk membuktikan kiriman benar-benar
  masuk ke dialog primary.
- Uji E2E kini membuktikan penggabungannya, bukan cuma proses B
  keluar cepat: dialog proses A berisi 3 foto sesudah kiriman B.

## Perubahan v1.9.2 (19 Nov 2026)

- **Satu jendela beneran, meski Explorer memanggil exe sekali per
  file.** Bukti screenshot Rif 19 Nov 08:30: 8 item terpilih, tiap
  jendela "Foto 1 dari 1" — MultiSelectModel=Player v1.9.1 TIDAK
  berlaku di PC itu (registry lama belum di-install ulang, atau
  nilainya tidak dihormati untuk SubCommands). v1.9.2 tidak lagi
  bergantung pada registry: **single-instance** (`single_instance.py`,
  socket localhost 127.0.0.1:49190, stdlib saja). Proses pertama jadi
  primary dan membuka SATU dialog berisi daftar; proses berikutnya
  meneruskan file-nya ke primary (tunggu ACK, maks 2 detik) lalu
  langsung keluar. Dialog yang sedang terbuka menerima kiriman lewat
  `add_files()` (EXIF, Watermark, Resize, Images to PDF, PDF to
  Images); kiriman ber-verb beda antre dan dibuka sesudah dialog
  aktif tutup. Bila port dipakai aplikasi lain / primary mati di
  tengah jalan, proses jalan sendiri (standalone) — file tidak hilang.
- `cek-instalasi.bat` kini memeriksa MultiSelectModel (bagian 4b):
  bila belum "Player", jalankan ulang install.bat sebagai Administrator.
- Uji baru: `tests/test_single_instance.py` (13 uji: claim, forward,
  merge, kiriman sampah diabaikan, fallback standalone) dan
  `tests/test_e2e_single_instance.py` (2 proses nyata di Xvfb:
  proses B keluar 0,5 detik dengan kode 0 sementara proses A tetap
  hidup dengan dialognya). Uji GUI bertambah: `add_files` tiap dialog
  + `_poll_ipc` menggabungkan kiriman ke dialog terbuka.

## Perubahan v1.9.1 (19 Nov 2026)

- **Pilih banyak foto di Explorer kini membuka SATU jendela.**
  Akar masalahnya BUKAN di aplikasi: tanpa `MultiSelectModel`,
  Windows Explorer memanggil command klik kanan SEKALI PER FILE
  (satu `"%1"`) — pilih 5 foto = 5 proses ConvTool.exe = 5 dialog
  yang muncul satu-persatu. v1.9.0 sudah membuat aplikasi membuka
  satu dialog berisi daftar, tapi aplikasi tidak pernah menerima
  banyak file sekaligus dari Explorer, jadi dari sisi Rif tidak
  ada yang berubah. Kini tiap verb di `context_menu.reg.template`
  punya `"MultiSelectModel"="Player"`, sehingga Explorer memanggil
  command SEKALI dengan semua file terpilih sebagai argumen — lalu
  satu dialog berisi daftar foto yang terbuka. **WAJIB jalankan
  ulang install.bat sebagai Administrator** setelah update ini,
  supaya registry di PC ikut berubah (registry lama tanpa
  MultiSelectModel masih yang dipakai bila tidak di-install ulang).
- Uji baru `test_context_menu_multiselect`: memastikan ke-7 verb
  CommandStore punya MultiSelectModel=Player dan command-nya
  memakai `%1`.

## Perubahan v1.9.0 (19 Nov 2026)

- **Banyak file, satu frame.** Dulu Edit EXIF membuka satu dialog
  PER foto (pilih 5 foto = 5 jendela berurutan). Kini satu dialog
  untuk semua foto: daftar foto di atas, klik untuk mengedit foto
  itu; edit tiap foto disimpan sementara saat pindah foto, jadi
  tidak hilang. Tombol "Simpan" menyimpan foto yang dibuka,
  "Simpan Semua" menyimpan semua foto yang sudah diedit.
  Watermark juga kini punya daftar foto di kiri — klik foto untuk
  melihat pratinjaunya (judul pratinjau: "foto 2 dari 5"); Terapkan
  tetap menerapkan ke semua foto. Resize / Images to PDF / PDF to
  Images memang sudah satu dialog untuk banyak file.
- **Dialog responsif di layar kecil.** Dulu semua dialog berukuran
  tetap (`resizable(False, False)`): di layar kecil (mis. 1024x600)
  isinya melebihi layar dan tombol bawah tertutup. Kini isi dialog
  ada di dalam ScrollableFrame (ui_common): isi bisa di-scroll
  dengan mouse wheel, tombol bawah selalu terlihat, dan tinggi
  jendela dibatasi 92% layar (`ScrollableFrame.fit_to_window` —
  tinggi canvas = sisa layar setelah tombol/judul/daftar).
  Berlaku untuk semua dialog: Resize (gambar & PDF), Images to PDF,
  PDF to Images, EXIF Editor, Watermark.
- **Uji GUI headless baru** (`tests/test_gui_smoke.py`, jalan di
  bawah Xvfb layar 1024x600): memastikan semua dialog muat di layar
  dan setiap tombol terlihat penuh, plus perilaku multi-foto EXIF &
  Watermark. Uji ini sempat menangkap bug nyata: tombol Simpan EXIF
  di y=574 dari jendela 564 (terpotong) — diperbaiki dengan
  perhitungan tinggi dari `winfo_reqheight` jendela (padding pack
  ikut terhitung).

## Perubahan v1.8.5 (17 Nov 2026)

- **Resize PDF Small kini 1-bit (hitam-putih pekat) 150 DPI.**
  Laporan Rif: D-Hasil 22.133 KB, Small v1.8.4 (gray 100 DPI)
  hanya turun beberapa KB — scan aslinya sudah setara gray 100 DPI
  q55, jadi JPEG gray tidak bisa mengalahkannya. Small kini merender
  halaman lalu mengubahnya jadi hitam-putih pekat (ambang 160):
  noise JPEG yang membengkakkan scan asli hilang total. Tes
  simulasi D-Hasil 6 halaman: asli 1.049 KB jadi Small 8 KB
  (0,8%), Medium 108 KB, Large 1.048 KB (fallback). Untuk dokumen
  Rif 22,1 MB, Small diperkirakan jadi ratusan KB.
- Medium tetap grayscale 100 DPI q55, Large tetap warna 200 DPI q85.
  Jaminan anti-membesar dari v1.8.4 tetap berlaku.

## Perubahan v1.8.4 (17 Nov 2026)

- **Resize PDF: hasil tidak pernah lebih besar dari aslinya.**
  Laporan Rif: D-Hasil scan warna 22.133 KB, hasil Small v1.8.3
  malah 28.999 KB. Penyebab: render warna menyimpan 3 kanal noise —
  bila scan aslinya sudah terkompresi efisien, JPEG warna di 100 DPI
  bisa lebih besar dari aslinya. Perbaikan: **Small dan Medium kini
  hitam-putih** (100 DPI q55 / 150 DPI q70), Large tetap berwarna
  (200 DPI q85). Tes simulasi scan 6 halaman: asli 389 KB jadi
  Small 53 KB, Medium 132 KB, Large 380 KB.
- **Jaminan anti-membesar:** bila hasil render ternyata tetap lebih
  besar dari aslinya, output diganti salinan asli yang dibersihkan
  (garbage + deflate + clean) — tidak pernah lebih besar.
- Dialog selesai kini menampilkan ukuran sebelum -> sesudah per file
  (mis. "D-Hasil (Small).pdf: 21,1 MB -> 2,8 MB"), dan menulis
  "(tidak bisa lebih kecil — sudah optimal)" bila file memang sudah
  optimal.

## Perubahan v1.8.3 (17 Nov 2026)

- **Resize PDF DIPERBAIKI (laporan Rif: ukuran hasil tetap sama).**
  Penyebab: cara lama memakai `show_pdf_page` — halaman baru hanya
  menampilkan ulang konten asli, gambar di dalamnya tetap tersimpan
  utuh pada resolusi penuh, jadi ukuran file tidak berubah sama
  sekali. Cara baru: tiap halaman di-render jadi JPEG lalu disusun
  kembali — ukuran file benar-benar mengecil (tes: PDF foto 2
  halaman 3,17 MB jadi Small 537 KB, Medium 1,31 MB, Large 3,00 MB).
- **Opsi Resize PDF kini langsung Small / Medium / Large** (bukan
  ukuran piksel gambar lagi): Small = 100 DPI + JPEG q55 (file
  paling kecil), Medium = 150 DPI + JPEG q70, Large = 200 DPI +
  JPEG q85 (paling dekat aslinya). Catatan: halaman hasil adalah
  gambar, teks di PDF tidak bisa diseleksi lagi.

## Perubahan v1.8.2 (17 Nov 2026)

- **Perbaikan build dari unduhan GitHub:** `build.bat` kini membuat
  folder `assets` kosong bila belum ada sebelum memanggil PyInstaller.
  Repo GitHub tidak membawa folder `assets` (ikon PNG biner tidak ikut
  push), sehingga build dari hasil unduh GitHub gagal dengan
  `ERROR: Unable to find '...\assets' when adding binary and data
  files`. Ikon tetap opsional — tanpa file ikon, aplikasi memakai
  gambar lensa di pill "GPS Map Camera".

## Perubahan v1.8.1 (12 Nov 2026)

- **Perbaikan instalasi di Windows ARM64 (Snapdragon):** PyMuPDF
  dipin ke `==1.28.2`. `requirements.txt` lama (`PyMuPDF>=1.24`)
  membuat pip mengambil 2.1, yang tidak punya wheel untuk
  `win_arm64` — pip lalu jatuh ke source tarball dan mencoba
  meng-compile MuPDF dari source, gagal karena Visual Studio 2022
  tidak terpasang. 1.28.2 adalah satu-satunya versi dengan wheel
  `win_arm64` (cp310-abi3, cocok untuk Python 3.10+, termasuk 3.11).
  Aplikasi sendiri tidak berubah; bila sudah terinstal, tidak perlu
  build ulang dari zip ini — cukup `pip install "PyMuPDF==1.28.2"`
  lalu jalankan `build.bat` lagi.

## Perubahan v1.8 (11 Nov 2026)

- **Pratinjau/alamat stuck di "Me-render..." / "Memuat alamat..." —
  DIPERBAIKI.** Penyebab: hasil thread latar dikirim lewat
  `widget.after()` dari thread — panggilan tkinter dari thread lain
  rawan hilang (race di Tcl), kadang tampil kadang tidak, tanpa error.
  Sekarang thread hanya memasukkan hasil ke `queue.Queue`, dan main
  thread memeriksa antrean tiap 200 md (`_poll_results`). Pola ini
  dipakai di dialog Watermark DAN EXIF Editor (peta EXIF juga pernah
  stuck dengan gejala sama).
- **Popup kalender tidak jelas — DIPERBAIKI.** Penyebab: popup
  mencampur pack (frame header) + grid (tanggal) di container yang
  sama — tkinter menolaknya sehingga kalender tidak tampil, hanya
  tombol < > yang kelihatan. Sekarang seluruh popup memakai grid
  saja, plus tombol Batal.
- **Pratinjau lebih cepat**: dirender dari salinan foto maks 1200 px
  (tampil di ~420 px, jadi render full 4000x3000 hanya membuang
  waktu); hasil akhir Terapkan tetap full-res.
- Uji logika: 98/98 lolos.

## Perubahan v1.7 (11 Nov 2026)

- **Pratinjau watermark terpotong saat foto landscape — DIPERBAIKI.**
  Penyebab: kolom pratinjau hanya selebar teks "Me-render pratinjau..."
  (~150 px), sementara gambar pratinjau selalu dibuat 460 px dan jendela
  (`resizable=False`) tidak membesar mengikuti gambar — jadi foto
  landscape terpotong di tepi dan teks alamat di kartu (sisi kiri)
  tidak kelihatan; di foto portrait tidak terasa karena gambarnya
  sempit. Perbaikan: kolom pratinjau diberi lebar awal ~420 px, dan
  gambar pratinjau diskalakan ke lebar kolom SEBENARNYA saat tampil
  (`core.fit_within`, tidak pernah diperbesar).
- Alamat di pratinjau: bila screenshot diambil saat "Memuat alamat..."
  masih berjalan, alamat memang belum ada — muat alamat (Nominatim) dan
  unduh tile peta bisa makan beberapa detik pada pemuatan pertama;
  begitu alamat terisi, pratinjau ikut me-render ulang otomatis.
- Uji logika: 95/95 lolos.

## Perubahan v1.6 (11 Nov 2026)

- **EXIF Editor**: tanggal memakai datepicker kalender + jam memakai time
  picker (spinbox); tag lain bisa diedit (dobel-klik nilai: Make, Model,
  ImageDescription, Artist, Copyright, Software, XResolution,
  YResolution); peta dimuat terpisah dari alamat (peta tampil segera
  setelah tile siap) + tile diunduh paralel sehingga tidak terasa "gagal";
  klik peta memilih koordinat (sudah ada sejak v1, kini ada petunjuknya).
  Orientation selalu 1 karena foto hasil simpan sudah ditegakkan.
- **Watermark Klasik & Job**: tanggal/jam memakai datepicker + time
  picker; pratinjau LANGSUNG di samping form (kolom kanan), diperbarui
  otomatis tiap isian berubah (tombol Pratinjau terpisah dihapus).
- **Images to PDF**: pilihan orientasi (Portrait/Landscape), ukuran
  kertas (A4/Folio/Letter/Legal/A5), mode gambar (fit dalam margin /
  full memenuhi halaman, dipotong tengah), dan resize gambar sebelum
  dimasukkan (Original/Small/Medium/Large — Small = PDF lebih kecil).
- **Perbaikan v1.5**: dialog klik kanan tidak muncul — penyebabnya
  `transient(parent)` ke root yang disembunyikan; kini transient hanya
  bila induk terlihat + dialog dipaksa tampil (deiconify/lift/focus).
- Uji logika: 91/91 lolos (termasuk round-trip klik-peta, edit tag EXIF,
  dan varian PDF baru).

## 6 alat

| # | Alat | Menu klik kanan | Hasil |
|---|------|-----------------|-------|
| 1 | **Resize Pictures** | foto JPG/JPEG/PNG/WEBP | File baru `nama (Small).jpg` dst. Ukuran: Small 854×480, Medium 1366×768, Large 1920×1080, Phone 320×569, Custom (Fit/Fill/Stretch + Pixels/Percent). Default: tidak pernah memperbesar, buat salinan (asli tidak ditimpa). Opsi lanjutan: kualitas JPEG (default 90), format output (ikut asli/JPEG/PNG). |
| 2 | **Resize PDF** | file PDF | PDF baru `nama (Small).pdf`; tiap halaman jadi berukuran target (px pada 96 DPI → point = px×72/96), konten diskalakan agar muat dan diletakkan di tengah. Konten tidak pernah diperbesar. |
| 3 | **Images to PDF** | foto (bisa banyak) | Satu PDF, tiap gambar satu halaman; orientasi Portrait/Landscape, kertas A4/Folio/Letter/Legal/A5, gambar fit dalam margin atau full memenuhi halaman (potong tengah), resize gambar Original/Small/Medium/Large. Ada tombol Tambah Gambar di dialog. |
| 4 | **PDF to Images** | file PDF | Tiap halaman jadi gambar `nama_p001.png` dst di folder yang sama, pada ukuran pilihan (sisi terpanjang dalam piksel), format PNG/JPG. |
| 5 | **Edit EXIF** | foto | Dialog: foto + tanggal & jam (DateTimeOriginal — datepicker kalender + time picker) + GPS lat/lon (bisa diedit) + pratinjau peta kecil (tile OSM; klik peta untuk geser koordinat) + alamat (Nominatim) + kamera make/model + daftar tag lain (dobel-klik nilai untuk mengedit: Make, Model, ImageDescription, Artist, Copyright, Software, XResolution, YResolution). Simpan = salinan baru `nama_exifedit.jpg` — asli tidak pernah ditimpa, semua EXIF lain dipertahankan. |
| 6 | **Watermark Klasik / Job** | foto | Stempel GPS mengikuti aplikasi web Stempel Foto GPS Web (bukan Galeriku — ada perbedaan: web memakai titik desimal & strip Job padat). **Klasik**: kartu gelap translusen 83% lebar foto + bayangan + peta satelit Esri + pill "GPS Map Camera" + judul tempat + bendera Indonesia + alamat + `Lat -7.276971° Long 112.747416°` (titik desimal) + tanggal `Kamis, 24/09/2026 09:22 GMT +07:00` + baris cuaca opsional. **Job**: strip abu-abu PADAT #7d7d7d + peta jalan OSM + alamat + tempat maks 3 baris + lat/lon + tanggal `2026-11-02(Sen) 07:23(AM)` + cuaca di kanan (ikon + `28°C` / `82°F`, default Berawan 28°C, bisa dimatikan). Dialog: tanggal/jam memakai datepicker + time picker, field Tempat terpisah, suhu & kondisi cuaca, slider Ukuran stempel 70–150% (default 100%), dan **pratinjau langsung di samping form** (diperbarui otomatis tiap isian berubah). Tempat terisi otomatis saat "Muat alamat": diturunkan dari data terstruktur Nominatim sebagai "Kecamatan {kecamatan}, {provinsi}, {negara}" (kecamatan = municipality, bukan bagian pertama/terakhir alamat) — mis. "Kecamatan Wonocolo, Jawa Timur, Indonesia"; masih bisa diedit manual. Data dari EXIF foto (GPS + DateTimeOriginal); bila GPS tidak ada, isi manual di dialog. Hasil `nama_klasik.jpg` / `nama_job.jpg`, GPS + tanggal asli dipertahankan. Tanpa field Nama Pekerjaan/Catatan/Altitude/Akurasi. |

## Cara install di PC Windows

1. **Salin folder ini** ke PC (mis. `C:\ConvTool-src\` atau di mana saja).
2. **Build exe** — dobel-klik `build.bat`. Butuh Python 3.10+ (install dari
   python.org, centang "Add python.exe to PATH") + internet (pip akan
   mengunduh Pillow, PyMuPDF, PyInstaller). Hasil: `dist\ConvTool.exe`.
   - Atau tanpa build: jalankan langsung `python convtool.py` (butuh
     `pip install -r requirements.txt` dulu).
3. **Install menu klik kanan** — klik kanan `install.bat` → **Run as
   administrator**. Ini menyalin `ConvTool.exe` ke `C:\Tools\ConvTool\`
   dan mendaftarkan submenu **ConvTool** di registry.
4. **Klik kanan pertama** — klik kanan sebuah foto JPG di Explorer →
   **ConvTool** → pilih alat, mis. **Resize Pictures**.

Tanpa klik kanan pun bisa: jalankan `ConvTool.exe` tanpa argumen untuk
membuka jendela launcher berisi 6 alat, atau dari baris perintah:

```
ConvTool.exe <verb> <file> [file...]
verb: resize-image | resize-pdf | images-to-pdf | pdf-to-images |
      exif | watermark-klasik | watermark-job
```

Contoh: `ConvTool.exe resize-image "C:\Foto\liburan.jpg"`

## Uninstall

Klik kanan `uninstall.bat` → **Run as administrator**. Menghapus semua
key registry ConvTool + folder `C:\Tools\ConvTool`. File hasil (foto/PDF)
tidak ikut dihapus.

## Aturan nama file hasil

- Resize gambar/PDF: `nama (Small).jpg`, `nama (Medium).pdf`, dst.
  (Custom → `nama (Custom).jpg`).
- PDF to Images: `nama_p001.png`, `nama_p002.png`, dst.
- Edit EXIF: `nama_exifedit.jpg`.
- Watermark: `nama_klasik.jpg`, `nama_job.jpg`.
- File asli **tidak pernah** ditimpa, kecuali bila checkbox
  "Resize the original pictures (don't create copies)" dicentang.

## Batasan yang diketahui (v1)

- **Windows 11**: entri registry klasik muncul di bawah **"Show more
  options"** di menu klik kanan, bukan di menu utama. Supaya muncul di
  menu utama perlu didaftarkan sebagai handler modern (IExplorerCommand)
  — di luar cakupan v1.
- **.exe dan registry belum pernah diuji** — build & install baru bisa
  dijalankan di PC Windows (VM Linux tidak bisa cross-compile .exe
  dengan PyInstaller dan tidak punya registry). `build.bat` /
  `install.bat` sudah diperiksa konstruksinya (sintaks + path), tapi
  uji nyatanya tetap di PC.
- **GUI tkinter belum diuji headless** — yang diuji di VM adalah logika
  inti (lihat `tests/test_convtool.py`: 63 uji, semua lolos). Dialog
  perlu dicek sekali di PC: buka tiap alat, pastikan tampil & tombol
  bekerja.
- **Butuh internet** untuk: tile peta (OSM/Esri), alamat reverse-geocode
  (Nominatim). Bila offline: peta diganti sketsa, alamat menampilkan
  pesan offline — alat tetap jalan.
- **Skala watermark tetap 1.0** (tanpa slider 70–150% seperti Galeriku).
- **Resize PDF tidak memperbesar** konten yang halamannya sudah lebih
  kecil dari target (konsisten dengan "Make pictures smaller but not
  larger").
- **Multi-pilih di Explorer**: Windows memanggil exe sekali per file;
  untuk Images to PDF, tambahkan gambar lain lewat tombol
  **Tambah Gambar** di dialog.
- **Foto HEIC** tidak didukung (Pillow standar tidak membaca HEIC).
- **"Ignore the orientation of pictures"** (default ON, seperti
  aslinya): bila ON, orientasi EXIF diabaikan (piksel apa adanya);
  bila OFF, foto diputar sesuai EXIF dulu.

## Struktur file

```
convtool.py            Entry point + launcher + routing CLI
core.py                Logika inti (preset, resize, EXIF, tile, PDF, geocode)
ui_common.py           Widget preset ukuran bersama
pickers.py             DatePickerEntry (popup kalender) + TimePickerEntry
resize_dialog.py       Dialog Resize gambar & PDF
pdf_tools.py           Dialog Images -> PDF & PDF -> Images
exif_editor.py         Dialog EXIF Editor
watermark.py           Render watermark Klasik & Job (Pillow)
watermark_dialog.py    Dialog Watermark (form data + pratinjau langsung)
requirements.txt       Pillow, PyMuPDF
build.bat              Build ConvTool.exe (di PC Windows)
install.bat            Copy exe + daftarkan menu klik kanan (admin)
uninstall.bat          Hapus menu klik kanan + folder install (admin)
context_menu.reg.template  Template registry (diisi install.bat)
assets/                Ikon GPS Map Camera (untuk pill watermark Klasik)
tests/test_convtool.py Uji logika inti (headless)
```

Referensi layout watermark: `~/workspace/galeriku/src/com/gobel/galeriku/Watermark.java`
dan Stempel Foto GPS Web (`~/workspace/ts-spaces/stempel-foto-gps-web/`).
