
import streamlit as st
st.title("Position Calculator")
capital=st.number_input("Capital",1000.0)
risk=st.number_input("Risk %",2.0)
stop=st.number_input("Stop %",4.0)
if stop>0:
    loss=capital*risk/100
    position=loss/(stop/100)
    st.metric("Position Size",round(position,2))
    st.metric("Max Loss",round(loss,2))
