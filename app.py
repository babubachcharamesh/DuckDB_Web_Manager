from flask import Flask, render_template_string
import duckdb
import os

app = Flask(__name__)

# List of your 3 DuckDB database files
DATABASES = [
    'sales_db.duckdb',
    'inventory_db.duckdb',
    'analytics_db.duckdb'
]

# HTML + CSS Template (embedded in Python)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DuckDB Explorer - 3 Databases, 9 Tables, 27 Rows</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f0f2f5;
            color: #333;
            margin: 0;
            padding: 20px;
        }
        h1 {
            text-align: center;
            color: #2c3e50;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .database-card {
            background: white;
            border-radius: 12px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.1);
            margin: 30px 0;
            overflow: hidden;
        }
        .db-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            font-size: 1.5em;
            font-weight: bold;
        }
        .tables-container {
            padding: 20px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
        }
        .table-card {
            border: 1px solid #ddd;
            border-radius:  8px;
            overflow: hidden;
            background: #fafafa;
        }
        .table-title {
            background: #34495e;
            color: white;
            padding: 12px;
            font-weight: bold;
            font-size: 1.1em;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
        }
        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        th {
            background: #f8f9fa;
            font-weight: 600;
            color: #2c3e50;
        }
        tr:hover {
            background: #f1f3f5;
        }
        .footer {
            text-align: center;
            margin-top: 50px;
            color: #777;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>DuckDB Database Explorer</h1>
        <p style="text-align:center; color:#555;">Showing all 3 databases • 9 tables • 27 sample records</p>

        {% for db_info in databases %}
        <div class="database-card">
            <div class="db-header">
                {{ db_info.name }} 
                <span style="font-size:0.7em; opacity:0.9;">({{ db_info.path }})</span>
            </div>
            <div class="tables-container">
                {% for table in db_info.tables %}
                <div class="table-card">
                    <div class="table-title">{{ table.name }}</div>
                    <table>
                        <thead>
                            <tr>
                                {% for col in table.columns %}
                                <th>{{ col }}</th>
                                {% endfor %}
                            </tr>
                        </thead>
                        <tbody>
                            {% for row in table.data %}
                            <tr>
                                {% for value in row %}
                                <td>{{ value }}</td>
                                {% endfor %}
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
                {% endfor %}
            </div>
        </div>
        {% endfor %}

        <div class="footer">
            Total: 3 Databases • 9 Tables • 27 Records Displayed<br>
            Powered by DuckDB + Flask + Python
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    databases_info = []

    for db_path in DATABASES:
        if not os.path.exists(db_path):
            continue

        con = duckdb.connect(database=db_path, read_only=True)
        tables = con.execute("SHOW TABLES").fetchall()
        table_data = []

        for (table_name,) in tables:
            # Get column names
            columns = [desc[0] for desc in con.execute(f"DESCRIBE {table_name}").description]
            # Get 3 sample rows
            rows = con.execute(f"SELECT * FROM {table_name} LIMIT 3").fetchall()
            table_data.append({
                'name': table_name,
                'columns': columns,
                'data': rows
            })
        con.close()

        databases_info.append({
            'name': os.path.basename(db_path),
            'path': os.path.abspath(db_path),
            'tables': table_data
        })

    return render_template_string(HTML_TEMPLATE, databases=databases_info)

if __name__ == '__main__':
    print("Starting DuckDB Web Explorer...")
    print("Make sure these files exist in the same folder:")
    for db in DATABASES:
        print(f"   - {db}" + (" - OK" if os.path.exists(db) else " - MISSING!"))
    print("\nOpen your browser to: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)