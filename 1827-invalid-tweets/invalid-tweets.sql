# Write your MySQL query statement below
select tweet_id from Tweets where content NOT LIKE '%[^a-zA-Z0-9! ]%'
  AND content <> '' and char_length(content)>15;