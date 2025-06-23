import pandas as pd

def market_analysis(users: pd.DataFrame, orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:

    df = orders[(orders['order_date'] >= '2019-01-01') & (orders['order_date'] <= '2019-12-31')]
    df = users.merge(df, left_on='user_id' , right_on ='buyer_id' , how='left')
    df = df[['user_id','join_date','item_id']]
    df1 = df.groupby(["user_id","join_date"])['item_id'].count().reset_index(name='orders_in_2019')
    return df1.rename(columns={"user_id":"buyer_id"})