# process_10m.py
import pandas as pd

df_train_10m = pd.read_parquet(r"C:\Users\23324\Desktop\shimi\train-00000-of-00001.parquet")
df_val_10m = pd.read_parquet(r"C:\Users\23324\Desktop\shimi\val-00000-of-00001.parquet")
df_test_10m = pd.read_parquet(r"C:\Users\23324\Desktop\shimi\test-00000-of-00001.parquet")

df_10m = pd.concat([df_train_10m, df_val_10m, df_test_10m])
df_10m["height"] = "10m"
df_10m["Date & Time Stamp"] = pd.to_datetime(df_10m["Date & Time Stamp"])
df_10m = df_10m.sort_values("Date & Time Stamp").reset_index(drop=True)

df_10m.to_csv("wind_speed_10m_only.csv", index=False, encoding="utf-8-sig")

print("✅ 10米风速数据处理完成！总行数：", len(df_10m))
print(df_10m.head())