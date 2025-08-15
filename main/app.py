import streamlit as st
from crew.crew import ProductSimilarityCrew

st.set_page_config(page_title="AI-Powered Patent Checker", layout="wide")
st.title("AI-Powered Patent Checker")
st.markdown("Enter a product description to find similar existing products in our database.")

product_desc_input = st.text_area("Product Description", "A new smartphone with a dual-camera system, a curved OLED display, and a gesture-based user interface.")

if st.button("Run Analysis"):
    if product_desc_input:
        with st.spinner("Analyzing product similarities... This may take a few moments."):
            try:
                analysis_crew = ProductSimilarityCrew()
                similarity_analysis = analysis_crew.run(
                    product_description=product_desc_input
                )
                
                st.success("Analysis Complete!")
                st.subheader("Patent Checker")
                st.markdown(similarity_analysis)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please provide a product description.")