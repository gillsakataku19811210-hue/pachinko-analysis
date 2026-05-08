import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- ページ設定 ---
st.set_page_config(layout="wide")

# --- データのシミュレーション ---
def get_sample_data():
    dates = pd.date_range(start="2026-01-01", periods=130, freq='D')
    df = pd.DataFrame({
        '日付': dates,
        'アウト': [30000 + (10000 * (i % 15)) for i in range(130)],
        '玉単価': [3.5 + (0.1 * (i % 5)) for i in range(130)],
        '玉粗利': [0.2 + (0.05 * (i % 3)) for i in range(130)]
    })
    return df

df = get_sample_data()

# --- サイドバー表示設定 ---
st.sidebar.header("表示設定")
window = st.sidebar.radio(
    "移動平均の期間を選択してください", 
    ["7日間平均 ( 7D )", "14日間平均 ( 14D )", "30日間平均 ( 30D )"], 
    index=1
)
st.sidebar.success(f"現在は {window} を表示中")

# --- グラフ描画ロジック ---
fig = make_subplots(specs=[[{"secondary_y": True}]])

fig.add_trace(
    go.Scatter(x=df['日付'], y=df['アウト'], name="アウト(14D平均)", line=dict(color="#0066CC", width=3)),
    secondary_y=False,
)
fig.add_trace(
    go.Scatter(x=df['日付'], y=df['玉単価'], name="玉単価(14D平均)", line=dict(color="#339933", dash='dot', width=2)),
    secondary_y=True,
)
fig.add_trace(
    go.Scatter(x=df['日付'], y=df['玉粗利'], name="玉粗利(14D平均)", line=dict(color="#CC0000", width=2)),
    secondary_y=True,
)

# --- レイアウトの編集（上部の途切れと実数表示の修正） ---
fig.update_layout(
    title=dict(text="【L 北斗転生の章2】 14日間トレンド分析", font=dict(size=22), y=0.98, x=0.01, xanchor='left', yanchor='top'),
    margin=dict(t=120, b=50, l=60, r=60), 
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    hovermode="x unified",
    template="simple_white",
    height=700
)

# 縦軸1（左：アウト）の実数表示
fig.update_yaxes(title_text="アウト（個）", tickformat=",d", secondary_y=False, range=[0, 70000], gridcolor='lightgrey')
# 縦軸2（右：単価/粗利）
fig.update_yaxes(title_text="単価/粗利 (円)", tickformat=".2f", secondary_y=True, range=[-6.00, 6.00], zeroline=True, zerolinecolor='black', zerolinewidth=2)

st.plotly_chart(fig, use_container_width=True)
