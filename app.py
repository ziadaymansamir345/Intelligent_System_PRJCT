import streamlit as st
import pandas as pd

# Set up the webpage
st.title("📈 Smart Retail Surge Detection System")
st.subheader("STEP 1: Data Ingestion")
st.write("Welcome to the Surge Dashboard. Please upload the Superstore CSV to begin.")

# Create the upload button
uploaded_file = st.file_uploader("Upload your sales data", type=["csv"])

# What happens when a file is dropped in
if uploaded_file is not None:
    try:
        # Read the file into a Pandas table
        df = pd.read_csv(uploaded_file, encoding='windows-1252')
        
        st.success("✅ Data successfully ingested and ready for Step 2!")
        st.write(f"**Total Orders Received:** {df.shape[0]} rows")
        
        # Show a live preview of the data on the webpage
        st.write("### Live Data Preview")
        st.dataframe(df.head())
        
    except Exception as e:
        st.error(f"Error reading file: {e}")
else:
    st.info("Waiting for file upload...")