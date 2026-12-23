<p align="center">
  <img src=".github/banner.png" alt="Banner"/>
</p>

# 🎛️ Prompt Studio Neo

<div align="center">

[![Forge Neo](https://img.shields.io/badge/Forge-Neo-blue)](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)
[![reForge](https://img.shields.io/badge/reForge-Gradio_6-blue)](https://github.com/Panchovix/stable-diffusion-webui-reForge)
[![Gradio](https://img.shields.io/badge/Gradio-4.39+_%7C_6-orange)](https://gradio.app/)
[![Version](https://img.shields.io/badge/Version-0.4.2-brightgreen)](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/eduardoabreu81/sd-webui-prompt-studio-neo?style=flat-square)](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/stargazers)
[![Wiki](https://img.shields.io/badge/📖-Wiki-blueviolet)](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki)

> **Extension for [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) and [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge)** · **[📖 Full documentation on the Wiki](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki)**

</div>

**The all-in-one prompt workstation for Forge Neo and reForge** — an interactive tag-chip prompt editor with translation, history, favorites, and quality presets, plus Danbooru/e621 tag autocompletion with LoRA trigger word injection. Two battle-tested extensions, one install.

> [!Important]
> **This is a unified fork.** Prompt Studio Neo merges two projects into a single extension:
> the prompt editor created by [Physton](https://github.com/Physton) in [sd-webui-prompt-all-in-one](https://github.com/Physton/sd-webui-prompt-all-in-one), and the tag autocompletion created by [DominikDoom](https://github.com/DominikDoom) in [a1111-sd-webui-tagcomplete](https://github.com/DominikDoom/a1111-sd-webui-tagcomplete). It is maintained for Forge Neo and reForge. If you run neither, **please use the original extensions instead**.

---

## 📋 Table of Contents

- [What's New](#-whats-new)
- [Features](#-features)
  - [Prompt Editing](#️-prompt-editing)
  - [Tag Autocompletion](#️-tag-autocompletion)
  - [Live Tag Colorizer](#-live-tag-colorizer-)
  - [Quality Presets](#-quality-presets-)
- [Demo](#-demo)
- [Installation](#-installation)
- [Language Support](#-language-support)
- [Translation APIs](#-translation-apis)
- [Tag Lists](#-tag-lists)
- [Credits](#-credits)

---

## 🆕 What's New

### v0.4.2 - Numbers Stay as You Typed Them

- **Prompt scheduling keeps your numbers** - `[cat:dog:5]` no longer turns into `[cat:dog:5.0]`. The WebUI reads `5` as step 5 but `5.0` as 500% of the steps, so the swap never happened. A number in a tag now only changes when you change it in the panel ([#2](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/issues/2), thanks to [@blazah99](https://github.com/blazah99))
- **A LoRA set to 0 stays at 0** - lowering a LoRA to 0 in the panel used to remove the number, and a LoRA without a number loads at full strength
- **LoRA weights with extra parameters** - for tags such as `<lora:name:0.8:lbw=FACE>`, the panel showed weight 1, and changing it added a second number at the end. It now reads and changes the right one
- **The last words you type always become tags** - clicking outside the prompt while the autocomplete list was open could leave them out of the panel until your next edit

### v0.4.1 - LoRA Popup Stays Clear of the Tag

- **The LoRA info popup no longer covers the tag** - with a LoRA that has many trigger words, the popup could open right on top of its tag or of the toolbar above it (weight, brackets, delete), so the tag could not be edited or deleted. It now keeps clear of both: it opens below the tag, or above when it only fits there, and when it fits on neither side it takes the larger one and the trigger words scroll inside the popup

### v0.4.0 - Video Previews and LoRA Manager Metadata

- **Video previews on the cards** - LoRAs with an `.mp4` or `.webm` preview (Forge Neo accepts them) now show a still frame from the middle of the video on the Extra Networks cards of the tag panel, and the info popup plays the video. Before, these cards fell back to the Civitai image or the placeholder. Thanks to [@jobobby04](https://github.com/jobobby04), whose frame extraction for Prompt All-in-One Neo this is based on
- **ComfyUI LoRA Manager metadata** - Prompt Studio reads the `.metadata.json` files that [ComfyUI LoRA Manager](https://github.com/willmiao/ComfyUI-Lora-Manager) saves next to your models, without changing them. The info popup shows the model name and description you set there, and its base model and trigger words also reach trigger word insertion and the quality presets. Civitai Browser Neo metadata still comes first, and `.civitai.info` fills what is missing. Requested by [@jobobby04](https://github.com/jobobby04) in [Prompt All-in-One Neo #14](https://github.com/eduardoabreu81/sd-webui-prompt-all-in-one-neo/issues/14)

Full version history: [Changelog](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Changelog) on the wiki.

---

## 🎯 Features

> ⭐ = added in the Neo forks or in Prompt Studio Neo · everything else is original work by [Physton](https://github.com/Physton) and [DominikDoom](https://github.com/DominikDoom)

### ✏️ Prompt Editing
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Prompt-Editing)*

- **Intuitive tag interface** — displays prompt tokens as individual styled chips with bilingual (source ↔ translated) comparison
- **Drag to reorder** — rearrange tags by dragging without retyping
- **One-click weight adjustment** — increase or decrease tag weight with `(` `)` brackets; configurable step size
- **Numbers stay as you typed them** — prompt scheduling such as `[cat:dog:5]` is never rewritten ⭐
- **NovelAI symbol mode** — switch between `()` and `{}` weight notation
- **Disable/enable tags** without deleting them
- **One-click delete** per tag or via batch box-select
- **BREAK / AND visual separator** — attention boundaries render as full-width dividers, with a Prompt Format toggle ⭐
- **Suggested tag groups** — one-click keyword addition from curated category tabs (Person, Apparel, Scene, Camera, …)

### 🔤 Translation
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Translation)*

- **Auto-translate** — translates prompt/negative prompt automatically as you type
- **Batch translation** — translate all tags at once with one click
- **Dozens of translation services** — Google, Baidu, DeepL, Microsoft, OpenAI, Alibaba, Tencent, Yandex, and many more
- **API key optional** — most free services work without registration
- **Offline translation** — mBART-50 model supported for air-gapped environments
- **Translation history** — per-tag translated value stored and shown inline

### 🗂️ History & Favorites
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-History-Favorites)*

- **Automatic history** — every prompt change is recorded
- **Favorites** — bookmark individual tags or entire prompts; one-click restore
- **Batch favorite** — box-select multiple tags and favorite them all at once
- **Export / Import favorites** — move your favorites between installs as a single JSON file ⭐

### 🏷️ Tag Autocompletion
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Tag-Autocompletion)*

- **Instant suggestions** as you type, sourced from Danbooru, Gelbooru, e621, or merged lists
- **Indexed search** — built-in prefix index for near-instant filtering on large tag lists ⭐
- **Keyboard navigation** — arrow keys, Tab, Enter, Escape, all configurable
- **Tag color coding** by category, with post count for relevance
- **Artist completion via `@`** — type `@` for artist-only suggestions, keeping the `@` on insertion for Anima's `@artist` syntax (off by default) ⭐
- **Alias and translation search** — find tags by their alternate names or translated terms
- **Frequency sorting** — remembers your most-used tags and promotes them to the top ⭐
- **Multi-word tag search** — type any word of a multi-word tag (e.g. `towards` → `walking_towards_viewer`) ⭐
- **Smooth on mobile** — typing and deleting stay responsive on phones and tablets ⭐
- **Status indicator** — toolbar dot shows loading (orange), ready (green), error (red), or disabled (gray) ⭐
- **Wildcards** — `__` autocomplete with nested folders and YAML (UMI) support
- **Chants** — prompt preset completion for longer phrase templates (`<c:`)

### 🌈 Live Tag Colorizer ⭐ *(Stage 1)*
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Live-Tag-Colorizer)*

Colorizes the native Forge Neo prompt/negative-prompt textareas by tag type, live as you type — a read-only overlay rendered behind a transparent textarea, so copy/paste, undo, and native Gradio behavior are never affected.

- **Data-driven, nothing hardcoded** — reuses TAC's own Danbooru type colors (`tac_colormap`) and embedding color for regular tags, plus PAIO's `group_tags` colors for tags in a curated group, served read-only from `/prompt-studio-neo/paio-colors`
- **Dedicated colors for extra networks and wildcards** — `<lora:…>` / `<lyco:…>` / `<hypernet:…>` tokens use TAC's LoRA color; `__wildcard__` tokens use their own configurable color pair
- **`@artist` recognized** (Anima convention) — togglable independently in Settings
- **Theme-aware** — every color is a `[darkThemeColor, lightThemeColor]` pair, picked automatically from page background luminance
- **Instant, no typing delay** — coloring updates on every keystroke, with a lightweight watchdog that resyncs after paste, undo, or non-typed value changes (e.g. PAIO rewriting the textarea)
- **Covers the four core prompt boxes** — txt2img/img2img prompt and negative prompt
- **Off by default** — enable **Live Tag Colorizer** in **Settings → Prompt Studio Neo**; a restart or UI reload is required after enabling

### ➕ Extra Networks
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Extra-Networks)*

- **LoRA / LyCORIS / Textual Inversion detection** — recognized chips highlighted with distinct colors, existence check, metadata popup with preview and trained keywords
- **Video previews** - `.mp4` and `.webm` previews (Forge Neo) show a still frame on the cards and play in the popup ⭐
- **ComfyUI LoRA Manager metadata** - reads the `.metadata.json` files next to your models for the model name, base model, trigger words and description ⭐
- **LoRA and LyCORIS autocomplete** triggered by `<`, embeddings by `<e:`, with thumbnail previews
- **Correct alias insertion** — uses the identifier Forge Neo expects, so tokens never blink ⭐
- **Trigger word injection** on LoRA selection — reuses optional Browser Neo or ComfyUI LoRA Manager metadata or Prompt Studio's own SHA-256 cache, with configurable insertion position; model sidecars are never modified ⭐

### 🤖 ChatGPT Integration
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-ChatGPT-Integration)*

- **Generate prompts with ChatGPT** — describe your scene in plain language and get a prompt back
- **Configurable model and API key** — works with any OpenAI-compatible endpoint

### 🎯 Quality Presets ⭐
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Quality-Presets)*

- **Templates** — built-in quality tag sets per model family (Pony, NoobAI, Illustrious, SDXL, SD 1.5, Flux.1, **Anima**); each family independently toggleable; editable positive + negative overrides per family
- **Checkpoint scanner** — identify any installed checkpoint's model family by querying CivitAI with its SHA-256 hash; results cached locally; filename-token fallback for models CivitAI doesn't know
- **📌 Pin tags** — pin suggested positive/negative tags to an exact checkpoint, for any model family; pinned presets take priority over all detection
- **Custom presets** — define your own quality tags matched by filename substring; mark as **auto-insert** to have them injected whenever you switch to a matching model
- **Auto-inject on model switch** — when a checkpoint change is detected mid-session and auto-insert is enabled, quality tags are prepended automatically
- **Insert scaffold (Anima)** — replace the prompt with the structured key-value skeleton recommended for Anima's Qwen text encoder
- **CivitAI API key** stored in **Forge Settings → Prompt Studio Neo** (not in browser storage)

### ⚙️ Format & Settings
*[Full details on the Wiki →](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Feature-Format-Settings)*

- **Prompt format options** — comma spacing, trailing comma removal, LoRA separator behavior, newline handling
- **Blacklist** — tags that are automatically filtered out
- **Hotkeys** — configurable keyboard shortcuts per action
- **Custom themes** — override CSS via built-in extension system
- **Token counter** — live token count and max-length indicator using Forge Neo's native API ⭐
- **Single settings section** — everything under **Settings → Prompt Studio Neo** ⭐

---

## 🎬 Demo

GIFs of the editor in action (language switching, translation, weight adjustment, favorites, ChatGPT integration, and more) are on the **[Demo wiki page](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/wiki/Demo)**.

---

## 📦 Installation

### For Forge Neo and reForge

1. Open Forge Neo or reForge
2. Navigate to **Extensions** → **Install from URL**
3. Paste: `https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo`
4. Click **Install** and reload WebUI

> [!Warning]
> **Already using the separate extensions?** Uninstall `sd-webui-prompt-all-in-one-neo` and `sd-webui-tagcomplete-neo` first — Prompt Studio Neo replaces both, and running them together will duplicate functionality. Your saved settings, favorites, and history are preserved (the option keys and storage paths are unchanged).

### Requirements

- ✅ [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)
- ✅ [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) (Gradio 6)
- ✅ Python 3.10+

> [!Warning]
> **Not using Forge Neo or reForge?** Use the original extensions ([prompt-all-in-one](https://github.com/Physton/sd-webui-prompt-all-in-one) · [tagcomplete](https://github.com/DominikDoom/a1111-sd-webui-tagcomplete)) instead. This extension will not work correctly on Automatic1111 or Forge Classic.

---

## 🌐 Language Support

The UI itself is available in 12 languages:

<details>
<summary>UI Supported languages</summary>

`简体中文` `繁體中文` `English` `Русский` `日本語` `한국어` `Français` `Deutsch` `Español` `Português` `Italiano` `العربية`

</details>

Translation supports 100+ languages:

<details>
<summary>Translation Supported languages</summary>

`简体中文 (中国)` `繁體中文 (中國香港)` `繁体中文 (中國台灣)` `English (US)` `Afrikaans (South Africa)` `Shqip (Shqipëria)` `አማርኛ (ኢትዮጵያ)` `العربية (السعودية)` `Հայերեն (Հայաստան)` `অসমীয়া (ভাৰত)` `Azərbaycan dili (Latın, Azərbaycan)` `বাংলা (বাংলাদেশ)` `Башҡорт (Россия)` `Euskara (Espainia)` `Bosanski (Latinski, Bosna i Hercegovina)` `Български (България)` `Català (Espanya)` `Hrvatski (Hrvatska)` `Čeština (Česká republika)` `Dansk (Danmark)` `Nederlands (Nederland)` `Eesti (Eesti)` `Filipino (Pilipinas)` `Suomi (Suomi)` `Français (France)` `Français (Canada)` `Galego (España)` `ქართული (საქართველო)` `Deutsch (Deutschland)` `Ελληνικά (Ελλάδα)` `ગુજરાતી (ભારત)` `עברית (ישראל)` `हिन्दी (भारत)` `Magyar (Magyarország)` `Bahasa Indonesia (Indonesia)` `Gaeilge (Éire)` `Italiano (Italia)` `日本語 (日本)` `ಕನ್ನಡ (ಭಾರತ)` `Қазақ (Қазақстан)` `ភាសាខ្មែរ (កម្ពុជា)` `한국어 (대한민국)` `Кыргызча (Кыргызстан)` `ລາວ (ລາວ)` `Latviešu (Latvija)` `Lietuvių (Lietuva)` `Македонски (Северна Македонија)` `Bahasa Melayu (Latin, Malaysia)` `മലയാളം (ഇന്ത്യ)` `Malti (Malta)` `Māori (Aotearoa)` `मराठी (भारत)` `Монгол (Кирилл, Монгол улс)` `မြန်မာ (မြန်မာ)` `नेपाली (नेपाल)` `Norsk bokmål (Norge)` `فارسی (ایران)` `Polski (Polska)` `Português (Brasil)` `Português (Portugal)` `Română (România)` `Русский (Россия)` `Српски (ћирилица, Србија)` `Slovenčina (Slovensko)` `Slovenščina (Slovenija)` `Soomaali (Soomaaliya)` `Español (España)` `Kiswahili (Kenya)` `Svenska (Sverige)` `தமிழ் (இந்தியா)` `తెలుగు (భారత)` `ไทย (ไทย)` `Türkçe (Türkiye)` `Українська (Україна)` `اردو (پاکستان)` `O'zbekcha (Lotin, O'zbekiston)` `Tiếng Việt (Việt Nam)` `Cymraeg (Y Deyrnas Unedig)` `isiZulu (iNingizimu Afrika)` and more…

</details>

---

## 🌐 Translation APIs

### No API Key Required

Free to use, but may be rate-limited or unstable. If translation fails, switch to another service.

### API Key Required

Most have a free tier — register and obtain a key:

| Service | Free Tier |
|---|---|
| DeepL | ✅ |
| Microsoft Translator | ✅ |
| OpenAI | ❌ |
| Baidu | ✅ |
| Alibaba | ✅ |
| Tencent | ✅ |
| Yandex | ✅ |
| Caiyun | ✅ |
| Niutrans | ✅ |
| iFlytek | ✅ |
| Volcengine | ✅ |
| Amazon Translate | ✅ |

### Offline

- **mBART-50** — downloads a local model on first use (~1.5 GB); works without internet access after download

---

## 🗂️ Tag Lists

| File | Source | Best for |
|---|---|---|
| `danbooru.csv` | Danbooru top-100k | Anime models (SD 1.5, SDXL, Anima) |
| `danbooru_2025.csv` | Danbooru updated 2025 | Anime models (SD 1.5, SDXL, Anima) |
| `e621.csv` | e621 top-100k | Furry / anthro models |
| `e621_sfw.csv` | e621 SFW subset | Furry / anthro models (safe) |
| `danbooru_e621_merged.csv` | Merged + unified categories | Pony, NoobAI, Illustrious |
| `derpibooru.csv` | Derpibooru tags | MLP / cartoon models |
| `gelbooru.csv` | Gelbooru tags + aliases | Anima (its model card recommends Gelbooru tag spellings) |
| `extra-quality-tags.csv` | Curated set | Quality booster tags |
| `EnglishDictionary.csv` | English dictionary | Photorealistic / non-booru models |
| `demo-chants.json` | Demo presets | Prompt templates |
| `noob_characters-chants.json` | NoobAI character presets | Character-based prompts |

To switch lists, change **Tag filename** in **Settings → Prompt Studio Neo**.

`gelbooru.csv` is generated by [`tools/build_gelbooru_tags.py`](tools/build_gelbooru_tags.py) — run it to rebuild from the current upstream snapshots. See [Tag data sources](#tag-data-sources) for provenance.

---

## 📄 Credits

### Original Projects — all core functionality

> This extension would not exist without the extensive work of its upstream authors. Every core feature was originally designed, built, and maintained by them. Please consider giving a ⭐ to the original repositories.

- **[sd-webui-prompt-all-in-one](https://github.com/Physton/sd-webui-prompt-all-in-one)** by **[Physton](https://github.com/Physton)** — tag-chip prompt interface, translation with 100+ languages, history, favorites, ChatGPT integration, extra-networks detection, custom themes, multilingual UI
- **[a1111-sd-webui-tagcomplete](https://github.com/DominikDoom/a1111-sd-webui-tagcomplete)** by **[DominikDoom](https://github.com/DominikDoom)** — tag autocompletion engine, booru tag data, wildcards, chants, extra-networks completion, model keyword support

### Prompt Studio Neo — unified Forge Neo fork

**[sd-webui-prompt-studio-neo](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo)** by **[Eduardo Abreu](https://github.com/eduardoabreu81)**

- Unified extension with shared infrastructure and a single settings section
- Full Forge Neo compatibility for both engines
- Quality Presets with CivitAI detection, Anima template, filename family detection, per-checkpoint pinned tags, and Anima scaffold
- Performance, mobile, and UX fixes across both engines (see module changelogs)

### Tag data sources

- **[dbr-e621-lists-archive](https://github.com/DraconicDragon/dbr-e621-lists-archive)** and **[Gelbooru-Tags-Full](https://huggingface.co/datasets/DraconicDragon/Gelbooru-Tags-Full_2026-06-11)** by **[DraconicDragon](https://github.com/DraconicDragon)** — Danbooru, e621 and Gelbooru tag snapshots (Unlicense / Apache-2.0)
- **[deepghs/site_tags](https://huggingface.co/datasets/deepghs/site_tags)** — Gelbooru tag aliases, licensed **[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)**

### Special Thanks

- **[Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)** by [Haoming02](https://github.com/Haoming02)
- All contributors who reported and diagnosed upstream issues

---

## 📜 License

MIT License — see the [LICENSE](LICENSE) file for details. The license preserves the original copyright notices of both upstream projects.

---

<div align="center">

Made with ❤️ for the Stable Diffusion community

**[Report Bug](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/issues)** • **[Request Feature](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/issues)** • **[Discussions](https://github.com/eduardoabreu81/sd-webui-prompt-studio-neo/discussions)** • **[☕ Ko-fi](https://ko-fi.com/eduardoabreu81)**

Original extensions by **[Physton](https://github.com/Physton/sd-webui-prompt-all-in-one)** and **[DominikDoom](https://github.com/DominikDoom/a1111-sd-webui-tagcomplete)** — please ⭐ the original repos if you find this useful.

<sub>More Forge Neo extensions at <a href="https://eduardoabreu81.github.io/">eduardoabreu81.github.io</a></sub>

</div>
