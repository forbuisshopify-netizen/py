"""გასაშვებად: streamlit run script23.py"""
import streamlit as st


def greeting():
    st.title("👋 მისალმების ბარათი")
    name = st.text_input("სახელი").strip()
    age = st.number_input("ასაკი", min_value=1, max_value=120, value=20)
    city = st.selectbox("ქალაქი", ["თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი"])
    if st.button("მისალმება"):
        if not name:
            st.warning("გთხოვთ, შეიყვანოთ სახელი.")
            return
        st.success(f"გამარჯობა, {name}! ასაკი: {age}, ქალაქი: {city}.")
        if age < 18:
            st.info("შენ ჯერ არასრულწლოვანი ხარ 🙂")


def tip():
    st.title("ანგარიშის გამყოფი")
    bill = st.number_input("ანგარიში (₾)", min_value=0.0, value=0.0)
    percent = st.slider("მომსახურების საკომისიო (%)", 0, 30, 10)
    people = st.number_input("ადამიანების რაოდენობა", min_value=1, value=2)
    if bill == 0:
        st.info("შეიყვანეთ ანგარიშის თანხა.")
        return
    fee = bill * percent / 100
    total = bill + fee
    first, second, third = st.columns(3)
    first.metric("საკომისიო", f"{fee:.2f} ₾")
    second.metric("სულ", f"{total:.2f} ₾")
    third.metric("თითოეულზე", f"{total / people:.2f} ₾")


if __name__ == "__main__":
    greeting_tab, tip_tab = st.tabs(["მისალმება", "ანგარიშის გამყოფი"])
    with greeting_tab:
        greeting()
    with tip_tab:
        tip()
