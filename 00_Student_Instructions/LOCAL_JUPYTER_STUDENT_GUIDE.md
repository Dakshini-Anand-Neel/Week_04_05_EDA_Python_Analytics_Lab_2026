# Student Guide: Start Jupyter Notebook on Localhost

Use this if you want to run practical notebooks on your laptop instead of Google Colab.

## 1. Open Terminal

Open Terminal in the main project folder.

## 2. Install the Environment Once

If the instructor has already prepared `.venv-eda`, skip to step 3.

If not, run:

```bash
python3 -m venv .venv-eda
.venv-eda/bin/python -m pip install --upgrade pip
.venv-eda/bin/python -m pip install ipykernel pandas numpy matplotlib seaborn scipy jupyterlab
.venv-eda/bin/python -m ipykernel install --user --name mindforgeai-eda-2026 --display-name "MindForgeAI EDA 2026"
```

## 3. Start JupyterLab

From the main portal project folder, run:

```bash
cd Internship_Program_2026/Coursework/01_Data_Science/Week_04_05_EDA_Python_Analytics_Lab_2026
../../../../.venv-eda/bin/python -m jupyter lab --no-browser --ip=127.0.0.1 --port=8888
```

## 4. Open the URL

Jupyter will show a URL like:

```text
http://127.0.0.1:8889/lab?token=YOUR_TOKEN_HERE
```

Copy the full URL and open it in your browser.

If `8888` is busy, Jupyter may use `8889` or another port. Use the exact URL shown in Terminal.

## 5. Select Kernel

Select:

```text
MindForgeAI EDA 2026
```

## 6. Open Practical Notebook

Open any practical folder and choose:

- `guided_student_notebook.ipynb` for step-by-step help, or
- `starter_notebook.ipynb` for a shorter scaffold.

## 7. Stop Jupyter

Go back to Terminal and press:

```text
Control + C
```

Then press `y` if asked.

## Common Error

If VS Code asks for a Jupyter Server URL, paste the full localhost URL with token from Terminal.

If it says `ipykernel required`, select the `MindForgeAI EDA 2026` kernel.
