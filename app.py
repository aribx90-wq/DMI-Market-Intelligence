import streamlit as st

st.set_page_config(
    page_title="DMI Market Intelligence",
    page_icon="🌾"
)

st.title("🌾 DMI")
st.subheader("Dawanau Market Intelligence")

st.write("Welcome to your agricultural market assistant.")

st.divider()

market = {
    "rice": 85000,
    "beans": 120000,
    "millet": 65000
}

product = st.text_input("Search for a product")

if product:
    product = product.lower()

    if product in market:
        st.success("Product available")
        st.metric(
            label=product.capitalize() + " — Sample price",
            value=f"₦{market[product]:,}"
        )
    else:
        st.error("Product not available")

st.divider()

st.caption("DMI v0.1 | Prototype")
st.warning("All prices are fictional sample data.")
