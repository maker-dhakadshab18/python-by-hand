-- 1. all food expenses
SELECT * FROM expenses WHERE category = 'food';

-- 2. the three biggest, biggest first
SELECT * FROM expenses ORDER BY amount DESC LIMIT 3;

-- 3. row 1 now costs 20
UPDATE expenses SET amount = 20 WHERE id = 1;

-- 4. delete row 4
DELETE FROM expenses WHERE id = 4;
