import pandas as pd

def FixHospitalNames(hospital_name):
    isLimited = False; # F;ag used to signal if hospital name contains "Ltd"

    ## Replace each comma in hospital name with an empty string(Basically removing it)
    hospital_name = hospital_name.replace(",","")

    ## Split hospital strings into correct tokens
    tokenized_name_values = hospital_name.split()

    if "Ltd" in tokenized_name_values:
        ## Remove string "Ltd" in hospital name 
        tokenized_name_values.remove("Ltd")  
        isLimited = True

    # Check for "and" in hospital names
    if "and" in tokenized_name_values:
        ## Remove string "and" in hospital name 
        tokenized_name_values = [token for token in tokenized_name_values if token.lower() != "and"] ## Exclude all "and" tokens(Basically removing "and")

    # Insert "and" into correct order of hospital name(second to last)
    if len(tokenized_name_values) > 1:
        # Add string "and" to second to last index of list 
        tokenized_name_values.insert(len(tokenized_name_values) - 1, "and") # add "And" to len - 2 index to fix names

    if isLimited == True:
        tokenized_name_values.append("Ltd")
        isLimited = False

    CombinedFixedString = " ".join(tokenized_name_values)

    return CombinedFixedString
    
def ConvertDtypes(read_csv):
    ## Change Whole Numbers to Integers
    read_csv["Room Number"] = pd.to_numeric(read_csv["Room Number"])
    read_csv["Age"] = pd.to_numeric(read_csv["Age"])

     ## Change String Values
    read_csv["Name"] = read_csv["Name"].astype("string")
    read_csv["Gender"] = read_csv["Gender"].astype("string")
    read_csv["Blood Type"] = read_csv["Blood Type"].astype("string")
    read_csv["Medical Condition"] = read_csv["Medical Condition"].astype("string")
    read_csv["Doctor"] = read_csv["Doctor"].astype("string")
    read_csv["Hospital"] = read_csv["Hospital"].astype("string")

    #### Fix Date Objects
    read_csv["Discharge_Date_Fixed"] = pd.to_datetime(read_csv["Discharge Date"],yearfirst=True)
    read_csv["Date of Admission"] = pd.to_datetime(read_csv["Date of Admission"],yearfirst=True)
    # print(f"Changed Dataframe:\n{read_csv.info()}")

    return read_csv

def main():
    read_csv = pd.read_csv("healthcare_dataset.csv")

    #### Reading Test 
    ## Print First 15 Values in Dataframe
    # print(f"File Contents:\n{read_csv.head(15)}")

########################################################################################################################################
    
    #### Explore Dataframe
    ## Describe Dataframe
    # print(f"Dataset Descrition:\n{read_csv.describe()}")
    # print("\n")

    ## Information About Dataframe
    # print(f"Dataset Info:")
    # print(read_csv.info())
    # print("\n")

    #### Identify Bad Data
    ## Count NA Values
    # print(f"NA/NULL Values Count:\n{pd.isna(read_csv).sum().sum()}")

    ## Count Null Values
    # print(f"Null Values Count:\n{read_csv.isnull().sum().sum()}")

########################################################################################################################################
    #### Observations About Data in Dataframe:
    """
        # Convert column types from objects to correct data types(Ex. Name(object) -> Name(string))
        # Patient names have weird capililization issue(DONE)
        # Some insurances are merged words. (Ex. UnitedHealthcare is one word(DONE)
        # Date values are objects, needs to be converted to date and time objects(Date of Admission and Discharge Date)(DONE)
        # Fix hospital names(Ex. "Powell Robinson and Valdez", "and Howell Brooks, Rogers")
    """

    #### Convert data types
    FixedDF = ConvertDtypes(read_csv)

    #### Fix Capitalization Issues
    ## Lambda Function used here to standardize name values
    # FixedDF["Corrected_Names"] = FixedDF["Name"].apply(lambda x: x.lower())
    # print(f"Changed Dataframe:\n{FixedDF}")
   
    #### Fix Merged Insurance Provider Names
    # uniqueInsuranceProviders = FixedDF["Insurance Provider"].unique()
    # print(f"Unique Insurance Names:{uniqueInsuranceProviders}")
    # FixedDF["Corrected_Insurance_Provider"] = FixedDF["Insurance Provider"].apply(lambda y: "United Healthcare" if y.startswith("UnitedHealthcare") else y)
    # print(f"Changed Dataframe:\n{FixedDF}")

    #### Investigating Hospital name called henry sons, sons henry, and Henry and Sons
    print(f"Check Dataframe:\n{FixedDF[FixedDF["Hospital"].str.contains("Henry") & FixedDF["Hospital"].str.contains("Sons")]["Hospital"]}")

    ## Conclusion After Invesitgation: These appear to be the same hospital names but with different variations of miss order with some ending in an and which is cleaned in FixHospital Function
    ## Since the current data doesnt have a columns called hospital id,address, city or anything that can help seperate each value into different values, instead I normalize the data to one Hospital(Henry Sons)
    
    ## Bad Hospital Names Ex.
    """
        1. Henry, Sons and
        2. and, Henry Sons 
        3. ,and Henry Sons 
        4. , Henry Sons and

    """  

    #### Remove random punctuation in hospital names and errors in grammar
    print(f"Hospital Names Unqiue: \n{FixedDF["Hospital"].unique()}\n")
    ## Assign Fixed Hospital Names to Hospital Names
    FixedDF["Hospital"] = FixedDF["Hospital"].apply(FixHospitalNames)
    # print(f"Data FIxed:\n{FixedDF["Hospital"]}\n")
    FixedDF.to_csv("hospital_names_output.csv", sep=",")


if __name__ == "__main__":
    main()