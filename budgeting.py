# 全面预算 - 固定预算与弹性预算
import pandas as pd

# 本量利模型函数
def CVP(unit_price, unit_variable_costs, volumn, fixed_costs):
    sales = unit_price * volumn
    unit_marginal_contribution = unit_price - unit_variable_costs
    marginal_contribution = unit_marginal_contribution * volumn
    variable_costs = unit_variable_costs * volumn
    profit = (unit_price - unit_variable_costs) * volumn - fixed_costs
    return [unit_price, unit_variable_costs, unit_marginal_contribution, volumn,
            sales, variable_costs, marginal_contribution, fixed_costs, profit]

# 固定预算与实际数比较
df = pd.DataFrame(CVP(1500, 1000, 30000, 2000000), 
                 columns=['固定预算数'],
                 index=['单价', '单位变动成本', '单位边际贡献', '销售量', '销售额', 
                       '变动成本', '边际贡献', '固定成本', '营业利润'])
df['实际数'] = CVP(1600, 1200, 40000, 2000000)
df['实际与固定预算差异'] = df['实际数'] - df['固定预算数']

# 弹性预算分析
df['弹性预算数'] = CVP(1600, 1000, 40000, 2000000)
df['实际与弹性预算差异'] = df['实际数'] - df['弹性预算数']
print(df)
