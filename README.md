MorningRuckTracker
A streamlined Python + Streamlit app for planning and tracking morning rucks (weighted walks), with an emphasis on a motivating, photo‑rich dashboard UI and a layout that works well on both desktop and mobile screens.

🔗 Live app: replit.com/@robertdickinson/MorningRuckTracker

Overview
MorningRuckTracker helps you log ruck sessions (distance, duration, weight) and plan future routes using an interactive map with terrain layers. The app runs as a single Streamlit script, with custom CSS and background images to give it a “morning training” feel.

All state is stored in the Replit workspace (no external database), making it easy to run, fork, and tweak.

Features
Ruck logging: capture date, distance, time, pack weight, and notes for each session (in app.py).

Derived metrics: pace and basic workload indicators (distance × weight) computed from inputs.

History / summary: view recent rucks and simple totals to track consistency over time.

Route planning map: interactive map with terrain layers to sketch and visualize routes (configured via pyproject.toml / uv.lock dependencies).

Responsive layout: app presentation adapted for both desktop and mobile screen sizes.

Themed UI: background slideshow with multiple images and overlay styling for text readability (style.css, background*.jpg, bg*.jpg, and *_base64.txt).

Tech stack
Layer	Technology
Language	Python 3
UI	Streamlit
Styling	Custom CSS (style.css) + background images
Config	pyproject.toml + uv.lock for dependencies
Hosting	Replit (.replit config)

Repository structure
text
MorningRuckTracker/
├── app.py            # Main Streamlit application
├── style.css         # Custom styles for layout & backgrounds
├── .replit           # Replit run/deploy configuration
├── .streamlit/       # Streamlit config (server/theme)
├── attached_assets/  # Additional app assets
├── pyproject.toml    # Python project & dependencies
├── uv.lock           # Locked dependency versions
├── background1.jpg   # Background images
├── background2.jpg
├── bg1.jpg
├── bg1_base64.txt    # Base64-encoded versions for inline use
├── bg2.jpg
└── bg2_base64.txt
Getting started
Prerequisites
Python 3.9+

pip (or uv if you prefer lockfile‑driven installs)

Clone the repo
bash
git clone https://github.com/dickinsonre/MorningRuckTracker.git
cd MorningRuckTracker
Install dependencies
If you’re using pip, install the necessary libraries listed in pyproject.toml (at minimum, Streamlit and any mapping libraries you configured):

bash
pip install streamlit
# plus any additional packages you use in app.py
If you’re using uv, you can sync directly from pyproject.toml / uv.lock.

Run the app
bash
streamlit run app.py
Then open the local URL shown in the terminal (typically http://localhost:8501).


Usage
Open the app (locally or via the Replit URL).

Enter the date, distance, duration, and ruck weight for your session.

Optionally add notes about route, weather, or how the ruck felt.

Save the entry to update your history and summary stats.

Use the map view to explore terrain and plan your next route.


Customization
Replace the included background images (background*.jpg, bg*.jpg) with your own photos.

Adjust typography, colors, and overlay behavior in style.css to fit your preferred aesthetic.

Extend app.py with additional analytics such as weekly/monthly totals, CSV export, or goal tracking.

About
MorningRuckTracker was created by Robert Dickinson as a lightweight, habit‑focused tool for consistent morning rucking and as a playground for experimenting with Streamlit‑based fitness dashboards.

Would you like me to also add a short “Rucking basics” section (weight/distance starting points, simple work score = weight × distance) to make the README a bit more instructive for non‑ruckers?


dickinsonre/MorningRuckTracker: Repository for
