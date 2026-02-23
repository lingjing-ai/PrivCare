# PrivCare:At Home Private Health Self-Check Advisor

### 1. Goal and Positioning
This project targets privacy-sensitive skin and STD-related scenarios and provides on-device medical image assistance. It leverages locally deployable MedGemma models to generate risk assessment and professional guidance without sending images to the cloud.

### 2. Key Capabilities
- Fully local processing, no data leaves the device
- Medical image understanding with risk level and advice
- Works on desktop and mobile browsers
- Simple UX: upload an image and get results

### 3. Project Structure
```
selfcheck_consultant/
├── main.py                 # FastAPI entrypoint
├── llm_manager.py          # LLM loading and inference (OOP)
├── frontend/               # Static frontend assets
│   ├── index.html
│   ├── style.css
│   └── script.js
├── run.sh                  # One-click launcher
├── pyproject.toml          # Dependencies and Python requirement
├── .python-version         # Python version
└── dataset/                # Dataset tools
```

### 4. Core Modules
- Backend: `main.py` serves `/upload` and static frontend
- Model manager: `llm_manager.py` handles model loading and inference
- Frontend: `frontend/` for upload and result display

Sample response:
```
{
  "message": "Upload successful",
  "std_risk_level": "A: high risk STD",
  "professional_advice": "..."
}
```

### 5. Run
```
bash run.sh
```
The script checks Python/UV, creates a virtual environment, installs dependencies, and starts the service.

### 6. Model Strategy
- Fine-tuned classifier: STD risk level (A/B/C)
- MedGemma 1.5 4B: professional advice generation

### 7. Fine-Tuning Documentation
The fine-tuning workflow, parameters, and evaluation details are documented in:
- `fine-tune/PrivCare_At_Home_Private_Health_Self_Check_Advisor.ipynb`

### 8. UI Screenshots
<table align="center">
  <tr>
    <td align="center"><img src="screenshots/screenshot-1.png" alt="Home" width="18%" /><br>Home</td>
    <td align="center"><img src="screenshots/screenshot-2.png" alt="Upload" width="18%" /><br>Upload</td>
    <td align="center"><img src="screenshots/screenshot-3.png" alt="Analysis" width="18%" /><br>Analysis</td>
    <td align="center"><img src="screenshots/screenshot-4.png" alt="Result" width="18%" /><br>Result</td>
    <td align="center"><img src="screenshots/screenshot-5.png" alt="Result Detail" width="18%" /><br>Result Detail</td>
  </tr>
</table>
