-- MySQL; run with authorized read-only access to classicmodels.
SELECT COUNT(*) AS ratings,
       COUNT(DISTINCT customerNumber) AS rated_customers,
       COUNT(DISTINCT productCode) AS rated_products,
       SUM(CASE WHEN productRating IS NULL OR productRating NOT IN ('1','2','3','4','5') THEN 1 ELSE 0 END) AS invalid_ratings
FROM ratings;

SELECT SUM(CASE WHEN c.customerNumber IS NULL THEN 1 ELSE 0 END) AS missing_customers,
       SUM(CASE WHEN p.productCode IS NULL THEN 1 ELSE 0 END) AS missing_products
FROM ratings r
LEFT JOIN customers c ON c.customerNumber = r.customerNumber
LEFT JOIN products p ON p.productCode = r.productCode;

SELECT productRating, COUNT(*) AS frequency
FROM ratings
GROUP BY productRating
ORDER BY productRating;
