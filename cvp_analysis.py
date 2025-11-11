# 本量利分析与敏感性分析
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

# 参数设置
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
pd.options.display.float_format = '{:,.2f}'.format

# 定义本量利分析函数
def CVP(unit_price, unit_variable_costs, sales_volume, fixed_costs):
    sales = unit_price * sales_volume
    unit_marginal_contribution = unit_price - unit_variable_costs
    marginal_contribution = unit_marginal_contribution * sales_volume
    variable_costs = unit_variable_costs * sales_volume
    profit = (unit_price - unit_variable_costs) * sales_volume - fixed_costs
    return [unit_price, unit_variable_costs, unit_marginal_contribution, 
            sales_volume, sales, variable_costs, marginal_contribution, 
            fixed_costs, profit]

# 输入参数
unit_price = 320
unit_variable_costs = 210
sales_volume = 1500
fixed_costs = 110000

# 计算案例数
bg = pd.DataFrame(CVP(unit_price, unit_variable_costs, sales_volume, fixed_costs),
                 columns=['案例数'],
                 index=['单价', '单位变动成本', '单位边际贡献', '销售量', '销售收入', 
                       '变动成本', '边际贡献', '固定成本', '利润'])

# 盈亏平衡分析
BEP = fixed_costs / (unit_price - unit_variable_costs)
bg['盈亏平衡分析'] = CVP(unit_price, unit_variable_costs, BEP, fixed_costs)

# 绘制盈亏平衡图
x = np.linspace(0, 2000, 400)
y1 = unit_variable_costs * x + fixed_costs
y2 = unit_price * x

plt.figure()
plt.plot(x, y1, label='成本线')
plt.plot(x, y2, label='收入线')
plt.axvline(BEP, color='red', label='保本点指示线')
plt.legend()
plt.xlabel('业务量')
plt.ylabel('成本')
plt.show()

# 安全边际分析
bg['安全边际分析'] = bg['案例数'] - bg['盈亏平衡分析']

# 目标利润分析
TAR = (100000 + fixed_costs) / (unit_price - unit_variable_costs)
bg['目标利润分析'] = CVP(unit_price, unit_variable_costs, TAR, fixed_costs)

# 敏感性分析
def SA(ratio_p, ratio_vc, ratio_vol, ratio_fc):
    unit_price2 = unit_price * (1 + ratio_p / 100)
    unit_variable_costs2 = unit_variable_costs * (1 + ratio_vc / 100)
    sales_volume2 = sales_volume * (1 + ratio_vol / 100)
    fixed_costs2 = fixed_costs * (1 + ratio_fc / 100)
    profit = (unit_price - unit_variable_costs) * sales_volume - fixed_costs
    profit2 = (unit_price2 - unit_variable_costs2) * sales_volume2 - fixed_costs2
    return profit2 / profit - 1

# 构建敏感性分析表
bg_sa = pd.DataFrame(range(-100, 110, 10), columns=["变动百分比"])
bg_sa['利润变动-单价'] = bg_sa['变动百分比'].map(lambda x: SA(x, 0, 0, 0))
bg_sa['利润变动-变动成本'] = bg_sa['变动百分比'].map(lambda x: SA(0, x, 0, 0))
bg_sa['利润变动-销售量'] = bg_sa['变动百分比'].map(lambda x: SA(0, 0, x, 0))
bg_sa['利润变动-固定成本'] = bg_sa['变动百分比'].map(lambda x: SA(0, 0, 0, x))

# 绘制敏感性分析图
bg_sa.plot(x='变动百分比', 
          y=['利润变动-单价', '利润变动-变动成本', 
             '利润变动-销售量', '利润变动-固定成本'])
plt.show()
