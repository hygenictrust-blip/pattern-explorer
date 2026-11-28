# Pattern Explorer

Upload any CSV file and instantly see its patterns: the first rows, summary statistics, and a chart of how each numeric column changes.

## Features
- CSV upload through a web page
- Preview of the first 10 rows
- Summary statistics (count, mean, min, max, quartiles) using pandas
- Line chart for every numeric column, drawn with matplotlib

## Tech stack
- Python, Flask (web server)
- pandas (data analysis)
- matplotlib (charts)
- HTML and CSS (page layout)

## How to run
1. Install the libraries: `pip3 install -r requirements.txt`
2. Start the app: `python3 app.py`
3. Open `http://127.0.0.1:5001` in your browser.
4. Upload any `.csv` file and click Analyze.

## What I learned
- How a web form sends a file to a Python server
- Reading and summarizing data with pandas
- Turning a chart into an image that a web page can display

## Screenshot

![Results](screenshot.png)

![Chart](chart.png)
