# process_50m.py
import pandas as pd

# 读取 wushimi 文件夹原版50m数据
df_train_50m = pd.read_parquet(r"C:\Users\23324\Desktop\wushimi\train-00000-of-00001.parquet")
df_val_50m = pd.read_parquet(r"C:\Users\23324\Desktop\wushimi\val-00000-of-00001.parquet")
df_test_50m = pd.read_parquet(r"C:\Users\23324\Desktop\wushimi\test-00000-of-00001.parquet")

# 合并原始三份数据，仅保留原生字段
df_50m = pd.concat([df_train_50m, df_val_50m, df_test_50m])
df_50m["height"] = "50m"
df_50m["Date & Time Stamp"] = pd.to_datetime(df_50m["Date & Time Stamp"])
df_50m = df_50m.sort_values("Date & Time Stamp").reset_index(drop=True)

# 导出干净数据
df_50m.to_csv("wind_speed_50m_only.csv", index=False, encoding="utf-8-sig")

print("✅ 50米风速数据处理完成！总行数：", len(df_50m))
print(df_50m.head())