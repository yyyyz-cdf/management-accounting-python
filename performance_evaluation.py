# 绩效评价分析 - KPI与EVA计算
import pandas as pd

# 从网页获取财务报表数据
# pip install lxml
url_1 = "http://money.finance.sina.com.cn/corp/go.php/vFD_BalanceSheet/stockid/600803/ctrl/part/displaytype/4.phtml"
url_2 = "https://money.finance.sina.com.cn/corp/go.php/vFD_ProfitStatement/stockid/600803/ctrl/part/displaytype/4.phtml"
url_3 = "https://money.finance.sina.com.cn/corp/go.php/vFD_CashFlow/stockid/600803/ctrl/part/displaytype/4.phtml"

# 获取资产负债表
df_1 = pd.read_html(url_1)
bal_sht = df_1[13]

# 数据清洗
bal_sht = bal_sht.dropna().reset_index(drop=True)
bal_sht.columns = bal_sht.iloc[0].values
bal_sht = bal_sht.drop(0)
bal_sht = bal_sht.replace("-", 0)
bal_sht = bal_sht.set_index("报表日期")
bal_sht.index.name = None
bal_sht = bal_sht.astype(float)

# 类似方法获取利润表和现金流量表...
# p_l = ... (利润表)
# cash_flow = ... (现金流量表)

# 计算KPI指标
KPI = pd.DataFrame()
KPI['销售利润率'] = p_l.loc['五、净利润'] / p_l.loc['一、营业总收入']
KPI['总资产净利润率'] = p_l.loc['五、净利润'] / ((bal_sht.loc['资产总计'] + bal_sht.loc['资产总计'].shift(-1)) / 2)
KPI['权益资本利润率'] = p_l.loc['五、净利润'] / ((bal_sht.loc['所有者权益（或股东权益）合计'] + bal_sht.loc['所有者权益（或股东权益）合计'].shift(-1)) / 2)

# 计算EVA
EVA = pd.DataFrame()
EVA['净营业利润'] = p_l.loc['五、净利润']
EVA['股东权益'] = bal_sht.loc['所有者权益（或股东权益）合计']
EVA['有息负债'] = bal_sht.loc['短期借款'] + bal_sht.loc['长期借款'] + bal_sht.loc['应付债券']
EVA['资本总额'] = EVA['股东权益'] + EVA['有息负债'] - bal_sht.loc['在建工程']
EVA['Ke'] = KPI['权益资本利润率']
EVA['Kd'] = cash_flow.loc['分配股利、利润或偿付利息所支付的现金'] / ((EVA['有息负债'] + EVA['有息负债'].shift(-1)) / 2)
EVA['WACC'] = (EVA['Ke'] * EVA['股东权益'] / (EVA['股东权益'] + EVA['有息负债']) + 
               EVA['Kd'] * EVA['有息负债'] / (EVA['股东权益'] + EVA['有息负债']) * (1 - 0.25))
EVA['EVA'] = EVA['净营业利润'] - EVA['资本总额'] * EVA['WACC']

print("KPI指标:")
print(KPI)
print("\nEVA分析:")
print(EVA)
