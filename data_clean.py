import pandas as pd

# getting all sheet names from the excel file to choose the required sheet
aws_excel_file = pd.ExcelFile("DataSet/AWS_Billing_Data.xlsx")
azure_excel_file = pd.ExcelFile("DataSet/Azur_Billing_Data.xlsx")

# reading the required sheet from the excel file
aws = pd.read_excel("DataSet/AWS_Billing_Data.xlsx", sheet_name = "Sheet4")  
azure = pd.read_excel("DataSet/Azur_Billing_Data.xlsx", sheet_name = "Sheet1")

# UNDERSTANDING THE DATASET :
Info_aws = aws.info()  # checking the information about the dataset
Desc_aws = aws.describe() # checking the statistical summary of the dataset
# -----has 7143 rows and 16 columns, and have null, duplicated values also

Info_azure = azure.info()  # checking the information about the dataset
Desc_azure = azure.describe() # checking the statistical summary of the dataset
# -----has 5121 rows and 11 columns, and have null, duplicated values also

# --------------------------------------Starting Data Cleaning with Handling Missing Values.

# DATA CLEANING :
# 1. Handling Missing Value
Col_Wise_Null_Values_Before = aws.isnull().sum() # City - 2, CustomerRegion - 1 
Null_Records_Before = aws[aws.isnull().any(axis=1)] # checking the rows with null values (1300,3222,6675)
aws["CustomerRegion"] = aws["CustomerRegion"].fillna("Karnataka") # filling the null value in CustomerRegion column with "Karnataka", Since Mysore is in Karnataka state and only one record is missing in CustomerRegion column.
aws.loc[aws["CustomerID"] == "Ka_Belagam_04", "City"] = "Belagam"  # filling the null value in City column with "Belagam", CustomerID Ka_Belagam_04 is from Belagam city.
aws.loc[aws["CustomerID"] == "Mh_Mumbai_01", "City"] = "Mumbai"  # filling the null value in City column with "Mumbai", CustomerID Mh_Mumbai_01 is from Mumbai city.
Null_Records_After = aws[aws.isnull().any(axis=1)] # checking the rows with null values after handling the missing values, should return empty dataframe.
Col_Wise_Null_Values_After = aws.isnull().sum() # All col 0

Col_Wise_Null_Values_Before_azure = azure.isnull().sum() # User_State = 1, User_ID = 1.
Null_Records_Before_azure = azure[azure.isnull().any(axis=1)]  #  3633, 3671
azure["User_ID"] = azure["User_ID"].ffill() # filling the null value in User_ID column with the previous value, since it is a unique identifier for each user.
azure.loc[azure["User_ID"] == "Ka_Ban_01", "User_State"] = "Karnataka"  # filling the null value in User_State column with "Karnataka", User_ID Ka_Ban_01 is from Karnataka state.
Col_Wise_Null_Values_After_azure = azure.isnull().sum() # All col 0


# 2. Handling Duplicated Values
Col_Wise_Duplicates_Before = aws[aws.duplicated()].count()
Duplicate_Records_Before = aws[aws.duplicated()] # checking the duplicated records (36, 5373, 6803)
aws = aws.drop_duplicates() # dropping the duplicated records from the dataset
Duplicate_Records_After = aws[aws.duplicated()] # checking the duplicated records after handling, should return empty dataframe.
Col_Wise_Duplicates_After = aws[aws.duplicated()].count()  # All col 0

Col_Wise_Duplicates_Before_azure = azure[azure.duplicated()].count() # 4 records
Duplicate_Records_Before_azure = azure[azure.duplicated()] # 12, 53, 118, 3691
azure = azure.drop_duplicates() # dropping the duplicated records from the dataset
Col_Wise_Duplicates_After_azure = azure[azure.duplicated()].count()  # All col 0

# 3. Handling Inconsistent Data 
# for col in aws.columns:
#     print(col, aws[col].unique())   # found all unique values in each column to check for inconsistent data.
    
# City has inconsistent data,
aws["City"] = aws["City"].str.strip().replace({
    "VijayPura": "VijayaPura", 
    "Hublii" : "Hubli",
    "Mysor" : "Mysore",
    "Vijaywad" : "Vijaywada",
    "Salm" : "Salem",
    "Hydrabad" : "Hyderabad"
})

Unique_City_After = aws["City"].unique()

# for col in azure.columns:
#     print(col, azure[col].unique())   # found all unique values in each column to check for inconsistent data.

azure["User_State"] = azure["User_State"].str.strip().replace({ "AndraPradesh" : "Andra Pradesh"})
verify_inconsistant_data = azure["User_State"].unique()  # checking the unique values in User_State column after handling inconsistent data.

# 4. Data Type Conversion and Formatting
# Data Type is perfect only need to change Date Format
aws_col_name = aws.columns.str.strip() # all column names
aws["DateStarted"] = pd.to_datetime(aws["DateStarted"])
aws["DateEnded"] = pd.to_datetime(aws["DateEnded"])

azure_col_name = azure.columns.str.strip() # all column names
azure["Period_Start_Date"] = pd.to_datetime(azure["Period_Start_Date"])
azure["Period_End_Date"] = pd.to_datetime(azure["Period_End_Date"])

# Saving the cleaned dataset to csv files
aws.to_csv("Cleaned_DataSet/AWS_Billing_Cleaned.csv", index=False)
azure.to_csv("Cleaned_DataSet/Azure_Billing_Cleaned.csv", index=False)



# user Details dataset cleaning
df=pd.read_excel("DataSet/User_Details.xlsx", sheet_name = "Sheet1")
df.drop_duplicates(inplace=True) # dropping the duplicated records from the dataset
df.to_csv("Cleaned_DataSet/User_Details_Cleaned.csv", index=False)
