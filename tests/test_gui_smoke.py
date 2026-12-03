# tests/test_gui_smoke.py — Uji GUI ConvTool di bawah Xvfb (headless).
#
# Jalankan dari ~/workspace/convtool dengan layar virtual KECIL
# (mensimulasikan laptop 1024x600 — di sinilah tombol dialog dulu
# tertutup):
#   xvfb-run -a -s "-screen 0 1024x600x24" \
#       .venv-test/bin/python tests/test_gui_smoke.py
#
# Yang diuji (tanpa jaringan — foto tanpa GPS, jadi tidak ada unduh
# tile peta / reverse-geocode):
#   - semua dialog muat di layar (tinggi <= tinggi layar) dan tombol
#     bawahnya terlihat penuh (tidak tertutup / terpotong)
#   - EXIF Editor: satu dialog untuk banyak foto (daftar foto, pindah
#     foto tanpa kehilangan edit, Simpan + Simpan Semua)
#   - Watermark: satu dialog untuk banyak foto (daftar foto, klik foto
#     mengganti pratinjau)
#   - Notif pembaruan: dialog update tampil sekali per sesi, Nanti
#     menandai versi, Perbarui memanggil perform_update; launcher
#     punya tombol "Periksa Pembaruan" + label versi.
# messagebox di-patch jadi no-op supaya tidak menunggu klik.

import os
import shutil
import sys
import tkinter as tk
from tkinter import messagebox, ttk

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# messagebox tidak boleh blocking di smoke test.
messagebox.showinfo = lambda *a, **k: None
messagebox.showwarning = lambda *a, **k: None
messagebox.showerror = lambda *a, **k: None

from PIL import Image  # noqa: E402

import exif_editor  # noqa: E402
import pdf_tools  # noqa: E402
import resize_dialog  # noqa: E402
import single_instance  # noqa: E402
import ui_common  # noqa: E402
import watermark_dialog  # noqa: E402

WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work-gui")
PASSES = [0]
FAILURES = []


def check(name, cond, detail=""):
    if cond:
        PASSES[0] += 1
        print("PASS ", name, detail)
    else:
        FAILURES.append(name)
        print("FAIL ", name, detail)


def all_buttons(widget):
    """Semua tombol (tk/ttk Button) di bawah widget, rekursif."""
    out = []
    for child in widget.winfo_children():
        cls = child.winfo_class()
        if cls in ("Button", "TButton"):
            out.append(child)
        out.extend(all_buttons(child))
    return out


def _ancestor_canvas(widget):
    """Canvas ScrollableFrame yang menaungi widget, atau None bila
    widget di luar area scroll (mis. baris tombol dialog)."""
    parent = widget.master
    while parent is not None:
        if parent.winfo_class() == "Canvas":
            return parent
        parent = parent.master
    return None


def assert_fits(root, dlg, name):
    """Dialog muat di layar dan SEMUA tombolnya terlihat penuh —
    kecuali tombol di dalam area scroll (isi ScrollableFrame):
    tombol itu tidak harus terlihat sekaligus, tapi harus berada di
    dalam scrollregion sehingga dijangkau dengan scroll. (v1.9.7:
    di mode sempit, form EXIF menumpuk ke bawah dan tombol
    "Tampilkan Peta" / "Buka di OpenStreetMap" berada di bawah
    lipatan — benar dan bisa di-scroll, bukan bug.)"""
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    scr_h = dlg.winfo_screenheight()
    scr_w = dlg.winfo_screenwidth()
    h, w = dlg.winfo_height(), dlg.winfo_width()
    check("%s tinggi muat di layar (%d <= %d)" % (name, h, scr_h),
          h <= scr_h, "")
    check("%s lebar muat di layar (%d <= %d)" % (name, w, scr_w),
          w <= scr_w, "")
    dlg_top = dlg.winfo_rooty()
    for btn in all_buttons(dlg):
        canvas = _ancestor_canvas(btn)
        if canvas is not None:
            region = canvas.bbox("all")
            # Posisi tombol dalam koordinat canvas (termasuk bagian
            # yang sudah di-scroll ke atas).
            top = (btn.winfo_rooty() - canvas.winfo_rooty()
                   + canvas.yview()[0] * (region[3] - region[1]))
            bottom = top + btn.winfo_height()
            check("%s tombol '%s' di dalam area scroll"
                  % (name, btn.cget("text") or btn.winfo_class()),
                  region[1] <= top and bottom <= region[3],
                  "y=%d..%d dari %d" % (top, bottom, region[3]))
            continue
        top = btn.winfo_rooty() - dlg_top
        bottom = top + btn.winfo_height()
        check("%s tombol '%s' terlihat penuh"
              % (name, btn.cget("text") or btn.winfo_class()),
              0 <= top and bottom <= h,
              "y=%d..%d dari %d" % (top, bottom, h))


