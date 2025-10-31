import pymysql as sql
import pandas as pd

# 連接SQL
conn = sql.connect(
    user='root',
    host='localhost',
    password='1231',
    database='coffeeking'
)


#取 User list (SQL指令)
query_top_users = '''
select 
user_id,
(friends_count + fans) as effect_people
from user
order by effect_people desc
; 
'''

#讀取top_users
df_users = pd.read_sql(query_top_users, conn)
print("top users read successfully")

#分離出前20%使用者至list
top_user_list = df_users['user_id'].head(int(len(df_users)*0.087)).tolist()
print(f"top 8.5% user separate successfully length({len(top_user_list)})")

#清理 table (SQL指令)
clean_temp_table = f"""
drop table if exists top_87_user;
"""
#新增一個table作為下一層選的條件 (SQL指令)
create_temp_table = f"""
create table top_87_user(
user_id varchar(50) primary key
);
"""
#插入top user到 table (SQL指令)
insert_top_user = f"""
insert into top_87_user (user_id) value(%s)
"""
with conn.cursor() as cursor:

    #執行新增一個 table
    cursor.execute(create_temp_table)
    #執行#插入top user到 table
    cursor.executemany(insert_top_user, [(uid,) for uid in top_user_list])
    conn.commit()

temp_table_length = pd.read_sql(f"""select count(user_id) as user_length from top_87_user;""", conn)
print(f"""
     table create successfully
    length : {temp_table_length['user_length'].iloc[0]}""")

#取每個 User 的 review star + friends average star (SQL指令)
query_avg_star = f"""
with 
top_user_avg_stars as (
    select
    b.business_id,
    avg(r.stars) as top_user_avg_stars
    from review r
    join business b using(business_id)
    join top_87_user using(user_id)
    where
    b.categories like '%coffee%'
    group by b.business_id
),
friend_avg_stars as (
    select
    b.business_id,
    avg(r.stars) as friend_avg_stars
    from review r
    join business b using(business_id)
    join user_friend uf on uf.friend_id = r.user_id
    join top_87_user top87 on uf.user_id = top87.user_id
    where 
    b.categories like '%coffee%'
    group by b.business_id
)

select 
b.business_id,
b.stars as coffee_shop_star,
top.top_user_avg_stars,
fri.friend_avg_stars
from business b
join top_user_avg_stars as top using(business_id)
join friend_avg_stars as fri using(business_id)
;
"""

#讀取query_avg_star 
df_review = pd.read_sql(query_avg_star, conn)

#輸出CSV
df_review.to_csv("E:/SQL/coffeeking top user effection analysis/CSV/top user and friends avg star.csv", index=False)
print("CSV saved.")

with conn.cursor() as cursor:
    cursor.execute(clean_temp_table)
    conn.commit()

conn.close()
