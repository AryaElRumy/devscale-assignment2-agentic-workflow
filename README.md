# Agentic Workflow - Asisten Persiapan Interview Kerja

Asisten karir yang ramah untuk membantu pelamar kerja mempersiapkan interview dengan melakukan riset perusahaan dan menghasilkan cheat sheet yang komprehensif untuk membantu pelamar memiliki _unfair advantadge_.

## Fitur Utama

- 🔍 Ekstraksi informasi dari website perusahaan
- 📰 Pencarian berita terbaru tentang perusahaan
- 📋 Pembuatan cheat sheet komprehensif untuk persiapan interview

## Requirements

- Python >= 3.11
- API key OpenAI
- API key Tavily

## Instalasi

### Opsi 1: Menggunakan script setup

1. Clone repository:
```bash
git clone https://github.com/username-anda/agentic-workflow.git
cd agentic-workflow
```

2. Jalankan setup script
```bash
# Untuk Windows
.\setup.bat

# Untuk macOS/Linux
./setup.sh
```

### Opsi 2: Instalasi manual

1. Clone repository:
```bash
git clone https://github.com/username-anda/agentic-workflow.git
cd agentic-workflow
```

2. Install uv (jika belum terinstall):
```bash
pip install uv
```

3. Install dependencies:
```bash
uv sync
```

4. Buat file `.env` dengan API keys:
OPENAI_API_KEY=api_key_openai
TAVILY_API_KEY=api_key_tavily

## Cara Penggunaan

1. Jalankan aplikasi:
```bash
uv run main.py
```

2. Masukkan URL website perusahaan yang akan Anda lamar ketika diminta, contoh: "https://devscale.id/", "https://www.grab.com/id/", atau "https://www.ravelware.co/"

3. Tunggu asisten melakukan riset dan menghasilkan cheat sheet untuk persiapan interview Anda

4. Cheat sheet akan disimpan dalam file .md

