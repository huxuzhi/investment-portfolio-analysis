# 导入需要的武器库
import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt
import warnings
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA
import itertools

# 屏蔽系统的一些无关警告，让输出更干净
warnings.filterwarnings("ignore")


def run_arima_project():
    print("🚀 开始使用 Akshare 下载数据...")

    # 1. 获取数据：使用 akshare 获取苹果公司(AAPL)的数据
    try:
        data = ak.stock_us_daily(symbol="AAPL", adjust="qfq")
    except Exception as e:
        print(f"❌ 数据下载失败，请检查网络。报错信息: {e}")
        return

    # 将 date 列转为标准日期格式并设为索引
    data['date'] = pd.to_datetime(data['date'])
    data.set_index('date', inplace=True)

    # 截取 2022年到2023年底的数据
    data = data.loc['2022-01-01':'2023-12-31']

    # 提取收盘价 (akshare 美股数据列名为小写 close)
    close_prices = data['close']

    # 🔥 核心修复：强制转为日期索引，并按工作日(B)生成序列，缺失的节假日用前一天价格填充(ffill)
    close_prices.index = pd.to_datetime(close_prices.index)
    close_prices = close_prices.asfreq('B').ffill()

    print(f"📊 数据清洗完成，共 {len(close_prices)} 条记录。开始平稳性检验...")

    # 2. 平稳性检验 (ADF Test)
    adf_result = adfuller(close_prices)
    print(f"ADF 检验的 p-value: {adf_result[1]:.4f}")

    if adf_result[1] > 0.05:
        print("⚠️ 数据不平稳（p-value > 0.05），需要进行一阶差分 (d=1)。")
        d_value = 1
    else:
        print("✅ 数据平稳，无需差分 (d=0)。")
        d_value = 0

    print("🔎 开始网格搜索寻找最优的 p 和 q ...")
    # 3. 网格搜索：暴力尝试 p 和 q 从 0 到 2
    p_values = range(0, 3)
    q_values = range(0, 3)

    best_aic = float("inf")
    best_order = None
    best_model = None

    for p in p_values:
        for q in q_values:
            try:
                model = ARIMA(close_prices, order=(p, d_value, q))
                results = model.fit()
                if results.aic < best_aic:
                    best_aic = results.aic
                    best_order = (p, d_value, q)
                    best_model = results
            except:
                continue

    print(f"🏆 最优参数组合: p={best_order[0]}, d={best_order[1]}, q={best_order[2]}, AIC={best_aic:.2f}")

    # 4. 预测未来 5 天
    print("🔮 开始预测未来 5 个交易日的股价...")
    forecast_steps = 5
    forecast = best_model.forecast(steps=forecast_steps)

    print("\n--- 预测结果 ---")
    for i, val in enumerate(forecast):
        print(f"未来第 {i + 1} 天预测价格: ${val:.2f}")

    # 5. 数据可视化
    plt.figure(figsize=(12, 6))

    # 画历史数据
    plt.plot(close_prices.index, close_prices, label='History Price (Actual)', color='blue')

    # 生成未来 5 个工作日(排除了周末)的日期
    last_date = close_prices.index[-1]
    future_dates = pd.date_range(last_date, periods=forecast_steps + 1, freq='B')[1:]

    # 画预测数据
    plt.plot(future_dates, forecast, label='Forecasted Price', color='red', marker='o', linestyle='dashed')

    plt.title('Apple (AAPL) Stock Price Forecasting using ARIMA')
    plt.xlabel('Date')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.grid(True)

    # 保存图表
    plt.savefig('forecast_result.png')
    print("\n✅ 图表已保存到当前文件夹 (forecast_result.png)")


if __name__ == "__main__":
    run_arima_project()