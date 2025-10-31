import pymysql as sql
import pandas as pd

# 連線設定

conn = sql.connect(
    user='root',
    host='localhost',
    password='1231',
    database='coffeeking'
)


# 抓取所有 user 資料
query_users = f"""
select 
user_id,
(friends_count + fans) AS effect_people
from user
order by effect_people desc
;
"""

df_users = pd.read_sql(query_users, conn)
print(f"all user read successfully, total{len(df_users)}person")

top_percent = 0.05
# top user loop分離出確認高影響力分水嶺
while top_percent<=0.15:

    top_count = int(len(df_users) * top_percent)
    top_user_list = df_users['user_id'].head(top_count).tolist()
    print(f"top{top_percent*100}% user, total{len(top_user_list)} person")


    # 建立 top user table

    clean_top_table = f"drop table if exists top_user;"
    create_top_table = f"""
    create table top_user (
    user_id VARCHAR(50) primary key
    )
    ;
    """
    insert_top_user = f"insert into top_user (user_id) values (%s);"

    with conn.cursor() as cursor:
        cursor.execute(clean_top_table)
        cursor.execute(create_top_table)
        cursor.executemany(insert_top_user, [(uid,) for uid in top_user_list])
        cursor.execute("create index idx_user_id on top_user(user_id);")
        conn.commit()

    temp_table_length = pd.read_sql("select count(*) AS user_length from top_user;", conn)
    print(f"table 建立成功，共 {temp_table_length['user_length'].iloc[0]} 筆 top user")

    # 主查詢
    main_query = f"""
    with top_review as(
    select 
    b.state, 
    count(r.review_id) AS top_review_count
    from review r
    join business b using(business_id)
    join top_user top using(user_id)
    where 
    b.categories like '%coffee%' and
    b.state in ('PA','FL','LA','TN','MO','IN','CA','NV','AZ','NJ')
    group by b.state
    ),

    friend_review as (
    select 
    b.state, 
    count(distinct r.user_id) as friend_review_count
    from review r
    join business b using(business_id)
    join user_friend uf on r.user_id = uf.friend_id
    join top_user top on top.user_id = uf.user_id
    where 
    b.categories like '%coffee%' and
    b.state in ('PA','FL','LA','TN','MO','IN','CA','NV','AZ','NJ')
    group by b.state
    ),

    total_review as(
    select 
    state,
    SUM(review_count) AS total_review_count
    from business
    where 
    categories like '%coffee%' and 
    state in ('PA','FL','LA','TN','MO','IN','CA','NV','AZ','NJ')
    group by state
    )

    select
    t.state,
    t.total_review_count,
    top.top_review_count,
    f.friend_review_count,
    (t.total_review_count-top.top_review_count-f.friend_review_count) as other_review_count
    from total_review t
    join top_review top using(state)
    join friend_review f using(state)
    order by t.state asc
    ;
    """
    df_main_query = pd.read_sql(main_query, conn)
    print("reviews by state query done.")

    # 8️⃣ 輸出 CSV
    output_path = f"E:/SQL/coffeeking top user effection analysis/CSV/influence_of_top{top_percent*100}%_user.csv"
    df_main_query.to_csv(output_path,index=False)
    print(f"top{int(top_percent*100)}% user CSV saved successfully.")
    print(f"path:{output_path}")

    top_percent+=0.001

    if top_percent > 0.15: 
        break

conn.close()
print("""Temporary table dropped and connection closed.
      all query done!""")
