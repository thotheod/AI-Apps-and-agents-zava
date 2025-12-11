import os
import logging
from typing import Dict, Optional
from dotenv import load_dotenv
load_dotenv(override=True)

logger = logging.getLogger(__name__)

def load_env_vars() -> Dict[str, Optional[str]]:
    """Load environment variables and return as a dictionary."""
    logger.info("Loading environment variables...")
    
    env_vars = {
        'interior_designer': os.getenv("interior_designer"),
        'customer_loyalty': os.getenv("customer_loyalty"),
        'inventory_agent': os.getenv("inventory_agent"),
        'cora': os.getenv("cora"),
        'cart_manager': os.getenv("cart_manager"),
        'phi_4_endpoint': os.getenv("phi_4_endpoint"),
        'phi_4_deployment': os.getenv("phi_4_deployment"),
        'phi_4_api_version': os.getenv("phi_4_api_version"),
        'phi_4_api_key': os.getenv("phi_4_api_key"),
        'gpt_endpoint': os.getenv("gpt_endpoint"),
        'gpt_deployment': os.getenv("gpt_deployment"),
        'gpt_api_key': os.getenv("gpt_api_key"),
        'gpt_api_version': os.getenv("gpt_api_version"),
        'AZURE_OPENAI_ENDPOINT': os.getenv("AZURE_OPENAI_ENDPOINT"),
        'AZURE_OPENAI_KEY': os.getenv("AZURE_OPENAI_KEY"),
        'AZURE_OPENAI_API_VERSION': os.getenv("AZURE_OPENAI_API_VERSION"),
        'MCP_SERVER_URL': os.getenv("MCP_SERVER_URL"),
    }
    
    # Log which variables are set (without exposing sensitive values)
    for key, value in env_vars.items():
        if value:
            if 'key' in key.lower() or 'password' in key.lower() or 'secret' in key.lower():
                logger.info(f"  ✅ {key}: [SET - HIDDEN]")
            else:
                # Truncate long values for readability
                display_value = value[:50] + "..." if len(value) > 50 else value
                logger.info(f"  ✅ {key}: {display_value}")
        else:
            logger.warning(f"  ⚠️  {key}: [NOT SET]")
    
    return env_vars

def validate_env_vars(env_vars: Dict[str, Optional[str]]) -> Dict[str, str]:
    """Validate that required environment variables are set and return validated dict."""
    required_vars = [
        'phi_4_endpoint', 'phi_4_api_key', 'phi_4_api_version', 'phi_4_deployment', 'MCP_SERVER_URL'
    ]
    
    logger.info("Validating required environment variables...")
    logger.info(f"Required variables: {', '.join(required_vars)}")
    
    missing_vars = [var for var in required_vars if not env_vars.get(var)]
    if missing_vars:
        logger.error(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    logger.info("✅ All required environment variables are present")
    
    validated_vars = {}
    for key, value in env_vars.items():
        if key in required_vars:
            validated_vars[key] = value  # type: ignore - we know it's not None after validation
        else:
            validated_vars[key] = value
    return validated_vars 