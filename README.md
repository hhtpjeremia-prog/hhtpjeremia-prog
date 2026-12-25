# Jeremia Hasiholan Hutapea

Final-year Mathematics undergraduate (Minor in Data Science & AI) at Institut Teknologi Sepuluh Nopember (ITS), Surabaya. I build reproducible data pipelines, computer-vision distillation workflows, and applied tabular ML models.

Open to **Data Science**, **Data Analytics**, **ML Engineering**, and **AI Engineering** internships, full-time roles, and freelance projects.

[Email](mailto:hhtpjeremia@gmail.com) · [LinkedIn](https://www.linkedin.com/in/hhtpjeremia/) · [Hugging Face](https://huggingface.co/datasets/Olannnn/bogor-headlight-overlays) · [Roboflow](https://universe.roboflow.com/hhtpjeremia/anotasi-lampu-kendaraan/dataset/1)

---

## Selected Work

### 1. Nighttime Vehicle Headlight Detection & ATCS CCTV Analysis (`KerjaPraktik`)
Academic Kerja Praktek in partnership with Diskominfo Kabupaten Bogor. Detects non-standard nighttime vehicle headlights (`Standar` vs `TidakStandar`) across 5 ATCS intersections while treating wet-road glare as background to prevent false positives.

- **Data pipeline:** Scraped 67,790 raw frames (25 fps) via HLS/FFmpeg across 5 cameras; applied polygon ROI masking, camera-disjoint splitting, 30-frame temporal gap, dHash + SSIM deduplication, and manual overrides.
- **3-wave HITL curation:** Built a 1,790-frame audited dataset (97.4% redundancy reduction, 16,894 bounding boxes) split strictly by camera: 1,191 train, 345 validation, 254 frozen test frames.
- **Distillation result (254 frozen test frames):** Hybrid feature + response offline Knowledge Distillation (`Grounding DINO-tiny` teacher to `YOLO11n` student) raised `mAP@50` from **0.3646 to 0.4232** (+5.86 pp over baseline) at **69.03 FPS** (17.9x faster than teacher v3 at 3.86 FPS / 0.4518 `mAP@50`).
- **Statistical screening:** ByteTrack tracking across 33,895 strided frames (5,109 valid vehicle tracks) found 25.93% `TidakStandar` share (95% Wilson CI: 24.75% to 27.15%) with significant cross-camera heterogeneity (Chi-square = 44.73, df = 4, p = 4.53e-9). Scoped as early-warning screening from single-night footage, not a legal photometry instrument.

Stack: Python, PyTorch, Ultralytics YOLO11n, Grounding DINO, SAM 2, OpenCV, ByteTrack, Streamlit.

[Source repo](https://github.com/hhtpjeremia-prog/KerjaPraktik) · [Live dashboard](https://kerja-praktik-mvp.streamlit.app/) · [Overlay videos (Hugging Face)](https://huggingface.co/datasets/Olannnn/bogor-headlight-overlays) · [Dataset v1 (Roboflow)](https://universe.roboflow.com/hhtpjeremia/anotasi-lampu-kendaraan/dataset/1)

### 2. G Coffee Shop Analytics & Conversational Dashboard (`Capstone-Tempa`)
Group capstone for Bootcamp Tempa (led by Dicoding, 900 hours, Grade A, Capstone score 98/100) analyzing 2 years of retail transactions across 10 Malaysian outlets. My roles: **Data Engineer** and **Conversational Analyst Developer**.

- **ETL & memory optimization:** Processed 7 source tables covering **14.6M transactions** (29.2M raw line items, 26.9M after deduplication, 2.2M users). Dtype downcasting and categorical encoding reduced the transactions table from **2,915 MB to 669 MB** (77% reduction). Reconciled 2.28M header-detail mismatches and kept 100% of rows using P99 capping.
- **Modeling context:** Contributed to a pipeline running K-Means/RFM segmentation, Apriori basket rules, and 90-day hybrid forecasting (Holt-Winters detrending + XGBoost/RF residual models; avg MAE **35.07** for XGB across 10 branches, XGB best on 6 branches and RF on 4).
- **Dashboard analyst module:** Built the Groq API integration (`llama-3.3-70b-versatile`) inside Streamlit using structured JSON context injection, a system prompt with one-shot `<rekomendasi>` XML formatting, and explicit policy constraints (no invented figures, 25% max discount cap, estimate warning when COGS is unavailable).

Stack: Python, Pandas, PyArrow, Scikit-learn, XGBoost, Statsmodels, Prophet, MLxtend, Groq API, Streamlit.

[Source repo](https://github.com/hhtpjeremia-prog/Capstone-Tempa) · [Live dashboard](https://g-coffee-dashboard.streamlit.app/)

### 3. RAG Knowledge Assistant (`RAG_TiDB`)
Retrieval-Augmented Generation assistant indexing `BAAI/bge-m3` embeddings in TiDB Vector for cosine-similarity retrieval and grounding local Ollama LLM responses over a sample math Q&A knowledge base. All database and host credentials load strictly from environment variables (`.env.example` included).

Stack: Python, Sentence Transformers (`BAAI/bge-m3`), TiDB Vector, MySQL, Ollama.

[Source repo](https://github.com/hhtpjeremia-prog/RAG_TiDB)

---

## Experience, Training & Credentials

| Period | Role / Credential | Key Verified Evidence |
| :--- | :--- | :--- |
| Nov 2026 | **AWS Certified AI Practitioner (AIF-C01)** | Score **1,000/1,000** (ID: `9355ac9346a147c6bf2a8193ca950a86`, valid through Nov 2029) |
| Jul to Sep 2026 | **AI/ML Trainee, AWS AI Academy** (Intermediate Cohort) | Selected **1 of 200** from 20,000+ applicants. Built [ResNet-18 vehicle classifier](https://github.com/hhtpjeremia-prog/Tugas2-KlasifikasiCitra) from scratch (14,632 images, 95.03% test acc with 5x TTA, 94.69% standard, 95.01% macro F1; exported to SavedModel, TFLite, TFJS) and [Indonesian fintech sentiment ensemble](https://github.com/hhtpjeremia-prog/Tugas1-NLP) (92.80% acc, 0.9255 macro F1). |
| Jul to Aug 2026 | **Data Analyst Intern, Diskominfo Kabupaten Bogor** | Collaborated with office teammates on 47,046 KaBogorFest visitor records (IDR 353.9M revenue) and a 285-respondent survey. Built Python automation auditing 1,626 datasets (1,618 CSVs) across 77 OPDs in ~3 days. |
| 2026 | **DSA COMPFEST 18** | Advanced to interview stage (**Top 20 of 1,000+ registered teams**). [Soil organic carbon stacking pipeline](https://github.com/hhtpjeremia-prog/DSA-COMPFEST18) (LightGBM/XGBoost/CatBoost/RF/SVR + RidgeCV, 12.02 leaderboard RMSE, 11.47 CV RMSE). |
| Sep to Nov 2026 | **GCI World 2026** | [Home Credit default risk pipeline](https://github.com/hhtpjeremia-prog/GCI2026) (171,202 train / 61,500 test rows; 10-fold leakage-aware LightGBM/XGBoost/CatBoost ensemble): **0.76727 ROC-AUC** on Omnicampus. |
| Feb to Jul 2026 | **Bootcamp Tempa (Dicoding)** | 900 hours, Grade A (86), Git & GitHub 100/100, Capstone 98/100. Also built [Capital Bikeshare demand dashboard](https://github.com/hhtpjeremia-prog/FinalSubmission-AnalisisData) ([live app](https://submission-tempa.streamlit.app/)). |

---

## Core Technical Stack

- **Data & Scientific Python:** Python, Pandas, NumPy, Polars, PyArrow, SciPy, SQL, Jupyter
- **Machine Learning & Statistics:** Scikit-learn, LightGBM, XGBoost, CatBoost, Statsmodels, Prophet, K-Means/RFM, Apriori, GroupKFold / leakage-aware CV
- **Computer Vision & Applied AI:** PyTorch, Ultralytics YOLO11, Grounding DINO, SAM 2, OpenCV, ByteTrack, ResNet/DenseNet, Groq API, Ollama, `BAAI/bge-m3`
- **Engineering & BI:** Git & GitHub, Streamlit, Plotly, MySQL, AWS basics (EC2, S3, VPC, IAM; Certified AI Practitioner)

---

## Contact

- Email: [hhtpjeremia@gmail.com](mailto:hhtpjeremia@gmail.com)
- LinkedIn: [linkedin.com/in/hhtpjeremia](https://www.linkedin.com/in/hhtpjeremia/)
- Location: Surabaya, Indonesia (open to relocation and remote)
