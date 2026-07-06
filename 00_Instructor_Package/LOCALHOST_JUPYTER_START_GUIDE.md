# How to Start This EDA Notebook Package on Localhost

Use this guide when VS Code asks for a Jupyter Server URL or when you want to run the notebooks directly in the browser.

## 1. Open Terminal at the Portal Project Root

Go to:

```bash
cd /Users/akashchatake/Downloads/Chatake-Innoworks-Organization/Projects_legacy/Internship-Portal-2026
```

## 2. Confirm the EDA Virtual Environment Exists

The setup used for this package is:

```bash
.venv-eda
```

If it already exists, continue to step 3.

If it does not exist, create it:

```bash
/opt/homebrew/bin/python3 -m venv .venv-eda
.venv-eda/bin/python -m pip install --upgrade pip
.venv-eda/bin/python -m pip install ipykernel pandas numpy matplotlib seaborn scipy jupyterlab
.venv-eda/bin/python -m ipykernel install --user --name mindforgeai-eda-2026 --display-name "MindForgeAI EDA 2026"
```

## 3. Start JupyterLab from the Week 04-05 Master Folder

Run this from the portal project root:

```bash
cd Internship_Program_2026/Coursework/01_Data_Science/Week_04_05_EDA_Python_Analytics_Lab_2026
../../../../.venv-eda/bin/python -m jupyter lab --no-browser --ip=127.0.0.1 --port=8888
```

## 4. Copy the Localhost URL

Jupyter will print a URL like this:

```text
http://127.0.0.1:8889/lab?token=YOUR_TOKEN_HERE
```

Open that full URL in your browser.

If port `8888` is busy, Jupyter automatically uses another port, such as `8889`. Use the exact URL printed in Terminal.

## 5. If VS Code Asks for Jupyter Server URL

Paste the full URL printed by Terminal:

```text
http://127.0.0.1:8889/lab?token=YOUR_TOKEN_HERE
```

Do not paste only `localhost`. The token is required.

## 6. Select Kernel

Inside Jupyter or VS Code, select:

```text
MindForgeAI EDA 2026
```

## 7. Open the Instructor Notebook

Open:

```text
00_Instructor_Package/Instructor_Master_Explanation_All_EDA_Practicals.ipynb
```

Student practical notebooks are inside:

```text
01_P01_data_intake_dictionary/
02_P02_data_quality_cleaning/
...
10_P10_final_eda_report/
```

## 8. Stop Jupyter Server

In the Terminal where Jupyter is running:

```text
Control + C
```

Press `y` if it asks for confirmation.

## Common Problem

If you see:

```text
Running cells with Python requires ipykernel
```

Use the `MindForgeAI EDA 2026` kernel, or reinstall the environment using step 2.
