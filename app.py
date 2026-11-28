from flask import Flask, request
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

STYLE = """
<style>
  body {
    font-family: Arial, sans-serif;
    background: #f4f6f8;
    color: #333;
    max-width: 900px;
    margin: 40px auto;
    padding: 0 20px;
  }
  h1 { color: #4a6cf7; }
  .card {
    background: white;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    overflow-x: auto;
  }
  table {
    border-collapse: collapse;
    width: 100%;
    font-size: 14px;
  }
  th, td {
    padding: 8px;
    border-bottom: 1px solid #e0e0e0;
    text-align: center;
  }
  th { background: #eef1ff; }
  button {
    background: #4a6cf7;
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 15px;
  }
  button:hover { background: #3756d8; }
  input[type=file] { margin-right: 10px; }
</style>
"""

PAGE = STYLE + """
<h1>Pattern Explorer</h1>
<div class="card">
  <p>Upload a CSV file to see its patterns.</p>
  <form method="post" enctype="multipart/form-data">
    <input type="file" name="file" accept=".csv" required>
    <button type="submit">Analyze</button>
  </form>
</div>
"""

def make_chart(df):
    numeric = df.select_dtypes("number")
    if numeric.empty:
        return "<p>No numeric columns to chart.</p>"

    fig, ax = plt.subplots(figsize=(7, 4))
    numeric.plot(ax=ax, marker="o")
    ax.set_title("How each column changes row by row")
    ax.set_xlabel("Row number")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    encoded = base64.b64encode(buffer.getvalue()).decode()
    return f'<img src="data:image/png;base64,{encoded}" style="max-width:100%">'

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        df = pd.read_csv(request.files["file"])
        table = df.head(10).to_html(index=False)
        summary = df.describe().round(2).to_html()
        chart = make_chart(df)

        return (PAGE
                + '<div class="card"><h2>First 10 rows</h2>' + table + '</div>'
                + '<div class="card"><h2>Summary</h2>' + summary + '</div>'
                + '<div class="card"><h2>Chart</h2>' + chart + '</div>')
    return PAGE

if __name__ == "__main__":
    app.run(debug=True, port=5001)