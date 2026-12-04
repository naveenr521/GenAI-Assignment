import streamlit as st

price=st.number_input("Enter the price of the product:", min_value=0.0, value=1000.0)
discount=st.slider("Select the discount percentage:", 0, 50, 10)
if st.button("Calculate Discounted Price"):
    discounted_amount = price * discount / 100
    final_price = price - discounted_amount
    st.success(f"The discounted price is: ${final_price:.2f}")
    st.subheader("Price Comparison ")

    table_data = [["Before Discount",price], ["After Discount", final_price]]
    st.table(table_data)