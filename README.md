# gemini-3.8-flash-skills

Skill dan system prompt "pola pikir agen teliti" agar model cepat seperti **Gemini 3.8 Flash** bekerja lebih disiplin: pahami → rencanakan → kerjakan → verifikasi → jawab singkat dan jujur.

*A "careful agent" thinking-pattern skill and system prompt that makes fast models like **Gemini 3.8 Flash** work with more discipline: understand → plan → act → verify → answer briefly and honestly.*

[Bahasa Indonesia](#bahasa-indonesia) · [English](#english)

```
skills/
  pola-pikir/SKILL.md          # skill (Bahasa Indonesia)
  thinking-pattern/SKILL.md    # skill (English)
prompts/
  system-prompt.id.md          # system prompt untuk chat/API
  system-prompt.en.md
scripts/install.ps1, install.sh
benchmark/                     # tugas berjebakan + grader otomatis
```

---

## Bahasa Indonesia

### Pasang cepat

```powershell
git clone https://github.com/Rasyihan321/gemini-3.8-flash-skills.git
cd gemini-3.8-flash-skills
.\scripts\install.ps1                     # GitHub Copilot, kedua bahasa
.\scripts\install.ps1 -Target all -Lang id
```

```bash
./scripts/install.sh               # copilot, both
./scripts/install.sh all id        # copilot + claude + gemini, Indonesia
```

| `-Target` | Tujuan instalasi |
|---|---|
| `copilot` | `~/.copilot/skills/` (GitHub Copilot CLI/app) |
| `claude` | `~/.claude/skills/` (Claude Code) |
| `gemini` | Menambahkan system prompt ke `~/.gemini/GEMINI.md` (Gemini CLI). Aman dijalankan ulang. |
| `all` | Semua di atas |

### Cara pakai

**1. GitHub Copilot / Claude Code (skill)**
Setelah instalasi, mulai sesi baru lalu pilih model Gemini 3.8 Flash. Panggil:
```
/pola-pikir perbaiki bug login di src/auth.ts
```
atau cukup tulis "kerjakan dengan teliti". Agen akan memuat skill secara otomatis bila relevan.

**2. Gemini CLI**
Jalankan `install` dengan target `gemini`, atau salin isi `prompts/system-prompt.id.md` ke `GEMINI.md` di root proyek Anda.

**3. Google AI Studio**
Salin isi `prompts/system-prompt.id.md` ke kolom **System instructions**.

**4. Gemini API (Python)**
```python
from google import genai
from google.genai import types

client = genai.Client()  # memakai GEMINI_API_KEY
prompt = open("prompts/system-prompt.id.md", encoding="utf-8").read()
resp = client.models.generate_content(
    model="gemini-3.8-flash",  # ganti dengan ID model yang tersedia di akun Anda
    config=types.GenerateContentConfig(system_instruction=prompt),
    contents="Kenapa script saya error KeyError: 'name'?",
)
print(resp.text)
```

**5. Model/aplikasi lain**
Isi `prompts/` adalah teks biasa: tempel sebagai system prompt / custom instructions di ChatGPT, Cursor, Continue, dll.

### Benchmark
Lihat [`benchmark/README.md`](benchmark/README.md). Tugas berisi jebakan nyata (penyebab yang salah ditunjuk user, pemanggilan dinamis, pembulatan half-up, format dokumen) dan dinilai otomatis.

---

## English

### Quick install

```powershell
git clone https://github.com/Rasyihan321/gemini-3.8-flash-skills.git
cd gemini-3.8-flash-skills
.\scripts\install.ps1 -Lang en            # GitHub Copilot
.\scripts\install.ps1 -Target all -Lang en
```

```bash
./scripts/install.sh copilot en
./scripts/install.sh all en
```

Targets: `copilot` → `~/.copilot/skills/`, `claude` → `~/.claude/skills/`, `gemini` → appends the prompt to `~/.gemini/GEMINI.md` (idempotent), `all` → everything.

### Usage

- **GitHub Copilot / Claude Code:** start a new session, select Gemini 3.8 Flash, then run `/thinking-pattern <your task>` or just say "work carefully".
- **Gemini CLI:** install with target `gemini`, or copy `prompts/system-prompt.en.md` into your project's `GEMINI.md`.
- **Google AI Studio:** paste `prompts/system-prompt.en.md` into **System instructions**.
- **Gemini API:** pass the file contents as `system_instruction` (see the Python example above; replace the model ID with one available to you).
- **Anything else:** the prompts are plain text; use them as a system prompt / custom instructions.

### Benchmark
See [`benchmark/README.md`](benchmark/README.md): trap-laden tasks with automatic graders. Honest result: Gemini 3.8 Flash already passes these without the skill; the skill mainly adds discipline. Harder tasks are welcome via PR.

---

## Lisensi / License

- Kode (`scripts/`, `benchmark/`): **MIT OR Apache-2.0**, pilih salah satu / at your option. Lihat [`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-APACHE`](LICENSE-APACHE).
- Teks skill & prompt (`skills/`, `prompts/`, dokumentasi): **CC BY 4.0**. Lihat [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).
