import datetime
import yfinance as yf

print("Starting HSI Estimated Average Settlement (EAS) calculation...")

# Download 5-minute frequency data for the Hang Seng Index
# Note: Yahoo Finance provides 5m intraday history for up to 60 days
df_5m = yf.download("^HSI", period="1d", interval="5m")

# Drop any incomplete or empty rows (such as the lunch break)
df_5m.dropna(inplace=True)

print("5-minute interval data for HSI downloaded successfully.")
print("Data preview (head):")
print(df_5m.head(1))
print("Data preview (tail):")
print(df_5m.tail(1))
print()
print("UK Time now: ", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("HK Time now: ", (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).strftime("%Y-%m-%d %H:%M:%S"))
print("HSI Estimated Average Settlement (EAS):")
print(df_5m["Close"].mean().round(0).to_string())

# Save the 5-minute interval sheet locally
df_5m.to_csv("hsi_realtime_5min.csv")