"""Tests for the greet utility."""

from greet import greet


def test_basic_greeting():
    assert greet("World") == "Hello, World!"


def test_excited_greeting():
    assert greet("Ada", excited=True) == "Hello, Ada!!!"


def test_whitespace_is_stripped():
    assert greet("  Bob  ") == "Hello, Bob!"


def test_empty_name_falls_back_to_there():
    assert greet("") == "Hello, there!"
    assert greet("   ") == "Hello, there!"
