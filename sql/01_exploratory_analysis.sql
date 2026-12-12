SELECT 
    Gender,
	COUNT(Gender) as TotalCount ,
	COUNT(Gender) * 100.0 / (Select Count (*) from stg_Churn ) AS Percentage
FROM stg_Churn
GROUP BY Gender;

SELECT
    Contract,
    COUNT(*) AS TotalCount,
    COUNT(*) * 100.0 / (SELECT COUNT(*) FROM stg_Churn) AS Percentage
FROM stg_Churn
GROUP BY Contract;

SELECT Customer_Status, Count(Customer_Status) as TotalCount, Sum(Total_Revenue) as TotalRev,
Sum(Total_Revenue) / (Select sum(Total_Revenue) from stg_Churn) * 100  as RevPercentage
from stg_Churn
Group by Customer_Status

SELECT
    State,
    COUNT(*) AS TotalCount,
    COUNT(*) * 100.0 / (SELECT COUNT(*) FROM stg_Churn) AS Percentage
FROM stg_Churn
GROUP BY State
ORDER BY Percentage DESC;