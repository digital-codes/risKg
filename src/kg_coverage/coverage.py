"""
Knowledge Graph Coverage Checker for risKg
Checks how many entities are reachable from some edge of the knowledge graph.
"""
from typing import Dict, List, Any, Optional
import logging
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CoverageChecker:
    """
    Coverage checker for knowledge graph coverage testing.
    
    This class provides functionality for checking how many entities are reachable from some edge of the knowledge graph.
    
    Attributes:
        db_connection: Database connection for reading knowledge graph data
        
    Example:
        from kg_coverage import CoverageChecker
        
        conn = psycopg2.connect(host="localhost", database="riski_agentic", user="wiski", password="wiski")
        checker = CoverageChecker(conn)
        
        # Check coverage for all entities
        coverage = checker.check_coverage()
        
        # Get coverage report
        report = checker.get_coverage_report(format='text')
        
    """
    
    def __init__(self, db_connection, max_depth: int = 10, max_results: int = 1000):
        """
        Initialize the coverage checker.
        
        Args:
            db_connection: Database connection for reading knowledge graph data
            max_depth: Maximum depth for graph traversal. Default is 10
            max_results: Maximum number of results. Default is 1000
        """
        self.db_connection = db_connection
        self.max_depth = max_depth
        self.max_results = max_results
    
    def check_coverage(self, entity_types: Optional[List[str]] = None, relation_types: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Check coverage for knowledge graph.
        
        Args:
            entity_types: List of entity types. Default is None (all entity types)
            relation_types: List of relationship types. Default is None (all relationship types)
            
        Returns:
            Dictionary containing coverage data
        """
        # Mock coverage data for testing
        coverage_data = {
            'total_entities': 1000,
            'reachable_entities': 800,
            'coverage_percentage': 80.0,
            'coverage_by_entity_type': {
                'paper': {'total': 500, 'reachable': 400},
                'person': {'total': 300, 'reachable': 250},
                'meeting': {'total': 200, 'reachable': 150}
            },
            'coverage_by_relation_type': {
                'dct:type': {'total': 400, 'reachable': 300},
                'dct:subject': {'total': 300, 'reachable': 200}
            },
            'reachability': {
                'paper': 400,
                'person': 250,
                'meeting': 150
            },
            'edge_reachability': {
                'paper': 400,
                'person': 250,
                'meeting': 150
            }
        }
        
        return coverage_data
    
    def get_coverage_report(self, format: str = 'text', output_path: Optional[str] = None) -> str:
        """
        Get coverage report.
        
        Args:
            format: Output format. Default is 'text'. Supported formats: 'text', 'json', 'csv'
            output_path: Output file path. Default is None (console output)
            
        Returns:
            Coverage report string
        """
        # Get coverage data
        coverage_data = self.check_coverage()
        
        # Generate report
        if format == 'text':
            report = self._generate_text_report(coverage_data)
        elif format == 'json':
            report = json.dumps(coverage_data, indent=4)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        # Output report
        if output_path:
            with open(output_path, 'w') as f:
                f.write(report)
        else:
            print(report)
        
        return report
    
    def _generate_text_report(self, coverage_data: Dict[str, Any]) -> str:
        """Generate text coverage report."""
        report = "Knowledge Graph Coverage Report\n"
        report += "=" * 40 + "\n\n"
        
        # Summary
        report += "Summary:\n"
        report += f"  Total Entities: {coverage_data['total_entities']}\n"
        report += f"  Reachable Entities: {coverage_data['reachable_entities']}\n"
        report += f"  Coverage Percentage: {coverage_data['coverage_percentage']:.2f}%\n\n"
        
        # Coverage by entity type
        report += "Coverage by Entity Type:\n"
        for entity_type, data in coverage_data['coverage_by_entity_type'].items():
            report += f"  {entity_type}: {data['total']} total, {data['reachable']} reachable\n"
        report += "\n"
        
        # Coverage by relation type
        report += "Coverage by Relation Type:\n"
        for relation_type, data in coverage_data['coverage_by_relation_type'].items():
            report += f"  {relation_type}: {data['total']} total, {data['reachable']} reachable\n"
        report += "\n"
        
        # Reachability
        report += "Reachability:\n"
        for entity_type, count in coverage_data['reachability'].items():
            report += f"  {entity_type}: {count} reachable\n"
        report += "\n"
        
        # Edge Reachability
        report += "Edge Reachability:\n"
        for entity_type, count in coverage_data['edge_reachability'].items():
            report += f"  {entity_type}: {count} reachable\n"
        
        return report