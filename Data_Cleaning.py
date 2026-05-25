import pandas as pd

#reading the excel file
df = pd.read_excel(r"C:\Users\ACER\Downloads\Customer Call List.xlsx")

#removing duplicates
df = df.drop_duplicates()

#dropping unwanted column
df = df.drop(columns = "Not_Useful_Column")

#cleaning last name column
df["Last_Name"] = df["Last_Name"].str.strip("123._/")

#cleaning phone number
df["Phone_Number"] = df["Phone_Number"].str.replace(
    '[^a-zA-Z0-9]',
    '',
    regex = True
)

#converting to string
df["Phone_Number"] = df["Phone_Number"].astype(str)

#formatting phone number
df["Phone_Number"] = df["Phone_Number"].apply(
    lambda x: x[0:3] + '-' + x[3:6] + '-' + x[6:10]
    if len(x) >= 10 else ''
)

#removing wrong values
df["Phone_Number"] = df["Phone_Number"].replace('nan--','')
df["Phone_Number"] = df["Phone_Number"].replace('Na--','')
df["Phone_Number"] = df["Phone_Number"].replace('N/a','')

#splitting address column
df[["Street_Address","State","Zip_code"]] = df["Address"].str.split(
    ',',
    n = 2,
    expand = True
)

#cleaning yes and no values
df["Paying Customer"] = df["Paying Customer"].replace({
    "Yes":"Y",
    "No":"N"
})

df["Do_Not_Contact"] = df["Do_Not_Contact"].replace({
    "Yes":"Y",
    "No":"N",
    "N/a":""
})

#filling null values
df = df.fillna('')

#removing rows where customer dont want contact
for x in df.index:

    if df.loc[x,"Do_Not_Contact"] == 'Y':
        df.drop(x,inplace = True)

#removing rows where phone number is empty
for x in df.index:

    if df.loc[x,"Phone_Number"] == '':
        df.drop(x,inplace = True)

#resetting index
df = df.reset_index(drop = True)

print(df)

#saving cleaned file
df.to_excel(
    r"C:\Users\ACER\Downloads\Cleaned_Customer_Call_List.xlsx",
    index = False
)