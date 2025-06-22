import pandas as pd

def market_analysis(users: pd.DataFrame, orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:
    df_filtered = orders[(orders['order_date']>= '2019-01-01') &(orders['order_date']<= '2019-12-31')]
    df_filtered = df_filtered.groupby('buyer_id')['order_date'].count().reset_index()
    df1 = users.merge(df_filtered, left_on = 'user_id', right_on = 'buyer_id', how = 'left')
    df1 = df1.fillna(0)
    df1 = df1.rename(columns = {'user_id':'buyer_id','order_date':'orders_in_2019','buyer_id':'buyer_id1'})
    return df1[['buyer_id','join_date','orders_in_2019']]