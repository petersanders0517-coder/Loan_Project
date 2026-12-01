import os
from pathlib import Path
import pandas as pd
import numpy as np

"Processes and reads AQI_Data CSV"
def load_csv(file_path):
    """
    Returns a dataframe from the CSV file called. 
    
    Parameters:
    File_path: The filepath in which the CSV file is located.
    If no file is found error ("Error: File Not Found will be shown)
    All Other Failures to load the file will show error ("Unexpected error: {error})
    """
    try:
        file_path = pd.read_csv(file_path)
        return file_path
    except FileNotFoundError:
        print("Error: File Not Found")
    except Exception as e:
        print("Unexpected error: {}".format(e))

