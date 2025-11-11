# 长期投资决策 - 货币时间价值计算
import pandas as pd
import datetime as dt

# 年金终值计算
result = 0
for i in range(10):
    result += 100 * (1 + 6.5 / 100) ** i
print(f"年金终值: {result:.2f}万元")

# 构建货币时间价值函数
def TVM(rate_year, target_time, *invest):
    rate = (1 + rate_year) ** (1 / 365) - 1  # 转化为日利率
    target = dt.datetime.strptime(target_time, '%Y-%m-%d')
    df = pd.DataFrame(invest, columns=['投资额', '投资时间'])
    df['投资时间'] = pd.to_datetime(df['投资时间'])
    df['间隔时间'] = (target - df['投资时间']).dt.days
    df['系数'] = (1 + rate) ** df['间隔时间']
    df['时间价值'] = df['投资额'] * df['系数']
    return df, df['时间价值'].sum()

# 应用货币时间价值函数
df1, result1 = TVM(0.12, '2022-12-31', 
                   [100, '2020-5-1'], 
                   [150, '2021-1-1'], 
                   [180, '2021-8-1'])
print(f"时间价值总额: {result1:.2f}")
