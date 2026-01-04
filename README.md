# Excel Grouping Tool

A simple yet powerful Streamlit application that allows users to upload an Excel file, select a specific column, choose specific values from that column to filter by, and generate a new Excel file where data is grouped into separate sheets based on the selected values.

## Features

-   **Excel File Upload**: Supports `.xlsx` and `.xls` formats.
-   **Data Preview**: Quickly view the first few rows of your uploaded data.
-   **Dynamic Column Selection**: Automatically lists available columns for grouping.
-   **Value Filtering**: Interactive multi-select box with search functionality to choose exactly which groups (e.g., Factories, Products) you want to include.
-   **Smart Grouping**: Creates a separate sheet for each selected value.
-   **Easy Download**: One-click download of the processed Excel file.

## Prerequisites

-   Python 3.7 or higher
-   pip (Python package installer)

## Installation

1.  Clone or download this repository.
2.  Navigate to the project directory.
3.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Run the application:

    ```bash
    streamlit run app.py
    ```

2.  The app will open in your web browser (usually at `http://localhost:8501`).

3.  **Step-by-Step:**
    *   **Upload**: Click "Browse files" to upload your raw Excel data.
    *   **Select Column**: Choose the column you want to group by (e.g., "Factory_Name").
    *   **Select Values**: A multi-select box will appear. Type or click to select specific values (e.g., "Godrej", "Apple"). Unselected values (e.g., "Samsung") will be excluded.
    *   **Process**: Click "Group and Process".
    *   **Download**: Click the "Download Grouped Excel File" button to save your new file.

## Project Structure

-   `app.py`: The main Streamlit application script.
-   `requirements.txt`: Python package dependencies.
-   `README.md`: This documentation file.
