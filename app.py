import pandas as pd
import streamlit as st

df = pd.read_csv('alwans_recipe_spreadsheet - meat_codes.csv')
print(df.head())
print(df.columns)

# Page configuration
st.set_page_config(page_title="Alwan's Meat Recipes", page_icon="🥩")

# 1. Load the Data
@st.cache_data
def load_data():
    df = pd.read_csv('alwans_recipe_spreadsheet - meat_codes.csv')
    return df

try:
    df = load_data()

    # Title and Branding
    st.title("🥩 Alwan's Recipe Finder")
    st.write("Select a cut of meat below to see our favorite simple recipes!")

    # 2. URL Parameter Support (For QR Codes)
    # This allows a QR code to link directly to a meat: e.g., yoursite.com/?meat=Whole+Chicken
    query_params = st.query_params
    default_index = 0
    
    if "meat" in query_params:
        meat_from_url = query_params["meat"]
        if meat_from_url in df['Name'].values:
            default_index = int(df[df['Name'] == meat_from_url].index[0])

    # 3. Dropdown Menu
    selected_meat = st.selectbox(
        "Choose your cut of meat:",
        options=df['Name'].tolist(),
        index=default_index
    )

    # 4. Display Recipes
    if selected_meat:
        # Get the row for the selected meat
        meat_data = df[df['Name'] == selected_meat].iloc[0]
        
        st.divider()
        st.header(f"Recipes for {selected_meat}")
        
        # Display Recipe 1
        st.subheader("Option 1")
        st.info(meat_data['Recipe 1'])
        
        # Display Recipe 2
        st.subheader("Option 2")
        st.success(meat_data['Recipe 2'])
        
        # Footer/Store Info
        st.divider()
        st.caption("Thank you for shopping at Alwan's! If you have any questions, ask our butchers.")

except FileNotFoundError:
    st.error("Error: The CSV file was not found. Please ensure 'alwans_recipe_spreadsheet - meat_codes.csv' is in the same folder as this app.")