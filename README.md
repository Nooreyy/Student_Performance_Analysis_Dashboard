📊 Student Performance Analysis Dashboard

An interactive Streamlit dashboard for analyzing student performance using Python, Pandas, NumPy, Matplotlib, and Seaborn.

⚙️ How to Run the Project (Step-by-Step Guide)
1️⃣ Install Python

Make sure Python (>=3.8) is installed on your system.

Check version:

python --version
2️⃣ Clone the Repository
git clone https://github.com/your-username/student-performance-dashboard.git
3️⃣ Go to Project Folder
cd student-performance-dashboard
4️⃣ Create Virtual Environment (Recommended)
python -m venv venv

Activate it:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
5️⃣ Install Required Libraries
pip install -r requirements.txt
6️⃣ Add Dataset

Make sure dataset file is placed in:

data/student-mat.csv
7️⃣ Run Streamlit App
streamlit run app.py
8️⃣ Open in Browser

After running command, open:

http://localhost:8501
📦 Required Libraries

Install manually if needed:

pip install streamlit pandas numpy matplotlib seaborn
📌 Important Notes
Do NOT delete data/ folder
Make sure file name is correct: student-mat.csv
Always run app.py as main file
Virtual environment is recommended but optional
🚀 Output

After running successfully, you will see:

Interactive dashboard
Filters (gender, study time)
Graphs and visual insights
Performance metrics
Correlation heatmap