"""
Knowledge Graph (KG) module for risKg
Provides SKOS-based vocabularies and semantic enrichment for existing OParl tables.
"""
from .vocabulary import VocabularyManager
from .query import QueryPlanParser
from .triplestore import TripleStore
from .migration import MigrationManager

__all__ = [
    'VocabularyManager',
    'QueryPlanParser',
    'TripleStore',
    'MigrationManager',
]