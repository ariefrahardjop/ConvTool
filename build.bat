@echo off
REM ============================================================
REM ConvTool - build ConvTool.exe di PC Windows.
REM Jalankan dari folder source ini (dobel-klik build.bat).
REM Butuh: Python 3.10+ (python.org) + koneksi internet (pip).
REM Hasil: dist\ConvTool.exe
REM ============================================================
setlocal
cd /d %~dp0

REM Cari Python: coba "python" dulu, lalu launcher "py".
set PY=
python --version >nul 2>&1
if not errorlevel 1 set PY=python
if "%PY%"=="" (
  py -3 --version >nul 2>&1
  if not errorlevel 1 set PY=py -3
)
if "%PY%"=="" (
  echo Python tidak ditemukan.
  echo Install dulu dari https://www.python.org/downloads/
  echo Centang "Add python.exe to PATH" saat install.
  echo Lalu jalankan build.bat lagi.
  pause
  exit /b 1
)
echo Python dipakai: %PY%
%PY% --version

echo [1/3] Install dependensi...
%PY% -m pip install --upgrade pip
%PY% -m pip install -r requirements.txt
if errorlevel 1 (
  echo GAGAL install requirements.txt - periksa koneksi internet.
  pause
  exit /b 1
)

REM Uji import PyMuPDF SEBELUM build: bila gagal, exe hasil build
REM pasti gagal juga dengan error yang sama - lebih baik berhenti
REM di sini dengan pesan yang jelas. Penyebab paling umum: DLL
REM MSVCP140.dll tidak ada, alias Visual C++ Redistributable
REM belum terpasang di PC ini.
echo [1b/3] Uji import PyMuPDF...
%PY% -c "import pymupdf; print('PyMuPDF', pymupdf.__version__)" >nul 2>&1
if errorlevel 1 (
  echo.
  echo PyMuPDF TIDAK BISA di-import di Python ini.
  echo Penyebab paling umum: MSVCP140.dll tidak ada - Visual C++
  echo Redistributable belum terpasang.
  echo.
  echo Periksa dulu:  dir C:\Windows\System32\msvcp140.dll
  echo Bila tidak ada, install:
  echo https://aka.ms/vs/17/release/vc_redist.arm64.exe
  echo Untuk Python ARM64 pakai link di atas; untuk Python 64-bit
  echo biasa pakai vc_redist.x64.exe dari halaman yang sama.
  echo Lalu jalankan build.bat lagi.
  echo.
  pause
  exit /b 1
)

echo [2/3] Install PyInstaller...
%PY% -m pip install pyinstaller
if errorlevel 1 (
  echo GAGAL install PyInstaller.
  pause
  exit /b 1
)

echo [3/3] Build exe (onefile, windowed)...
REM Folder assets berisi ikon pill (gps-map-camera-icon.png) -- ikon
REM ini opsional (aplikasi memakai gambar lensa bila ikon tidak ada),
REM tapi PyInstaller gagal bila foldernya tidak ada sama sekali.
REM Repo GitHub tidak membawa folder ini (ikon biner tidak ikut
REM push), jadi buat folder kosong bila belum ada.
if not exist assets mkdir assets
%PY% -m PyInstaller --noconfirm --onefile --windowed --name ConvTool --add-data "assets;assets" convtool.py
if errorlevel 1 (
  echo BUILD GAGAL.
  pause
  exit /b 1
)

echo.
echo ============================================================
echo BUILD SELESAI: dist\ConvTool.exe
echo Langkah berikut: klik kanan install.bat ^> Run as administrator.
echo ============================================================
pause
