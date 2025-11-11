# 预测分析 - 移动平均法、指数平滑法、回归直线法
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
import itertools
from collections import deque

# 参数设置
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
pd.options.display.float_format = '{:,.2f}'.format

# ========== 移动平均法 ==========
def moving(origin, step):
    it = iter(origin)
    data = deque(itertools.islice(it, step - 1))
    s = sum(data)
    data.appendleft(0)
    for elem in it:
        s += elem - data.popleft()
        data.append(elem)
        yield round(s / step, 2)

# 移动平均法应用
if __name__ == '__main__':
    step_value = 3
    origin_data = [260, 229, 251, 239, 263, 255, 247, 259, 242, 253, 249, 254]
    forecast = list(moving(origin_data, step_value))
    print("预测值:", forecast)

# ========== 指数平滑法 ==========
def moving(actual_data, coeff_a, first_forecast=None):
    forecast_data = []
    if not first_forecast:
        forecast_data.append(actual_data[0])
    else:
        forecast_data.append(first_forecast)
    for data in actual_data:
        forecast_value = coeff_a * data + (1 - coeff_a) * forecast_data[-1]
        forecast_data.append(round(forecast_value, 2))
    return forecast_data

# 指数平滑法应用
if __name__ == '__main__':
    a = 0.3
    first_value = 257
    origin_value = [260, 229, 251, 239, 263, 255, 247, 259, 242, 253, 249, 254]
    smooth_value = moving(origin_value, a, first_value)
    print("预测值:", smooth_value)

# ========== 回归直线法 ==========
# 输入数据
data2 = [
    [1, 501], [2, 513], [3, 540], [4, 546], [5, 577],
    [6, 588], [7, 614], [8, 630], [9, 639]
]
mg = pd.DataFrame(data2, columns=['月份', '销售量'])

# 回归分析
x = mg['月份']
y = mg['销售量']
poly = np.polyfit(x, y, deg=1)
print(f"回归方程: y = {poly[0]:.2f}x + {poly[1]:.2f}")

# 预测10-12月销售量
z10 = np.polyval(poly, 10)
z11 = np.polyval(poly, 11)
z12 = np.polyval(poly, 12)
print(f"10月预测: {z10:.2f}, 11月预测: {z11:.2f}, 12月预测: {z12:.2f}")

# 图示回归直线
z = np.polyval(poly, x)
plt.plot(x, y, 'o')
plt.plot(x, z)
plt.show()
