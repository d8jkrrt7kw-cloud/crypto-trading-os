
import streamlit as st
st.set_page_config(page_title="Crypto Trading OS",layout="wide")
st.title("📈 Crypto Trading OS")
c1,c2,c3,c4=st.columns(4)
c1.metric("Market Score","82")
c2.metric("Bull","80")
c3.metric("Bear","28")
c4.metric("Altseason","74")
st.subheader("AI Decision")
st.success("Risk ON\n建議風險:2%\n方向:做多\n允許加倉:YES")
st.subheader("Top Watchlist")
st.dataframe([
{"Coin":"RENDER","Sector":"AI","Score":91},
{"Coin":"FET","Sector":"AI","Score":88},
{"Coin":"ONDO","Sector":"RWA","Score":86},
],use_container_width=True)
