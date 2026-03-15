# AMP ADS Checker

A simple tool to check for the presence of ads (`amp-ad` components) on AMP pages listed in a website's sitemap.

## Prerequisites

Ensure you have Python installed on your system.

1. Clone or download this repository.
2. Open a terminal/command prompt in the project directory.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the `main.py` script:
```bash
python main.py
```

When prompted, enter the Sitemap Index URL (e.g., `https://example.com/sitemap_index.xml`).

## Output

The script will generate an `amp_ads_report.csv` file containing a list of AMP URLs and the status of whether ads were found.
