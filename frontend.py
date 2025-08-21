<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF--8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sales Dashboard</title>
    <style>
        /* Basic CSS for styling */
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f4f7f6;
            color: #333;
        }
        h1 {
            color: #2c3e50;
            text-align: center;
        }
        table {
            width: 80%;
            margin: 20px auto;
            border-collapse: collapse;
            box-shadow: 0 2px 15px rgba(0,0,0,0.1);
            background-color: white;
        }
        th, td {
            padding: 12px 15px;
            border: 1px solid #ddd;
            text-align: left;
        }
        thead {
            background-color: #3498db;
            color: #ffffff;
        }
        tbody tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        .container {
            max-width: 1000px;
            margin: auto;
        }
    </style>
</head>
<body>

    <div class="container">
        <h1>Sales Report for 2023</h1>
        <table id="sales-table">
            <thead>
                <tr>
                    <th>Customer Name</th>
                    <th>Product Name</th>
                    <th>Quantity</th>
                    <th>Price</th>
                    <th>Total Sales</th>
                </tr>
            </thead>
            <tbody id="sales-data">
                </tbody>
        </table>
    </div>

    <script>
        // JavaScript to fetch and display data
        document.addEventListener('DOMContentLoaded', function() {
            // API endpoint URL from our Flask backend
            const apiUrl = 'http://127.0.0.1:5000/api/sales/2023';

            fetch(apiUrl)
                .then(response => {
                    if (!response.ok) {
                        throw new Error(`HTTP error! Status: ${response.status}`);
                    }
                    return response.json();
                })
                .then(data => {
                    const tableBody = document.getElementById('sales-data');
                    
                    // Clear existing rows (e.g., a "loading..." message)
                    tableBody.innerHTML = '';
                    
                    // Check if data is empty
                    if (data.length === 0) {
                        tableBody.innerHTML = '<tr><td colspan="5" style="text-align:center;">No sales data found for 2023.</td></tr>';
                        return;
                    }

                    // Populate the table with data
                    data.forEach(sale => {
                        let row = tableBody.insertRow();
                        row.insertCell(0).textContent = sale.customer_name;
                        row.insertCell(1).textContent = sale.product_name;
                        row.insertCell(2).textContent = sale.quantity;
                        // Format price to currency
                        row.insertCell(3).textContent = `$${parseFloat(sale.price).toFixed(2)}`;
                        row.insertCell(4).textContent = `$${parseFloat(sale.total_sales).toFixed(2)}`;
                    });
                })
                .catch(error => {
                    console.error('Error fetching sales data:', error);
                    const tableBody = document.getElementById('sales-data');
                    tableBody.innerHTML = `<tr><td colspan="5" style="text-align:center; color:red;">Failed to load data. Is the backend server running?</td></tr>`;
                });
        });
    </script>
</body>
</html><div class="container">
    <h1>Sales Report for 2023</h1>
    <table id="sales-table">
        <thead>
            <tr>
                <th>Customer Name</th>
                <th>Product Name</th>
                <th>Quantity</th>
                <th>Price</th>
                <th>Total Sales</th>
            </tr>
        </thead>
        <tbody id="sales-data">
            </tbody>
    </table>
</div>

<script>
    // JavaScript to fetch and display data
    document.addEventListener('DOMContentLoaded', function() {
        // API endpoint URL from our Flask backend
        const apiUrl = 'http://127.0.0.1:5000/api/sales/2023';

        fetch(apiUrl)
            .then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP error! Status: ${response.status}`);
                }
                return response.json();
            })
            .then(data => {
                const tableBody = document.getElementById('sales-data');
                
                // Clear existing rows (e.g., a "loading..." message)
                tableBody.innerHTML = '';
                
                // Check if data is empty
                if (data.length === 0) {
                    tableBody.innerHTML = '<tr><td colspan="5" style="text-align:center;">No sales data found for 2023.</td></tr>';
                    return;
                }

                // Populate the table with data
                data.forEach(sale => {
                    let row = tableBody.insertRow();
                    row.insertCell(0).textContent = sale.customer_name;
                    row.insertCell(1).textContent = sale.product_name;
                    row.insertCell(2).textContent = sale.quantity;
                    // Format price to currency
                    row.insertCell(3).textContent = `$${parseFloat(sale.price).toFixed(2)}`;
                    row.insertCell(4).textContent = `$${parseFloat(sale.total_sales).toFixed(2)}`;
                });
            })
            .catch(error => {
                console.error('Error fetching sales data:', error);
                const tableBody = document.getElementById('sales-data');
                tableBody.innerHTML = `<tr><td colspan="5" style="text-align:center; color:red;">Failed to load data. Is the backend server running?</td></tr>`;
            });
    });
</script>
