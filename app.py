import streamlit as st
import pandas as pd

# 1. Initialize session state for layout
if 'layout_style' not in st.session_state:
    st.session_state.layout_style = "wide"

# 2. Set Page Config (Must be the first Streamlit command)
st.set_page_config(
    page_title="Data Utility",
    layout=st.session_state.layout_style
)

# Sidebar for Display Settings
with st.sidebar:
    st.header("⚙️ App Settings")
    # Allow user to change the display size
    new_layout = st.radio("Display Size:", ["wide", "centered"], index=0)
    
    # Rerun the app if the layout setting changes
    if new_layout != st.session_state.layout_style:
        st.session_state.layout_style = new_layout
        st.rerun()
    
    st.divider()
    st.info("Upload a CSV to start cleaning.")

# --- Cleaning Logic ---
def clean_my_data(df):
    # Remove Duplicates
    df = df.drop_duplicates()
    # Fix 'Age' (Convert '31D' to NaN, then drop)
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    df = df.dropna()
    return df

# --- Main App Interface ---
st.title("🐍 Data Cleaning Utility-(Blank space & dublicate remover)")

file = st.file_uploader("Choose a CSV file", type="csv")

if file:
    df = pd.read_csv(file)
    
    # Use columns to show comparison side-by-side
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Data")
        st.dataframe(df, use_container_width=True)
    
    if st.button("🚀 Process Data"):
        cleaned_df = clean_my_data(df)
        
        with col2:
            st.subheader("Cleaned Result")
            st.dataframe(cleaned_df, use_container_width=True)
            
            # Download
            csv = cleaned_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "📥 Download CSV", 
                data=csv, 
                file_name="cleaned_file.csv", 
                use_container_width=True
            )
