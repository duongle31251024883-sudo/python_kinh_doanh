import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Báo cáo doanh thu siêu thị 2025")

df = pd.read_csv("supermarket_sales.csv", parse_dates=["ngay"])
df["thang"] = df["ngay"].dt.month

thanh_pho = st.selectbox("Chọn thành phố", ["Tất cả"] + sorted(df["thanh_pho"].unique()))
nhom_hang = st.selectbox("Chọn nhóm hàng", ["Tất cả"] + sorted(df["nhom_hang"].unique()))

d = df.copy()
if thanh_pho != "Tất cả":
    d = d[d["thanh_pho"] == thanh_pho]
if nhom_hang != "Tất cả":
    d = d[d["nhom_hang"] == nhom_hang]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Số hóa đơn", len(d))
c2.metric("Doanh thu", f"{d['tong_tien'].sum():,.0f}")
c3.metric("Lợi nhuận gộp", f"{d['loi_nhuan_gop'].sum():,.0f}")
bien = d["loi_nhuan_gop"].sum() / d["tong_tien"].sum() * 100
c4.metric("Biên gộp (%)", f"{bien:.1f}")

fig, ax = plt.subplots(figsize=(9, 4))
d.groupby("thang")["tong_tien"].sum().plot(marker="o", ax=ax)
ax.set(xlabel="Tháng", ylabel="Doanh thu", title="Doanh thu theo tháng")
st.pyplot(fig)
