SELECT id,UPPER(TRIM(' '||name||' ')) AS normalized FROM employees ORDER BY id;
