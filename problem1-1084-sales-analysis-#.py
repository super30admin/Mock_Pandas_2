import pandas as pd

def sales_analysis(product: pd.DataFrame, sales: pd.DataFrame) -> pd.DataFrame:

    df = sales.groupby("product_id").agg(
        min_date = ('sale_date',"min"),
        max_date = ('sale_date',"max"),
    ).reset_index()

    df = df[(df['min_date']>='2019-01-01') & (df['max_date'] <='2019-03-31')]
    products_sold = df.merge(product, on='product_id' , how='inner')
    return products_sold[['product_id','product_name']]