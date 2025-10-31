import pandas as pd

df_influence = pd.read_csv('E:/SQL/coffeeking top user effection analysis/CSV/top influence/influence_of_top8.7%_user.csv')
df_long = df_influence.melt(
    id_vars=['state'],
    value_vars=['top_review_count', 'friend_review_count', 'other_review_count'],
    var_name='review_type',
    value_name='review_count'
)
df_long.to_csv("E:/SQL/coffeeking top user effection analysis/CSV/influence_long_format.csv", index=False)