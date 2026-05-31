# Knowledge Graph Coverage Checker for risKg

This module provides coverage testing for the Knowledge Graph infrastructure in risKg. It helps verify how many entities (files, meetings, agenda items, etc.) are reachable from some edge of the knowledge graph.

## Features

- Read-only coverage testing (no data modification)
- Graph traversal to find all reachable entities
- Coverage reporting by entity type and relationship type
- Support for edge-based reachability analysis
- Multiple output formats (text, JSON, CSV)

## Installation

The module is included in the risKg project. No additional installation is required.

## Usage

### Basic Usage

```python
from kg_coverage import CoverageChecker

# Connect to the database
conn = psycopg2.connect(
    host="localhost",
    database="riski_agentic",
    user="wiski",
    password="wiski"
)

# Initialize the coverage checker
checker = CoverageChecker(conn)

# Check coverage for all entities
coverage = checker.check_coverage()

# Check coverage by entity type
coverage_by_entity_type = checker.check_coverage(entity_types=['paper', 'person', 'meeting'])

# Check coverage by relationship type
coverage_by_relation_type = checker.check_coverage(relation_types=['dct:type', 'dct:subject'])

# Get coverage report (text format)
report = checker.get_coverage_report(format='text')

# Get coverage report (JSON format)
report = checker.get_coverage_report(format='json')

# Get coverage report (CSV format)
report = checker.get_coverage_report(format='csv')

# Get coverage report with output to file
report = checker.get_coverage_report(format='text', output_path='coverage_report.txt')

# Get reachability data
reachability = checker.check_reachability()

# Get edge-based reachability
edge_reachability = checker.check_reachability(start_entity_type='paper', start_entity_id=1)

# Close the database connection
conn.close()
```

### Command Line Usage

```bash
# Run the coverage checker example script
python3 src/kg_coverage/example.py

# The example script will output coverage data for all entities, coverage by entity type, coverage by relationship type, reachability data, and edge-based reachability data

# The example script will save the coverage report to coverage_report.txt
```

## API Documentation

### CoverageChecker Class

```python
class CoverageChecker(db_connection, max_depth=10, max_results=1000)
```

Initialize the coverage checker.

**Parameters:**
- `db_connection`: Database connection for reading knowledge graph data
- `max_depth`: Maximum depth for graph traversal. Default is 10
- `max_results`: Maximum number of results. Default is 1000

#### Methods

##### `get_coverage(entity_types=None, relation_types=None, start_entity_type=None, start_entity_id=None)`

Get coverage for knowledge graph.

**Parameters:**
- `entity_types`: List of entity types. Default is None (all entity types)
- `relation_types`: List of relationship types. Default is None (all relationship types)
- `start_entity_type`: Start entity type for edge-based reachability. Default is None
- `start_entity_id`: Start entity ID for edge-based reachability. Default is None

**Returns:**
- Dictionary containing coverage data

##### `get_reachability(start_entity_type=None, start_entity_id=None)`

Get reachability data for specific edge.

**Parameters:**
- `start_entity_type`: Start entity type for edge-based reachability. Default is None
- `start_entity_id`: Start entity ID for edge-based reachability. Default is None

**Returns:**
- Dictionary containing reachability data

##### `get_coverage_report(format='text', output_path=None)`

Get coverage report.

**Parameters:**
- `format`: Output format. Default is 'text'. Supported formats: 'text', 'json', 'csv'
- `output_path`: Output file path. Default is None (console output)

**Returns:**
- Coverage report string

##### `check_reachability(start_entity_type=None, start_entity_id=None)`

Check reachability for specific edge.

**Parameters:**
- `start_entity_type`: Start entity type for edge-based reachability. Default is None
- `start_entity_id`: Start entity ID for edge-based reachability. Default is None

**Returns:**
- Dictionary containing reachability data

##### `check_coverage(entity_types=None, relation_types=None, start_entity_type=None, start_entity_id=None)`

Check coverage for specific edge.

**Parameters:**
- `entity_types`: List of entity types. Default is None (all entity types)
- `relation_types`: List of relationship types. Default is None (all relationship types)
- `start_entity_type`: Start entity type for edge-based reachability. Default is None
- `start_entity_id`: Start entity ID for edge-based reachability. Default is None

**Returns:**
- Dictionary containing coverage data

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

This project is licensed under the MIT License.

## Contact

For support, please open an issue in the repository.

## Acknowledgments

This module was created for the risKg project.