import pandas as pd 
import streamlit as st


st.set_page_config(page_title="პირადი ბიუჯეტის ტრეკერი", page_icon="💰", layout="wide") 

st.title("პირადი ბიუჯეტის ტრეკერი")
st.caption("აპლიკაცია ყოველდღიური ხარჯების აღრიცხვისთვის")

if "expenses" not in st.session_state:
    st.session_state.expenses = []


categories = ["საკვები", "ტრანსპორტი", "სხვა"]


with st.sidebar:
    st.header("ახალი ხარჯის დამატება")

    expense_name = st.text_input("ხარჯის დასახელება", placeholder="მაგ: სადილი, ყავა")
    amount = st.number_input("თანხა", min_value=0.0, step=1.0, format="%.2f")
    category = st.selectbox("კატეგორია", categories)


    if st.button("დამატება", use_container_width=True):
        clean_name = expense_name.strip()
        if not clean_name:
            st.warning("გთხოვთ შეიყვანოთ ხარჯის დასახელება.")
        elif amount <= 0:
            st.warning("გთხოვთ შეიყვანოთ 0_ზე მეტი თანხა.")
        else:
            st.session_state.expenses.append({
                "დასახელება": clean_name,
                "კატეგორია": category,
                "თანხა": float(amount),
            })
            st.success("ხარჯი წარმატებით დაემატა.")    

    st.divider()   

    if st.button("სიის გასუფთავება", use_container_width=True):
        st.session_state.expenses = []
        st.info("ხარჯების სია გასუფთავდა.") 

    filter_options = ["ყველა"] + categories
    selected_filter = st.selectbox("ფილტრი კატეგორიის მიხედვით", filter_options)

    if selected_filter == "ყველა":
        filtered_expenses = st.session_state.expenses
    else:
        filtered_expenses = [
            item for item in st.session_state.expenses
            if item["კატეგორია"] == selected_filter
        ]

    total_amount = sum(item["თანხა"] for item in filtered_expenses)
    st.metric(
        label=f"ხარჯი ჯამში: ({selected_filter})",
        value=f"{total_amount:.2f}",
    )        


    if filtered_expenses:
        df = pd.DataFrame(filtered_expenses)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("ამ ფილტრით ჩანაწერები არ არის.")