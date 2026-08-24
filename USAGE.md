# Usage Guide

## Running on Windows

Run `run_hsieas.bat` from File Explorer or a Command Prompt. It changes to the project directory before starting, so the generated CSV is saved beside the Python script.

The first run creates `.venv` and installs the dependencies. Later runs reuse the same environment and refresh the installed requirements.

## Running from PowerShell

```powershell
Set-Location .\HSIEASEstimateTracker
& .\.venv\Scripts\python.exe hsieas.py
```

If the environment has not been created yet, run the batch file once or create it manually:

```powershell
py -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Output

The program prints:

- The first and last rows downloaded
- Current UK and Hong Kong times
- The estimated average settlement value

It writes the complete downloaded data to `hsi_realtime_5min.csv`.

## Scheduling

Windows Task Scheduler can run `run_hsieas.bat` on a schedule. Use the project directory as the task's **Start in** folder when available, although the batch file also handles its own working directory.

## Troubleshooting

### `py` is not recognized

Install Python from [python.org](https://www.python.org/downloads/windows/) and enable the Python Launcher during installation.

### Package installation fails

Confirm that the machine has internet access, then run:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### No market data is returned

Check the internet connection and try again during a period when Yahoo Finance provides data for the Hang Seng Index. Yahoo Finance availability and market-data behavior are outside this project's control.