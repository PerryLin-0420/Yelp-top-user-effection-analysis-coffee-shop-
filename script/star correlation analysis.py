import pandas as pd
import numpy as np, matplotlib.pyplot as plt

df = pd.read_csv("E:/SQL/coffeeking top user effection analysis/CSV/top user and friends avg star.csv")

# 相關係數
from scipy.stats import pearsonr
r, p = pearsonr(df['top_user_avg_stars'], df['friend_avg_stars'])
print("Pearson r:", r, "p:", p)

# 單回歸（friend ~ top）
import statsmodels.api as sm
X = sm.add_constant(df['top_user_avg_stars'])
y = df['friend_avg_stars']
model = sm.OLS(y, X).fit()
print(model.summary())

#畫單便回歸線
plt.scatter(df['top_user_avg_stars'], df['friend_avg_stars'], s=15, alpha=0.5, color='skyblue')

#用模型預測回傳
xs = np.linspace(df['top_user_avg_stars'].min(), df['top_user_avg_stars'].max(), 100)
X_pred = sm.add_constant(xs)
y_pred = model.predict(X_pred)

plt.plot(xs, y_pred, color='red', linewidth=2)  # 用模型預測線
plt.xlabel('Top user avg stars')
plt.ylabel('Friend avg stars')
plt.show()



# 多元回歸（coffee_shop_star ~ top + friend）
X2 = df[['top_user_avg_stars','friend_avg_stars']]
X2 = sm.add_constant(X2)
y2 = df['coffee_shop_star']
m2 = sm.OLS(y2, X2).fit(cov_type='HC3')  # HC3 為 robust SE
print(m2.summary())

from  mpl_toolkits.mplot3d import Axes3D

#設置網格範圍
x1_min, x1_max = df['top_user_avg_stars'].min(), df['top_user_avg_stars'].max()
x2_min, x2_max = df['friend_avg_stars'].min(), df['friend_avg_stars'].max()

#建立網格
x1_grid = np.linspace(x1_min, x1_max, 30)
x2_grid = np.linspace(x2_min, x2_max, 30)
x1_mesh, x2mesh = np.meshgrid(x1_grid, x2_grid,)

#算出平面預測值
b0 = m2.params['const']
b1 = m2.params['top_user_avg_stars']
b2 = m2.params['friend_avg_stars']

#平面預測公式
z_pred = b0 + b1*x1_mesh + b2*x2mesh

#畫3D圖
fig = plt.figure(figsize=(10,7))
ax = fig.add_subplot(111, projection='3d')
#散點設定
ax.scatter(df['top_user_avg_stars'], df['friend_avg_stars'], df['coffee_shop_star'], s=15, alpha=0.2)

#回歸平面
ax.plot_surface(x1_mesh, x2mesh, z_pred, alpha=0.3, rstride=1, cstride=1, color='red')

#標籤
ax.set_xlabel('top user stars')
ax.set_ylabel('friend stars')
ax.set_zlabel('coffee shop star')

#調整角度
ax.view_init(elev=10, azim=170)  # elev: 仰角, azim: 偏轉角
plt.title('Regression plane for coffee_shop_star ~ top_user + friend')
plt.show()