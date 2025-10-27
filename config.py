"""
Enhanced Configuration Module for Ejento AI Chat App
Supports both .env files (local) and secrets.toml (Streamlit Cloud)
"""

import os
import streamlit as st
from typing import Any, Optional

# Try to load .env file if it exists (for local development)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv not installed, will use environment variables only
    pass


def get_secret(key: str, default: Optional[Any] = None) -> Any:
    """
    Get configuration value from Streamlit secrets or environment variables
    
    Priority:
    1. Streamlit secrets (st.secrets) - for Streamlit Cloud
    2. Environment variables (os.getenv) - for local development with .env
    3. Default value - if provided
    
    Args:
        key: Configuration key to retrieve
        default: Default value if key is not found
    
    Returns:
        Configuration value or default
    
    Example:
        api_key = get_secret("API_SUBSCRIPTION_KEY")
        base_url = get_secret("API_BASE_URL", "https://api.ejento.ai")
    """
    try:
        # Try Streamlit secrets first (Cloud deployment)
        return st.secrets.get(key, os.getenv(key, default))
    except (FileNotFoundError, AttributeError):
        # Fall back to environment variables (Local development)
        return os.getenv(key, default)


def get_api_config() -> dict:
    """
    Get complete API configuration
    
    Returns:
        Dictionary with all API configuration values
    """
    return {
        'base_url': get_secret('API_BASE_URL', 'https://api.ejento.ai'),
        'api_key': get_secret('API_SUBSCRIPTION_KEY', ''),
        'access_token': get_secret('ACCESS_TOKEN', ''),
        'agent_id': get_secret('AGENT_ID', '1'),
        'query_source': 'web'  # Hardcoded to 'web'
    }


def validate_url(url: str) -> str:
    """
    Validate and normalize URL
    
    Args:
        url: URL to validate
    
    Returns:
        Normalized URL with https:// prefix
    """
    url = url.strip().strip('"').strip("'").rstrip('/')
    
    if not url.startswith('http://') and not url.startswith('https://'):
        url = 'https://' + url
    
    # Convert http to https for security
    if url.startswith('http://'):
        url = url.replace('http://', 'https://', 1)
    
    return url


def is_configured() -> bool:
    """
    Check if API is properly configured
    
    Returns:
        True if all required configuration is present
    """
    config = get_api_config()
    return bool(config['api_key'] and config['access_token'])


def get_app_title() -> str:
    """
    Get application title from environment variable or use default
    
    Returns:
        Application title string
    """
    return get_secret('APP_TITLE', '💬 Ejento AI Chat')


def get_config_status() -> dict:
    """
    Get configuration status for debugging
    
    Returns:
        Dictionary with configuration status
    """
    config = get_api_config()
    return {
        'base_url': config['base_url'],
        'api_key_set': bool(config['api_key']),
        'access_token_set': bool(config['access_token']),
        'agent_id': config['agent_id'],
        'is_configured': is_configured()
    }


# Example usage:
# from config import get_secret, get_api_config, validate_url
# 
# config = get_api_config()
# base_url = validate_url(config['base_url'])

