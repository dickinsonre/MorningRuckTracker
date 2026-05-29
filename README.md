# MorningRuckTracker

A streamlined Python + Streamlit app for planning and tracking morning rucks (weighted walks), with an emphasis on a motivating, photo-rich dashboard UI and a layout that works well on both desktop and mobile screens.

**Live app:** [replit.com/@robertdickinson/MorningRuckTracker](https://replit.com/@robertdickinson/MorningRuckTracker)

---

## Overview

MorningRuckTracker helps you log ruck sessions (distance, duration, weight) and plan future routes using an interactive map with terrain layers. The app runs as a single Streamlit script, with custom CSS and background images to give it a "morning training" feel.

All state is stored in the Replit workspace (no external database), making it easy to run, fork, and tweak.

---

## Features

- **Ruck logging** — capture date, distance, time, pack weight, and notes for each session (in `app.py`).
- **Derived metrics** — pace and basic workload indicators (distance × weight) computed from inputs.
- **History / summary** — view recent rucks and simple totals to track consistency over time.
- **Route planning map** — interactive map with terrain layers to sketch and visualize routes.
- **Responsive layout** — app presentation adapted for both desktop and mobile screen sizes.
- **Themed UI** — background slideshow with multiple images and overlay styling for text readability (`style.css`, `background*.jpg`, `bg*.jpg`, `*_base64.txt`).

---

## Tech stack

| Layer    | Technology |
|----------|------------|
| Language | Python 3 |
| UI       | Streamlit |
| Styling  | Custom CSS (`style.css`) + background images |
| Config   | `pyproject.toml` + `uv.lock` for dependencies |
| Hosting  | Replit (`.replit` config) |

---

## Repository structure

```text
MorningRuckTracker/
├── app.py                # Main Streamlit application
├── style.css             # Custom styles for layout & backgrounds
├── .replit               # Replit run/deploy configuration
├── .streamlit/           # Streamlit config (server/theme)
├── attached_assets/      # Additional app assets
├── pyproject.toml        # Python project & dependencies
├── uv.lock               # Locked dependency versions
├── background1.jpg       # Background images
├── background2.jpg
├── bg1.jpg
├── bg1_base64.txt        # Base64-encoded versions for inline use
├── bg2.jpg
└── bg2_base64.txt
```

---

## Getting started

### Prerequisites

- Python 3.9+
- `pip` (or `uv` if you prefer lockfile-driven installs)

### Clone the repo

```bash
git clone https://github.com/Robert-Dickinson-NS-Apps/MorningRuckTracker.git
cd MorningRuckTracker
```

### Install dependencies

With pip:

```bash
pip install streamlit
```

Or with uv (recommended, matches `uv.lock`):

```bash
uv sync
```

### Run the app

```bash
streamlit run app.py
```

---

## Usage

1. Open the app in your browser.
2. Enter session details: date, distance, duration, and pack weight.
3. Add optional notes.
4. Save the entry to update stats and history.
5. Use the map view to plan future routes.

---

## Customization

- Replace background images (`background*.jpg`, `bg*.jpg`) with your own.
- Modify `style.css` to adjust typography, colors, and overlay opacity.
- Extend `app.py` for advanced analytics, charts, or CSV export.

---

## About

MorningRuckTracker was created by **Robert Dickinson** as a lightweight, habit-focused tool for consistent morning rucking — and as a playground for experimenting with Streamlit-based fitness dashboards.
