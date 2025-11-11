# 成本性态分析 - 高低点法与回归直线法
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

# 参数设置
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
pd.options.display.float_format = '{:,.2f}'.format

# 输入数据
data = [
    [1, 100, 505], [2, 130, 608], [3, 120, 582], [4, 245, 1050],
    [5, 190, 780], [6, 160, 620], [7, 133, 542], [8, 176, 728],
    [9, 150, 679], [10, 180, 762], [11, 215, 978], [12, 196, 850]
]
bg = pd.DataFrame(data, columns=['月份', '产量', '混合生产成本'])

# 高低点法函数
def Gen(x1, y1, x2, y2):
    m = y2 - y1
    n = x2 - x1
    a = m / n
    b = y1 - a * x1
    return ("\ty=%.2f*x+%.2f" % (a, b))

# 调用高低点法
df = Gen(100, 505, 245, 1050)
print(df)

# 相关性分析
xs = bg.corr()
print(xs)

# 回归直线法
x = bg['产量']
y = bg['混合生产成本']
poly = np.polyfit(x, y, deg=1)
print(f"回归方程: y = {poly[0]:.2f}x + {poly[1]:.2f}")

# 图示回归直线
z = np.polyval(poly, x)
plt.plot(x, y, 'o')
plt.plot(x, z)
plt.show()

# 分解混合成本
bg['固定生产成本'] = poly[1]
bg['变动生产成本'] = bg['混合生产成本'] - bg['固定生产成本']
print(bg)
