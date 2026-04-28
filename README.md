# pwbi-dw-first-project
First project of Power BI and the continuation of my previous Data Warehouse project.



## Creation of new columns

This is the explanation of the new columns created especifically for Power BI:

* Total revenue - gold fact_sales:
I created this column to show the revenue for x products and create complex views, this is the code I used to creat it with DAX:

```
total_revenue = ('gold fact_sales'[sales] * 'gold fact_sales'[quantity]) - (RELATED('gold dim_products'[product_cost]) * 'gold fact_sales'[quantity])
```

## Notes
* I chosed to not use a map in the 'Overview' section mostly because the actual dataset only has 7 values distinct, so I thought it was better user experience if we have bar charts instead of a map with only 6 countries.
![alt text](image.png)