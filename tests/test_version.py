# -*- coding: utf-8 -*-
"""Tests for the package version."""

import tomllib
from pathlib import Path

import graphene_django_extras


def test_version_matches_pyproject():
    """The version reported at runtime is the version that gets published."""
    pyproject = Path(__file__).parents[1] / "pyproject.toml"
    expected = tomllib.loads(pyproject.read_text())["tool"]["poetry"]["version"]

    assert graphene_django_extras.__version__ == expected
