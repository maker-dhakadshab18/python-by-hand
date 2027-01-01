-- 1. make the table
create table expenses(
    id integer primary key,
    item varchar(20) not null,
    amount decimal not null,
    category varchar(20) not null);

-- 2. add your expenses
INSERT INTO expenses(item, amount,category) values ('chai',10,'food'),('jalebi',15,'food'),('poha',20,'food'),('pen',50,'writing');

-- 3. show all of them
select * from expenses;
