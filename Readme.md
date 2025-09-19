# COVID-19 Research Metadata Explorer

This repository contains educational code that explores and visualizes the **CORD-19 Research Challenge dataset**.  
The dataset is provided by the [Allen Institute for AI on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

## 📂 Project Structure

```
Frameworks_assignement/
│
├── data/                # Place the dataset here (metadata.csv)
│   └── metadata.csv     # (~1.6GB, not included due to size)
│
├── app.py               # Streamlit app for interactive exploration
└── covid19.ipynb        # Jupyter Notebook for data analysis
```

## 📊 Dataset

- **Name:** COVID-19 Open Research Dataset (CORD-19)  
- **Source:** [CORD-19 Research Challenge on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)  
- **File Used:** `metadata.csv` (~1.6GB)  
- Due to file size limits, the dataset is **not included** in this repository.  
  Please download it manually and place it inside the `data/` folder.

```bash
Frameworks_assignement/data/metadata.csv
```

## 🚀 How to Run the Streamlit App

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd Frameworks_assignement
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   Or install individually:
   ```bash
   pip install streamlit pandas matplotlib seaborn wordcloud
   ```

3. Download `metadata.csv` from Kaggle and move it into the `data/` folder.

4. Run the app:
   ```bash
   streamlit run app.py
   ```

5. Open your browser at `http://localhost:8501` to explore the dataset.

## 📒 How to Use the Notebook

- Open `covid19.ipynb` in Jupyter Notebook or JupyterLab:
  ```bash
  jupyter notebook covid19.ipynb
  ```
- Make sure `metadata.csv` is available inside the `data/` folder.
- Run the notebook cells to explore the dataset and visualizations.

## 📷 Features (Streamlit App)

- **Data Filtering:** Filter by year range and by journal.  
- **Data Sample:** Preview a subset of the metadata.  
- **Visualizations:**
  - Publications over time (line chart).  
  - Top publishing journals (bar chart).  
  - Word cloud of paper titles.  

## ⚙️ Requirements

- Python 3.8+
- Libraries:
  - `streamlit`
  - `pandas`
  - `matplotlib`
  - `seaborn`
  - `wordcloud`
  - `jupyter` (for running the notebook)

## 📜 License

This project is for **educational purposes only**.  
Dataset © Allen Institute for AI – see Kaggle dataset page for usage rights.

---
👨‍💻 Developed for data exploration and learning purposes.
