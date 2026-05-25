"""Tests for Api Builder engine."""
import pytest
from src.engine import ApiBuilderEngine, AnalysisResult


def test_result_structure():
    result = AnalysisResult(
        findings=[{"type": "issue", "message": "test"}],
        summary="Test summary",
        confidence=0.9,
    )
    assert len(result.findings) == 1
    assert result.confidence == 0.9


def test_engine_init():
    engine = ApiBuilderEngine(model="mimo-7b-rl")
    assert engine.model == "mimo-7b-rl"
