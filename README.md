# HSI Estimated Average Settlement Tracker

A small Python utility that downloads the Hang Seng Index (`^HSI`) 5-minute intraday data from Yahoo Finance, displays the latest data points, and calculates an estimated average settlement price.

## Requirements

- Windows
- Python 3.10 or newer
- Internet access for Yahoo Finance data

## Quick Start

Double-click [`run_hsieas.bat`](run_hsieas.bat). The launcher will:

1. Create a project-local `.venv` virtual environment if needed.
2. Install or update packages from `requirements.txt`.
3. Run the calculation.
4. Save the downloaded data to `hsi_realtime_5min.csv`.

The console remains open after the calculation so the result can be reviewed.

## Manual Usage

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe hsieas.py
```

See [`USAGE.md`](USAGE.md) for details about output, scheduling, and troubleshooting.

## Data and Limitations

- Data is retrieved from Yahoo Finance through `yfinance`.
- Yahoo Finance limits 5-minute historical data to a recent period.
- The calculated value is an estimate based on the rows returned for the requested day; it is not an official settlement price.
- The generated CSV is local output and is excluded from Git by default.

## License

This project is licensed under the [MIT License](LICENSE).