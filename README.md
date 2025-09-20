CORD-19 metadata exploration

Files created:
- cord19_analysis.ipynb: Jupyter notebook with EDA, cleaning, and visualizations. It saves `clean_metadata.parquet`.
- app.py: Streamlit app that loads `clean_metadata.parquet` and provides interactive plots.
- requirements.txt: Python packages required.

How to run (Windows PowerShell):

1. Create and activate a virtual environment (optional):

python -m venv .venv; .\.venv\Scripts\Activate.ps1

2. Install requirements:

python -m pip install -r requirements.txt

3. Generate a sampled cleaned parquet (recommended)

The provided `metadata.csv` is large (~1.65 GB). The notebook `cord19_analysis.ipynb` includes a chunked reader that builds a sampled cleaned file `clean_metadata_sample.parquet` (100k rows by default). To create it, open the notebook in Jupyter or VS Code and run all cells. The notebook will print progress while sampling.

4. Run the app:

streamlit run app.py


Notes:
- The Streamlit app loads `clean_metadata_sample.parquet` produced by the notebook. If you prefer to process the full file, adjust `sample_n` and `chunksize` in the notebook, but ensure you have enough RAM.
- The notebook and app create year, title/abstract word counts and save only a subset of columns to keep the app fast.
