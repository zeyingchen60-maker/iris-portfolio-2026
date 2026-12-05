import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# 加载数据
df = sns.load_dataset("iris")

# 画图 1：箱线图
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="species", y="petal_length")
plt.title("Petal Length by Species")
plt.savefig("fig1.png", dpi=150)
plt.close()

# 画图 2：散点图
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="petal_length", y="petal_width", hue="species")
plt.title("Petal Length vs Petal Width")
plt.savefig("fig2.png", dpi=150)
plt.close()

print("分析已完成，图片已保存。")