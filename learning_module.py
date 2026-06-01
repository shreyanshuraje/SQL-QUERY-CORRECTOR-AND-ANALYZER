def get_learning_topics():
    """Returns a dictionary of SQL learning topics."""
    return {
        "SELECT": {
            "title": "SELECT Statement",
            "description": "The SELECT statement is used to select data from a database. The data returned is stored in a result table, called the result-set.",
            "syntax": "SELECT column1, column2, ...\nFROM table_name;",
            "example": "SELECT CustomerName, City FROM Customers;"
        },
        "INSERT": {
            "title": "INSERT INTO Statement",
            "description": "The INSERT INTO statement is used to insert new records in a table.",
            "syntax": "INSERT INTO table_name (column1, column2, column3, ...)\nVALUES (value1, value2, value3, ...);",
            "example": "INSERT INTO Customers (CustomerName, ContactName, Address, City, PostalCode, Country)\nVALUES ('Cardinal', 'Tom B. Erichsen', 'Skagen 21', 'Stavanger', '4006', 'Norway');"
        },
        "UPDATE": {
            "title": "UPDATE Statement",
            "description": "The UPDATE statement is used to modify the existing records in a table.",
            "syntax": "UPDATE table_name\nSET column1 = value1, column2 = value2, ...\nWHERE condition;",
            "example": "UPDATE Customers\nSET ContactName = 'Alfred Schmidt', City= 'Frankfurt'\nWHERE CustomerID = 1;"
        },
        "DELETE": {
            "title": "DELETE Statement",
            "description": "The DELETE statement is used to delete existing records in a table.",
            "syntax": "DELETE FROM table_name WHERE condition;",
            "example": "DELETE FROM Customers WHERE CustomerName='Alfreds Futterkiste';"
        },
        "JOIN": {
            "title": "JOINs (INNER, LEFT, RIGHT, FULL)",
            "description": "A JOIN clause is used to combine rows from two or more tables, based on a related column between them.",
            "syntax": "SELECT column_name(s)\nFROM table1\nINNER JOIN table2\nON table1.column_name = table2.column_name;",
            "example": "SELECT Orders.OrderID, Customers.CustomerName, Orders.OrderDate\nFROM Orders\nINNER JOIN Customers ON Orders.CustomerID=Customers.CustomerID;"
        },
        "GROUP BY": {
            "title": "GROUP BY Statement",
            "description": "The GROUP BY statement groups rows that have the same values into summary rows, like 'find the number of customers in each country'.",
            "syntax": "SELECT column_name(s)\nFROM table_name\nWHERE condition\nGROUP BY column_name(s)\nORDER BY column_name(s);",
            "example": "SELECT COUNT(CustomerID), Country\nFROM Customers\nGROUP BY Country;"
        },
        "HAVING": {
            "title": "HAVING Clause",
            "description": "The HAVING clause was added to SQL because the WHERE keyword cannot be used with aggregate functions.",
            "syntax": "SELECT column_name(s)\nFROM table_name\nWHERE condition\nGROUP BY column_name(s)\nHAVING condition\nORDER BY column_name(s);",
            "example": "SELECT COUNT(CustomerID), Country\nFROM Customers\nGROUP BY Country\nHAVING COUNT(CustomerID) > 5;"
        },
        "ORDER BY": {
            "title": "ORDER BY Keyword",
            "description": "The ORDER BY keyword is used to sort the result-set in ascending or descending order.",
            "syntax": "SELECT column1, column2, ...\nFROM table_name\nORDER BY column1, column2, ... ASC|DESC;",
            "example": "SELECT * FROM Customers\nORDER BY Country DESC;"
        }
    }
