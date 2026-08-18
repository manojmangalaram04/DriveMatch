# Screenshots

Add real screenshots here as you build out the UI, using these exact filenames so they match the references in the root `README.md`:

| Filename | Page | What to capture |
|---|---|---|
| `01-home.png` | Home Page | Full hero section + "How it works" |
| `02-form.png` | Recommendation Form | The preference form, mid-scroll, showing a few sections filled in |
| `03-results-desktop.png` | Results Page (Desktop) | Top 5 cards with match gauges visible |
| `04-results-mobile.png` | Results Page (Mobile) | Same page at ~390px width, to show responsiveness |
| `05-car-details.png` | Car Details Page | Full spec sheet for one car |

**How to capture (once both servers are running):**
```bash
# Backend
cd backend && python run.py

# Frontend (separate terminal)
cd frontend && npm run dev
```
Then open `http://localhost:5173`, use your browser's device toolbar (F12 → toggle device toolbar) to capture the mobile shot, and save each PNG into this folder with the filenames above.
