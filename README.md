<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Jeremia Hasiholan Hutapea, Data Science, ML Engineering & Computer Vision" src="assets/header-light.svg" width="880" height="168">
</picture>

Final-year Mathematics undergraduate (Minor in Data Science & AI) at Institut Teknologi Sepuluh Nopember (ITS). I build reproducible ETL pipelines, computer-vision distillation workflows, and tabular ML models. Open to internships, full-time roles, and freelance work in Data Science, ML, and AI Engineering.

Previously Data Analyst Intern at **Diskominfo Kabupaten Bogor** (Jul to Aug 2026): collaborated with office teammates on 47,046 KaBogorFest visitor records and a 285-respondent survey, and built Python automation auditing 1,626 datasets across 77 OPDs in ~3 days.

[Email](mailto:hhtpjeremia@gmail.com) · [LinkedIn](https://www.linkedin.com/in/hhtpjeremia/) · [Hugging Face](https://huggingface.co/datasets/Olannnn/bogor-headlight-overlays) · [Roboflow](https://universe.roboflow.com/hhtpjeremia/anotasi-lampu-kendaraan/dataset/1) · [CCTV App](https://kerja-praktik-mvp.streamlit.app/) · [G Coffee App](https://g-coffee-dashboard.streamlit.app/)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/metrics-light.svg">
  <img alt="Verified highlights: 14.6M transactions ETL, 95.03% ResNet-18 test accuracy, 0.76727 ROC-AUC on GCI 2026, 12.02 RMSE on COMPFEST 18" src="assets/metrics-light.svg" width="880" height="108">
</picture>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/benchmark-light.svg">
  <img alt="KerjaPraktik Knowledge Distillation benchmark on 254 frozen test frames: Hybrid KD YOLO11n hits 0.4232 mAP@50 at 69.03 FPS vs Teacher v3 at 0.4518 mAP@50 and 3.86 FPS" src="assets/benchmark-light.svg" width="880" height="218">
</picture>

<br>

<a href="https://github.com/hhtpjeremia-prog/KerjaPraktik">
  <img alt="Side-by-side ATCS CCTV frozen test split detection panel from KerjaPraktik comparing manual ground truth, Teacher v3 Grounding DINO, Student Baseline, Response-Only KD, Feature-Only KD, and Hybrid Feature+Response KD" src="assets/cctv-test-panel.jpg" width="880" height="481">
</a>

<sub>Frozen TEST split (`bogor-kab-pdam2`, 1 of 5 ATCS CCTV streams in partnership with Diskominfo Kabupaten Bogor). Scoped as early-warning screening from single-night footage, not a legal photometry instrument.</sub>

## Selected Projects

| Project | Highlights | Stack |
| :--- | :--- | :--- |
| [KerjaPraktik](https://github.com/hhtpjeremia-prog/KerjaPraktik) | Nighttime headlight detection on 5 Bogor ATCS CCTV streams: 3-wave HITL (1,790 frames), Hybrid KD (`0.4232` mAP@50, `69.03` FPS), ByteTrack stats ([App](https://kerja-praktik-mvp.streamlit.app/), [HF](https://huggingface.co/datasets/Olannnn/bogor-headlight-overlays), [Roboflow](https://universe.roboflow.com/hhtpjeremia/anotasi-lampu-kendaraan/dataset/1)) | PyTorch, YOLO11, Grounding DINO, OpenCV |
| [Capstone-Tempa](https://github.com/hhtpjeremia-prog/Capstone-Tempa) | G Coffee Shop analytics: `14.6M` tx ETL (`2,915` to `669 MB`, `-77%`), K-Means/Apriori, 90-day hybrid forecast (avg MAE `35.07`), Groq `llama-3.3-70b` dashboard ([App](https://g-coffee-dashboard.streamlit.app/)) | Pandas, PyArrow, XGBoost, Groq, Streamlit |
| [RAG_TiDB](https://github.com/hhtpjeremia-prog/RAG_TiDB) | RAG knowledge assistant using `BAAI/bge-m3` embeddings, TiDB Vector cosine retrieval, and local Ollama generation; env-based credentials | Sentence Transformers, TiDB Vector, Ollama |
| [DSA-COMPFEST18](https://github.com/hhtpjeremia-prog/DSA-COMPFEST18) | Soil organic carbon prediction (Top 20 of 1,000+ teams, interview stage): stacked GBDT + SVR + RidgeCV, source-stratified GroupKFold (`12.02` LB RMSE) | LightGBM, XGBoost, CatBoost, Scikit-learn |
| [GCI2026](https://github.com/hhtpjeremia-prog/GCI2026) | Home Credit default risk (`171K` train / `61.5K` test rows): 10-fold leakage-aware GBDT ensemble (`0.76727` ROC-AUC on Omnicampus) | LightGBM, XGBoost, CatBoost, Pandas |
| [Tugas2-KlasifikasiCitra](https://github.com/hhtpjeremia-prog/Tugas2-KlasifikasiCitra) | 3-class vehicle classifier (`14,632` images): ResNet-18 from scratch with 5x TTA (`95.03%` acc, `95.01%` macro F1), exported to SavedModel/TFLite/TFJS | TensorFlow, Keras, TFLite, TFJS |

<sub>Also: [Tugas1-NLP](https://github.com/hhtpjeremia-prog/Tugas1-NLP) (Indonesian fintech sentiment, `92.80%` acc, `0.9255` macro F1) · [FinalSubmission-AnalisisData](https://github.com/hhtpjeremia-prog/FinalSubmission-AnalisisData) (Capital Bikeshare EDA & [dashboard](https://submission-tempa.streamlit.app/))</sub>

## Certifications & Training

| Credential | Issuer | Verified Result / ID |
| :--- | :--- | :--- |
| AWS Certified AI Practitioner (AIF-C01) | Amazon Web Services | **1,000/1,000** (ID: `9355ac9346a147c6bf2a8193ca950a86`, valid through Nov 2029) |
| AWS AI Academy Intermediate Cohort | AWS & Dicoding | Selected **1 of 200** from 20,000+ applicants (`AWS2026/L2-AI-0043`) |
| Bootcamp Tempa (900 hours) | Dicoding | Grade A (`86`), Git & GitHub `100/100`, Capstone `98/100` |

## Core Tech Stack

| Domain | Tools |
| :--- | :--- |
| Data & SQL | Python, Pandas, NumPy, Polars, PyArrow, SciPy, SQL, MySQL, Jupyter |
| ML & Statistics | Scikit-learn, LightGBM, XGBoost, CatBoost, Statsmodels, Prophet, K-Means/RFM, Apriori, GroupKFold |
| Vision & Applied AI | PyTorch, Ultralytics YOLO11, Grounding DINO, SAM 2, OpenCV, ByteTrack, TensorFlow/Keras, Groq API, Ollama, `BAAI/bge-m3`, TiDB Vector |
| Engineering & BI | Git & GitHub, Streamlit, Plotly, TFLite, TFJS, AWS (EC2, S3, VPC, IAM) |

<!--START_SECTION:waka-->
<!--END_SECTION:waka-->
