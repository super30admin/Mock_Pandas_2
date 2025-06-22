import pandas as pd

def sales_analysis(product: pd.DataFrame, sales: pd.DataFrame) -> pd.DataFrame:
    df = product.merge(sales, on = 'product_id', how = 'left')
    df = df = df.groupby('product_id').filter(
    lambda x: x['sale_date'].min() >= pd.to_datetime('2019-01-01') and x['sale_date'].max() <= pd.to_datetime('2019-03-31'))
    return df[['product_id','product_name']].drop_duplicates()