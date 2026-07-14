# process_100m.py
import pandas as pd

# 读取 yibaimi 文件夹原版100m数据
df_train_100m = pd.read_parquet(r"C:\Users\23324\Desktop\yibaimi\train-00000-of-00001.parquet")
df_val_100m = pd.read_parquet(r"C:\Users\23324\Desktop\yibaimi\val-00000-of-00001.parquet")
df_test_100m = pd.read_parquet(r"C:\Users\23324\Desktop\yibaimi\test-00000-of-00001.parquet")

# 合并原始三份数据，仅保留原生字段
df_100m = pd.concat([df_train_100m, df_val_100m, df_test_100m])
df_100m["height"] = "100m"
df_100m["Date & Time Stamp"] = pd.to_datetime(df_100m["Date & Time Stamp"])
df_100m = df_100m.sort_values("Date & Time Stamp").reset_index(drop=True)

# 导出干净数据
df_100m.to_csv("wind_speed_100m_only.csv", index=False, encoding="utf-8-sig")

print("✅ 100米风速数据处理完成！总行数：", len(df_100m))
print(df_100m.head())