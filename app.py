import streamlit as st
import pandas as pd
import io

def main():
    st.set_page_config(page_title="Excel Grouper", layout="centered")
    
    st.title("Excel Grouping Tool")
    
    st.write("Upload an Excel file, select a column, and download a grouped Excel file.")

    uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])

    if uploaded_file is not None:
        try:
            # Read the Excel file
            df = pd.read_excel(uploaded_file)
            
            st.subheader("Data Preview")
            st.dataframe(df.head())

            # Get columns
            columns = df.columns.tolist()
            
            if not columns:
                st.error("The uploaded file has no columns.")
                return

            # Let user select a column to group by. 
            selected_column = st.selectbox("Select a column to group by:", columns)

            if selected_column:
                # Get unique values for the selected column
                unique_values = df[selected_column].unique()
                
                # Let user select specific values to include
                selected_values = st.multiselect(
                    f"Select values from '{selected_column}' to include (others will be discarded):",
                    options=unique_values,
                    default=None # Start with none selected, or unique_values if we wanted all by default
                )

                if st.button("Group and Process"):
                    if not selected_values:
                        st.warning("Please select at least one value to generate sheets.")
                    else:
                        with st.spinner("Processing..."):
                            # Create a bytes buffer for the output file
                            output = io.BytesIO()
                            
                            # Use XlsxWriter as the engine
                            with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
                                # Loop through ONLY the selected values
                                for value in selected_values:
                                    # Filter data
                                    subset_df = df[df[selected_column] == value]
                                    
                                    # Create valid sheet name (Excel limits: 31 chars, no invalid chars)
                                    sheet_name = str(value)[:31] 
                                    # Further sanitation could be added for chars like : \ / ? * [ ]
                                    invalid_chars = [':', '\\', '/', '?', '*', '[', ']']
                                    for char in invalid_chars:
                                        sheet_name = sheet_name.replace(char, '')
                                        
                                    if not sheet_name:
                                        sheet_name = "Sheet" # Fallback if name becomes empty

                                    subset_df.to_excel(writer, index=False, sheet_name=sheet_name)
                            
                            # Important: seek to start
                            output.seek(0)
                            
                            st.success("Processing complete!")
                            
                            st.download_button(
                                label="Download Grouped Excel File",
                                data=output,
                                file_name="grouped_data.xlsx",
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )

        except Exception as e:
            st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
