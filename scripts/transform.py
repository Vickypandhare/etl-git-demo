def transform_data(df):
    # aggregate total sales by product
    result = df.groupby("product")["amount"].sum().reset_index()
    print("Transformed Data:")
    print(result)
    return result

