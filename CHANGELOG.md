# ConvTool — Perubahan

## v1.9.10 (3 Des 2026)
- **Maximize lebih mantap + versi terlihat di judul dialog.** Bila state zoomed tidak menempel, dialog memasang sendiri geometri selayar penuh 250 ms sesudah dibuka. Judul dialog kini menampilkan versi, supaya langsung kelihatan versi berapa yang sedang berjalan.
- **install.bat lebih jelas:** bila ConvTool.exe lama masih berjalan, install berhenti dulu dan menyuruh menutup semua jendela ConvTool; pesan gagal salin juga menyebut kemungkinan itu.
- Uji GUI 119/119, termasuk pengecekan baru: cadangan maximize memakai geometri selayar dan judul menampilkan versi.

## v1.9.9 (3 Des 2026)
- **EXIF Editor + Watermark buka langsung maximize.** Atas permintaan Rif: dialog langsung layar penuh saat dibuka — ketiga kolom berdampingan dan form langsung terlihat, tidak lagi membuka kecil lalu menumpuk. Bila jendela dikecilkan manual, susunan responsif v1.9.7/v1.9.8 tetap berlaku (menumpuk, tanpa scrollbar horizontal).
- Uji GUI 115/115, termasuk pengecekan baru: dialog meminta state zoomed saat dibuka.

## v1.9.8 (3 Des 2026)
- **EXIF Editor pas di layar sempit berskala DPI.** v1.9.7 masih menyisakan scrollbar horizontal di jendela 798 px pada skala DPI 1.25 (screenshot Rif 3 Des 2026): tabel tag EXIF (kolom tetap 180+480 = 660 px) memaksa isi 686 px padahal canvas cuma 623 px, sehingga pratinjau bergeser ke kanan dengan ruang kosong di kiri. Kini di mode sempit kolom tabel mengecil mengikuti lebar jendela (kembali 180/480 di mode lebar) dan isi dipas selebar jendela — tidak ada scrollbar horizontal di mode sempit, di EXIF maupun Watermark.
- Uji GUI 113/113, termasuk skenario baru skala DPI 1.25 di jendela 638x584 (setara 798x730 fisik), digeser lebih sempit, lalu kembali lebar.

## v1.9.7 (27 Nov 2026)
- **EXIF Editor + Watermark kini responsif.** Di layar sempit, kolom dialog menumpuk ke bawah (daftar di atas, pratinjau, lalu form) supaya form tidak terpotong di luar layar; di layar lebar tetap berdampingan. Susunan berubah otomatis saat jendela di-resize.
- **Jaring pengaman ScrollableFrame.** Isi yang lebih lebar dari jendela tidak lagi terpotong diam-diam: ada scrollbar horizontal (Shift+wheel = scroll horizontal).
- **Perbaikan fit_to_screen.** Ukuran jendela dihitung dari isi sebenarnya; jendela yang sudah tampil tidak disusutkan di bawah ukurannya saat ini.
- Uji GUI 100/100 di layar 1024x600, 800x600, dan 1366x768.

## v1.9.6 (19 Nov 2026)
- Notif update: aplikasi mengecek GitHub saat dibuka dan memberi tahu bila ada versi baru.
- Update berupa exe jadi: unduh ConvTool.exe baru, aplikasi menutup, memasang, lalu membuka lagi sendiri — tanpa Python, tanpa build manual.
- Exe di-build otomatis di GitHub (GitHub Actions) tiap versi baru dan dilampirkan di halaman Releases.
- Launcher: tombol "Periksa Pembaruan" + label versi.
- install.bat kini menerima ConvTool.exe di sampingnya (paket zip rilis) atau di dist/ (hasil build lokal).

## v1.9.5 (19 Nov 2026)
- Edit EXIF: daftar foto jadi sidebar kiri (Varian B) + toggle sembunyi/tampil.

## v1.9.4 (19 Nov 2026)
- Daftar foto selalu dibuat sejak init, di atas dialog (EXIF) / di atas form (Watermark) + scrollbar.

## v1.9.3 (19 Nov 2026)
- Single-instance: election lewat named mutex Windows (SO_REUSEADDR di Windows mengizinkan banyak proses bind port yang sama).

## v1.9.2 (19 Nov 2026)
- Single-instance: banyak proses klik kanan digabung ke satu dialog lewat socket localhost.

## v1.9.1 (19 Nov 2026)
- MultiSelectModel=Player di semua verb CommandStore (registry).

## v1.9.0 (19 Nov 2026)
- Multi-foto satu frame (EXIF + Watermark) + dialog responsif layar kecil (ScrollableFrame).

## v1.8.5 (17 Nov 2026)
- Resize PDF Small kini 1-bit hitam-putih 150 DPI (paling kecil) + jaminan hasil tidak lebih besar dari asli.