def make_photo(path, color=(40, 120, 200)):
    im = Image.new("RGB", (800, 600), color)
    im.save(path, "JPEG", quality=90)
    return path


def make_pdf(path):
    import pymupdf
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((100, 100), "Halo ConvTool", fontsize=40)
    doc.save(path)
    doc.close()
    return path


def main():
    if os.path.exists(WORK):
        shutil.rmtree(WORK)
    os.makedirs(WORK)
    root = tk.Tk()
    root.withdraw()

    photos = [make_photo(os.path.join(WORK, "foto%d.jpg" % i),
                         (40 + i * 60, 120, 200 - i * 40))
              for i in range(3)]
    pdf = make_pdf(os.path.join(WORK, "dok.pdf"))

    print("\n== dialog muat di layar kecil 1024x600 ==")
    dlg = resize_dialog.ResizeDialog(root, photos, kind="image")
    assert_fits(root, dlg, "resize gambar")
    dlg.destroy()

    dlg = resize_dialog.ResizeDialog(root, [pdf], kind="pdf")
    assert_fits(root, dlg, "resize PDF")
    dlg.destroy()

    dlg = pdf_tools.ImagesToPdfDialog(root, photos)
    assert_fits(root, dlg, "images to PDF")
    dlg.destroy()

    dlg = pdf_tools.PdfToImagesDialog(root, [pdf])
    assert_fits(root, dlg, "PDF to images")
    dlg.destroy()

    print("\n== EXIF Editor multi-foto satu frame ==")
    dlg = exif_editor.ExifEditorDialog(root, photos)
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    check("exif daftar berisi 3 foto", dlg.file_list.size() == 3, "")
    check("exif judul foto 1 dari 3",
          "Foto 1 dari 3" in dlg.title(), dlg.title())
    assert_fits(root, dlg, "EXIF editor")
    # Edit foto 1, pindah ke foto 2, kembali — edit tidak hilang.
    dlg.lat_var.set("-7.111111")
    dlg.lon_var.set("112.222222")
    dlg.file_list.selection_clear(0)
    dlg.file_list.selection_set(1)
    dlg.file_list.event_generate("<<ListboxSelect>>")
    dlg.update_idletasks()
    check("exif pindah ke foto 2",
          dlg._current == 1 and "Foto 2 dari 3" in dlg.title(),
          dlg.title())
    dlg.file_list.selection_clear(1)
    dlg.file_list.selection_set(0)
    dlg.file_list.event_generate("<<ListboxSelect>>")
    dlg.update_idletasks()
    check("exif edit foto 1 tidak hilang saat pindah",
          dlg.lat_var.get() == "-7.111111"
          and dlg.lon_var.get() == "112.222222",
          "%s, %s" % (dlg.lat_var.get(), dlg.lon_var.get()))
    # Simpan foto 1 (salinan _exifedit).
    dlg._save()
    check("exif Simpan menulis salinan",
          os.path.exists(os.path.join(WORK, "foto0_exifedit.jpg")), "")
    # Edit foto 3 lalu Simpan Semua.
    dlg.file_list.selection_clear(0)
    dlg.file_list.selection_set(2)
    dlg.file_list.event_generate("<<ListboxSelect>>")
    dlg.update_idletasks()
    dlg.lat_var.set("-7.333333")
    dlg.lon_var.set("112.444444")
    dlg._save_all()
    check("exif Simpan Semua menulis foto 3",
          os.path.exists(os.path.join(WORK, "foto2_exifedit.jpg")), "")
    dlg.destroy()

    print("\n== Watermark multi-foto satu frame ==")
    dlg = watermark_dialog.WatermarkDialog(root, photos, "klasik")
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    check("watermark daftar berisi 3 foto", dlg.file_list.size() == 3, "")
    check("watermark pratinjau awal foto 1",
          dlg._current_file == photos[0]
          and "foto 1 dari 3" in dlg.pv.cget("text"),
          dlg.pv.cget("text"))
    assert_fits(root, dlg, "watermark klasik")
    dlg.file_list.selection_clear(0)
    dlg.file_list.selection_set(1)
    dlg.file_list.event_generate("<<ListboxSelect>>")
    dlg.update_idletasks()
    check("watermark klik foto 2 ganti pratinjau",
          dlg._current_file == photos[1]
          and "foto 2 dari 3" in dlg.pv.cget("text"),
          dlg.pv.cget("text"))
    dlg.destroy()

    print("\n== sidebar Varian B + toggle (exif) ==")
    dlg = exif_editor.ExifEditorDialog(root, photos[:1])
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    # Sidebar kiri: anak pertama main, berisi 1 foto; tombol »
    # belum ter-pack (sidebar sedang tampil).
    check("exif sidebar anak pertama main",
          dlg._main_frame.pack_slaves()[0] is dlg._sidebar, "")
    check("exif sidebar 1 foto awal",
          dlg.file_list is not None and dlg.file_list.size() == 1, "")
    check("exif sidebar judul Foto (1)",
          dlg._sidebar_title_var.get() == "Foto (1)",
          dlg._sidebar_title_var.get())
    check("exif tombol tampilkan belum ter-pack",
          dlg._show_sidebar_btn.winfo_manager() == "", "")
    dlg.add_files(photos[1:])
    check("exif add_files membuat daftar 3 foto",
          dlg.file_list.size() == 3, "")
    check("exif add_files judul sidebar Foto (3)",
          dlg._sidebar_title_var.get() == "Foto (3)",
          dlg._sidebar_title_var.get())
    check("exif add_files judul jendela Foto 1 dari 3",
          "Foto 1 dari 3" in dlg.title(), dlg.title())
    dlg.add_files(photos[1:])  # kiriman duplikat diabaikan
    check("exif add_files duplikat diabaikan",
          dlg.file_list.size() == 3, "")
    # Toggle: sembunyikan -> sidebar lepas dari pack, tombol » muncul.
    dlg._hide_sidebar()
    dlg.update_idletasks()
    check("exif sembunyikan sidebar lepas dari pack",
          dlg._sidebar.winfo_manager() == "", "")
    check("exif sembunyikan tombol » ter-pack",
          dlg._show_sidebar_btn.winfo_manager() == "pack", "")
    check("exif sembunyikan daftar tetap 3 foto",
          dlg.file_list.size() == 3, "")
    # Toggle: tampilkan lagi -> sidebar kembali paling kiri.
    dlg._show_sidebar()
    dlg.update_idletasks()
    check("exif tampilkan sidebar kembali ter-pack",
          dlg._sidebar.winfo_manager() == "pack", "")
    check("exif tampilkan sidebar kembali paling kiri",
          dlg._main_frame.pack_slaves()[0] is dlg._sidebar, "")
    check("exif tampilkan tombol » lepas lagi",
          dlg._show_sidebar_btn.winfo_manager() == "", "")
    # Responsif (v1.9.7): jendela sempit -> kolom menumpuk, form
    # tetap terjangkau; jendela lebar -> kembali berdampingan.
    dlg.geometry("800x600")
    dlg.update_idletasks()
    dlg.update()
    check("exif sempit mode narrow",
          dlg._layout_mode == "narrow", dlg._layout_mode)
    form_right = (dlg._form_frame.winfo_rootx()
                  + dlg._form_frame.winfo_width())
    dlg_right = dlg.winfo_rootx() + dlg.winfo_width()
    check("exif sempit form tidak terpotong di luar jendela",
          form_right <= dlg_right + 1,
          "form %d, jendela %d" % (form_right, dlg_right))
    check("exif sempit form di bawah pratinjau (menumpuk)",
          dlg._form_frame.winfo_rooty()
          > dlg._preview_frame.winfo_rooty(), "")
    dlg.geometry("1400x900")
    dlg.update_idletasks()
    dlg.update()
    check("exif lebar mode wide kembali",
          dlg._layout_mode == "wide", dlg._layout_mode)
    check("exif lebar form di kanan pratinjau (berdampingan)",
          dlg._form_frame.winfo_rootx()
          > dlg._preview_frame.winfo_rootx(), "")
    dlg.destroy()

    dlg = watermark_dialog.WatermarkDialog(root, photos[:1], "klasik")
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    check("watermark 1 foto awal daftar sudah ada di atas form",
          dlg.file_list is not None and dlg.file_list.size() == 1
          and dlg._left_frame.pack_slaves().index(dlg._list_frame) == 2,
          "")
    dlg.add_files(photos[1:])
    check("watermark add_files membuat daftar 3 foto",
          dlg.file_list is not None and dlg.file_list.size() == 3, "")
    check("watermark add_files judul pratinjau foto 1 dari 3",
          "foto 1 dari 3" in dlg.pv.cget("text"), dlg.pv.cget("text"))
    check("watermark add_files label jumlah 3 foto",
          dlg.count_var.get().startswith("3 foto dipilih."),
          dlg.count_var.get()[:20])
    # Responsif (v1.9.7): sama seperti EXIF — sempit menumpuk,
    # lebar berdampingan lagi.
    dlg.geometry("800x600")
    dlg.update_idletasks()
    dlg.update()
    check("watermark sempit mode narrow",
          dlg._layout_mode == "narrow", dlg._layout_mode)
    right_edge = (dlg._right_frame.winfo_rootx()
                  + dlg._right_frame.winfo_width())
    dlg_right = dlg.winfo_rootx() + dlg.winfo_width()
    check("watermark sempit pratinjau tidak terpotong di luar jendela",
          right_edge <= dlg_right + 1,
          "pratinjau %d, jendela %d" % (right_edge, dlg_right))
    check("watermark sempit pratinjau di bawah form (menumpuk)",
          dlg._right_frame.winfo_rooty()
          > dlg._left_frame.winfo_rooty(), "")
    dlg.geometry("1400x900")
    dlg.update_idletasks()
    dlg.update()
    check("watermark lebar mode wide kembali",
          dlg._layout_mode == "wide", dlg._layout_mode)
    check("watermark lebar pratinjau di kanan form (berdampingan)",
          dlg._right_frame.winfo_rootx()
          > dlg._left_frame.winfo_rootx(), "")
    dlg.destroy()

    dlg = resize_dialog.ResizeDialog(root, photos[:1], kind="image")
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    dlg.add_files(photos[1:])
    check("resize add_files label 3 file dipilih",
          dlg.info_label.cget("text") == "3 file dipilih.",
          dlg.info_label.cget("text"))
    dlg.destroy()

    dlg = pdf_tools.PdfToImagesDialog(root, [pdf])
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    pdf2 = make_pdf(os.path.join(WORK, "dok2.pdf"))
    pdf3 = make_pdf(os.path.join(WORK, "dok3.pdf"))
    dlg.add_files([pdf2, pdf3])
    check("pdf-to-images add_files label 3 file PDF",
          dlg.info_label.cget("text") == "3 file PDF dipilih.",
          dlg.info_label.cget("text"))
    dlg.destroy()

    dlg = pdf_tools.ImagesToPdfDialog(root, photos[:1])
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    dlg.add_files(photos[1:])
    check("images-to-pdf add_files listbox 3",
          dlg.listbox.size() == 3, "")
    dlg.destroy()

    print("\n== _poll_ipc menggabungkan kiriman ke dialog terbuka ==")
    import convtool as convtool_main
    role, inbox = single_instance.claim("exif", photos[:1])
    check("smoke claim primary", role == "primary", role)
    convtool_main._IPC_INBOX = inbox
    dlg = exif_editor.ExifEditorDialog(root, photos[:1])
    dlg.deiconify()
    dlg.update_idletasks()
    dlg.update()
    convtool_main._ACTIVE["verb"] = "exif"
    convtool_main._ACTIVE["dialog"] = dlg
    inbox.put(("exif", photos[1:]))
    inbox.put(("watermark-klasik", photos[1:]))
    convtool_main._poll_ipc(root)
    dlg.update_idletasks()
    check("poll_ipc gabung kiriman verb sama ke daftar",
          dlg.file_list is not None and dlg.file_list.size() == 3, "")
    check("poll_ipc kiriman verb beda antre pending",
          len(convtool_main._PENDING) == 1
          and convtool_main._PENDING[0][0] == "watermark-klasik",
          str(convtool_main._PENDING))
    convtool_main._ACTIVE["verb"] = None
    convtool_main._ACTIVE["dialog"] = None
    convtool_main._PENDING.clear()
    convtool_main._IPC_INBOX = None
    dlg.destroy()

    print("\n== notif pembaruan (update_check) ==")
    import update_check
    os.environ["CONVTOOL_UPDATE_STATE_DIR"] = os.path.join(
        WORK, "update-state")
    update_check._PENDING = None
    update_check._SHOWN_THIS_SESSION = False
    fake = {"version": (1, 9, 7), "version_text": "1.9.7",
            "tag": "v1.9.7", "notes": "- Perbaikan A",
            "download_url": "http://127.0.0.1:1/ConvTool.exe",
            "size": 1234}
    asked = []
    orig_askyesno = messagebox.askyesno
    orig_perform = update_check.perform_update
    try:
        # Jawab "Nanti": dialog tampil sekali, versi ditandai.
        messagebox.askyesno = lambda *a, **k: (asked.append(1), False)[1]
        update_check._PENDING = dict(fake)
        update_check.poll_and_show(root)
        check("update dialog ditampilkan sekali", len(asked) == 1, "")
        check("update Nanti menandai versi diberitahukan",
              update_check._load_state().get("notified_version")
              == "1.9.7", "")
        update_check._PENDING = dict(fake)
        update_check.poll_and_show(root)
        check("update dialog tidak diulang di sesi yang sama",
              len(asked) == 1, "")
        # Jawab "Perbarui": perform_update dipanggil (di-stub supaya
        # tidak mengunduh / keluar dari aplikasi).
        performed = []
        update_check.perform_update = (
            lambda r, i: performed.append(i) or True)
        messagebox.askyesno = lambda *a, **k: (asked.append(1), True)[1]
        update_check._SHOWN_THIS_SESSION = False
        update_check._PENDING = dict(fake)
        update_check.poll_and_show(root)
        check("update Perbarui memanggil perform_update",
              len(performed) == 1
              and performed[0]["version_text"] == "1.9.7", "")
    finally:
        messagebox.askyesno = orig_askyesno
        update_check.perform_update = orig_perform
        os.environ.pop("CONVTOOL_UPDATE_STATE_DIR", None)

    root.destroy()

    print("\n== launcher: tombol Periksa Pembaruan + label versi ==")
    app = convtool_main.Launcher()
    assert_fits(app, app, "launcher")
    labels = []

    def _collect_labels(widget):
        for child in widget.winfo_children():
            if child.winfo_class() == "TLabel":
                labels.append(child.cget("text"))
            _collect_labels(child)

    _collect_labels(app)
    check("launcher label versi %s" % update_check.APP_VERSION,
          any("Versi %s" % update_check.APP_VERSION in t for t in labels),
          str(labels))
    btns = [b.cget("text") for b in all_buttons(app)]
    check("launcher tombol Periksa Pembaruan ada",
          "Periksa Pembaruan" in btns, str(btns))
    app.destroy()

    print("\n== ScrollableFrame: scroll horizontal bila isi lebar ==")
    # root utama sudah di-destroy sebelum launcher; pakai Tk baru.
    sf_root = tk.Tk()
    sf_root.withdraw()
    sf = ui_common.ScrollableFrame(sf_root)
    sf.pack(fill="both", expand=True)
    ttk.Label(sf.inner, text="X" * 400).pack()
    sf_root.update_idletasks()
    sf_root.update()
    sf.canvas.configure(width=300)
    sf_root.update_idletasks()
    sf_root.update()
    check("scrollable isi lebar tidak dipaksa selebar canvas",
          sf.inner.winfo_reqwidth() > 300,
          str(sf.inner.winfo_reqwidth()))
    check("scrollable scrollregion mencakup isi lebar",
          sf.canvas.bbox("all")[2] > 300,
          str(sf.canvas.bbox("all")))
    sf.canvas.xview_moveto(0.5)
    sf_root.update_idletasks()
    check("scrollable xview bisa bergeser",
          sf.canvas.xview()[0] > 0, str(sf.canvas.xview()))
    sf.destroy()
    sf_root.destroy()

    print("\n== EXIF + Watermark buka langsung maximize ==")
    # v1.9.9 (permintaan Rif 3 Des 2026: "mending buka langsung
    # maximize saja"): dialog meminta state zoomed saat dibuka, jadi
    # di Windows langsung layar penuh (ketiga kolom berdampingan +
    # form terlihat). Di Xvfb tanpa window manager, zoom tidak
    # diterapkan secara visual (state tetap normal) — yang diuji di
    # sini adalah dialog MEMINTA zoomed saat dibuka.
    zoom_root = tk.Tk()
    zoom_root.withdraw()
    calls = []
    orig_state = tk.Toplevel.state
    import update_check as _uc

    def spy_state(self, *a, **k):
        if a:
            calls.append(a[0])
        return orig_state(self, *a, **k)

    tk.Toplevel.state = spy_state
    try:
        dlg = exif_editor.ExifEditorDialog(zoom_root, photos[:1])
        dlg.deiconify()
        dlg.update_idletasks()
        dlg.update()
        check("exif buka meminta maximize",
              "zoomed" in calls, str(calls))
        check("exif judul menampilkan versi",
              _uc.APP_VERSION in dlg.title(), dlg.title())
        # Cadangan v1.9.10: state di Xvfb tetap normal (tanpa WM),
        # jadi _ensure_maximized memasang geometri selayar penuh.
        dlg._ensure_maximized()
        dlg.update_idletasks()
        dlg.update()
        check("exif cadangan maximize memakai geometri selayar",
              dlg.winfo_width() == dlg.winfo_screenwidth()
              and dlg.winfo_height() == dlg.winfo_screenheight() - 48,
              "%dx%d dari %dx%d" % (dlg.winfo_width(),
                                    dlg.winfo_height(),
                                    dlg.winfo_screenwidth(),
                                    dlg.winfo_screenheight()))
        dlg.destroy()
        calls.clear()
        dlg = watermark_dialog.WatermarkDialog(zoom_root, photos[:1],
                                               "klasik")
        dlg.deiconify()
        dlg.update_idletasks()
        dlg.update()
        check("watermark buka meminta maximize",
              "zoomed" in calls, str(calls))
        check("watermark judul menampilkan versi",
              _uc.APP_VERSION in dlg.title(), dlg.title())
        dlg._ensure_maximized()
        dlg.update_idletasks()
        dlg.update()
        check("watermark cadangan maximize memakai geometri selayar",
              dlg.winfo_width() == dlg.winfo_screenwidth()
              and dlg.winfo_height() == dlg.winfo_screenheight() - 48,
              "%dx%d dari %dx%d" % (dlg.winfo_width(),
                                    dlg.winfo_height(),
                                    dlg.winfo_screenwidth(),
                                    dlg.winfo_screenheight()))
        dlg.destroy()
    finally:
        tk.Toplevel.state = orig_state
    zoom_root.destroy()

    print("\n== EXIF + Watermark sempit skala DPI 1.25 (layar Rif) ==")
    # REGRESI v1.9.8 (screenshot Rif 3 Des 2026): jendela 798x730
    # fisik pada skala DPI 1.25 (= 638x584 logis) menampilkan
    # scrollbar horizontal dan pratinjau bergeser ke kanan — tabel
    # tag EXIF (kolom 180+480 = 660 px) memaksa isi selebar 686 px
    # padahal canvas cuma 623 px. Di mode sempit kini tidak boleh
    # ada scroll horizontal sama sekali: kolom tabel mengecil
    # mengikuti canvas dan isi dipas selebar jendela.
    dpi_root = tk.Tk()
    dpi_root.withdraw()
    dpi_root.tk.call("tk", "scaling", 1.25)
    png = os.path.join(WORK, "foto-layar.png")
    Image.new("RGB", (1080, 1920), (40, 120, 200)).save(png, "PNG")
    dlg = exif_editor.ExifEditorDialog(dpi_root, [png])
    dlg.deiconify()
    dlg.geometry("638x584")
    dlg.update_idletasks()
    dlg.update()
    check("exif dpi125 mode narrow",
          dlg._layout_mode == "narrow", dlg._layout_mode)
    check("exif dpi125 tanpa scroll horizontal",
          dlg._body.hbar.get() == (0.0, 1.0),
          str(dlg._body.hbar.get()))
    dlg_right = dlg.winfo_rootx() + dlg.winfo_width()
    tree_right = dlg.tree.winfo_rootx() + dlg.tree.winfo_width()
    check("exif dpi125 tabel tag tidak terpotong di luar jendela",
          tree_right <= dlg_right + 1,
          "tabel %d, jendela %d" % (tree_right, dlg_right))
    prev_right = (dlg.preview_label.winfo_rootx()
                  + dlg.preview_label.winfo_width())
    check("exif dpi125 pratinjau tidak terpotong di luar jendela",
          prev_right <= dlg_right + 1,
          "pratinjau %d, jendela %d" % (prev_right, dlg_right))
    check("exif dpi125 kolom tabel mengecil mengikuti canvas",
          dlg.tree.column("Tag", "width")
          + dlg.tree.column("Nilai", "width") < 660,
          "%d+%d" % (dlg.tree.column("Tag", "width"),
                     dlg.tree.column("Nilai", "width")))
    check("exif dpi125 atas form terlihat tanpa scroll",
          dlg._form_frame.winfo_rooty()
          < dlg.winfo_rooty() + dlg.winfo_height(), "")
    # Geser lebih sempit tanpa ganti mode: kolom tetap dipaskan.
    dlg.geometry("500x584")
    dlg.update_idletasks()
    dlg.update()
    check("exif dpi125 geser sempit tetap tanpa scroll horizontal",
          dlg._body.hbar.get() == (0.0, 1.0),
          str(dlg._body.hbar.get()))
    tree_right = dlg.tree.winfo_rootx() + dlg.tree.winfo_width()
    dlg_right = dlg.winfo_rootx() + dlg.winfo_width()
    check("exif dpi125 geser sempit tabel tetap di dalam jendela",
          tree_right <= dlg_right + 1,
          "tabel %d, jendela %d" % (tree_right, dlg_right))
    # Kembali lebar: mode wide lagi dan tabel mengisi lebar dialog.
    # (Nilai kolom persis 180/480 tidak bisa dibaca balik: ttk
    # Treeview MEREGANGKAN kolomnya mengisi lebar widget, jadi
    # column("Tag", "width") mengembalikan lebar hasil regangan
    # — di 1400 px terbaca 529+830. Yang penting: mode wide dan
    # tabel mengisi dialog tanpa terpotong.)
    dlg.geometry("1400x900")
    dlg.update_idletasks()
    dlg.update()
    check("exif dpi125 kembali lebar mode wide",
          dlg._layout_mode == "wide", dlg._layout_mode)
    check("exif dpi125 kembali lebar tanpa scroll horizontal",
          dlg._body.hbar.get() == (0.0, 1.0),
          str(dlg._body.hbar.get()))
    tree_right = dlg.tree.winfo_rootx() + dlg.tree.winfo_width()
    dlg_right = dlg.winfo_rootx() + dlg.winfo_width()
    check("exif dpi125 kembali lebar tabel di dalam jendela",
          tree_right <= dlg_right + 1,
          "tabel %d, jendela %d" % (tree_right, dlg_right))
    dlg.destroy()
    dlg = watermark_dialog.WatermarkDialog(dpi_root, [png], "klasik")
    dlg.deiconify()
    dlg.geometry("638x584")
    dlg.update_idletasks()
    dlg.update()
    check("watermark dpi125 mode narrow",
          dlg._layout_mode == "narrow", dlg._layout_mode)
    check("watermark dpi125 tanpa scroll horizontal",
          dlg._body.hbar.get() == (0.0, 1.0),
          str(dlg._body.hbar.get()))
    dlg.destroy()
    dpi_root.tk.call("tk", "scaling", 1.0)
    dpi_root.destroy()

    print("\n==================================")
    print("LOLOS: %d   GAGAL: %d" % (PASSES[0], len(FAILURES)))
    if FAILURES:
        print("Yang gagal:", ", ".join(FAILURES))
        return 1
    print("SEMUA UJI GUI LOLOS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
