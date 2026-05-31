#!/usr/bin/env python3
"""
Coverage checker example for risKg Knowledge Graph
This script demonstrates how to use the coverage checker to test coverage for files, meetings, and agenda items.
"""
import sys
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import the coverage checker
from kg_coverage import CoverageChecker


def main():
    """Main function demonstrating coverage checker usage."""
    
    # --- Database Connection ---
    logger.info("=== Connecting to PostgreSQL database ===")
    
    try:
        import psycopg2
        conn = psycopg2.connect(
            host="localhost",
            database="riski_agentic",
            user="wiski",
            password="wiski"
        )
        logger.info("Connected successfully")
        
    except psycopg2.Error as e:
        logger.error("Database connection failed: " + str(e))
        logger.error("Please ensure:")
        logger.error("- PostgreSQL is running")
        logger.error("- Database 'riski_agentic' exists")
        logger.error("- User 'wiski' with password 'wiski' has read access")
        sys.exit(1)
    
    try:
        depth = 10  # Set the depth for coverage checking
        max_entities = 100000  # Set a limit on the number of entities to check
        # Initialize the coverage checker
        checker = CoverageChecker(conn, max_depth=depth, max_results=max_entities)
        
        # Check coverage for all entities
        coverage_data = checker.check_coverage()
        
        # Print coverage report
        logger.info("Coverage Report:")
        logger.info("  Total Entities: " + str(coverage_data['total_entities']))
        logger.info("  Reachable Entities: " + str(coverage_data['reachable_entities']))
        logger.info("  Coverage Percentage: " + str(coverage_data['coverage_percentage']))
        
        # Print coverage by entity type
        logger.info("Coverage by Entity Type:")
        for entity_type, data in coverage_data['coverage_by_entity_type'].items():
            logger.info("  " + entity_type + ": " + str(data['total']) + " total, " + str(data['reachable']) + " reachable")
        
        # Save coverage report
        report = checker.get_coverage_report(
            format='text',
            output_path='coverage_report.txt'
        )
        logger.info("Coverage report saved to coverage_report.txt")
        
    finally:
        # Close the database connection
        conn.close()
        logger.info("Database connection closed")
    
    return 0

if __name__ == "__main__":
    main()