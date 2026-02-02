"""
Okta authentication configuration for production deployment

This module handles:
1. Okta JWT token validation
2. Store context extraction from Okta claims
3. Authorization checks

For POC: This is a placeholder with mock implementation
For Production: Implement actual Okta integration
"""
from typing import Optional, Dict
import json


class OktaConfig:
    """
    Configuration for Okta authentication

    In production, configure these values from environment variables:
    - OKTA_DOMAIN: Your Okta domain (e.g., dev-12345.okta.com)
    - OKTA_CLIENT_ID: Application client ID
    - OKTA_ISSUER: Token issuer URL
    """

    def __init__(self):
        # TODO: Load from environment in production
        self.okta_domain = "skechers.okta.com"  # Replace with actual domain
        self.client_id = "your-client-id"
        self.issuer = f"https://{self.okta_domain}/oauth2/default"
        self.audience = "api://skechers-retail"


class OktaAuthHandler:
    """Handles Okta authentication and authorization"""

    def __init__(self, config: OktaConfig):
        self.config = config

    def validate_token(self, token: str) -> Optional[Dict]:
        """
        Validate Okta JWT token

        Args:
            token: JWT token from Authorization header

        Returns:
            Decoded token claims if valid, None otherwise

        TODO: Implement actual JWT validation using PyJWT or similar
        - Verify signature using Okta's public keys (from /.well-known/jwks.json)
        - Verify issuer, audience, expiration
        - Extract claims
        """
        # Mock implementation for POC
        # In production, use actual JWT validation
        try:
            # Example of what real implementation would look like:
            # import jwt
            # from jwt import PyJWKClient
            #
            # jwks_url = f"{self.config.issuer}/.well-known/jwks.json"
            # jwks_client = PyJWKClient(jwks_url)
            # signing_key = jwks_client.get_signing_key_from_jwt(token)
            #
            # decoded = jwt.decode(
            #     token,
            #     signing_key.key,
            #     algorithms=["RS256"],
            #     audience=self.config.audience,
            #     issuer=self.config.issuer
            # )
            # return decoded

            # For POC, return mock claims
            return {
                "sub": "store-user@skechers.com",
                "store_id": "STORE-001",  # Custom claim with store identifier
                "name": "Store Manager",
                "groups": ["store-associates", "store-managers"]
            }
        except Exception as e:
            print(f"Token validation failed: {e}")
            return None

    def extract_store_id(self, token_claims: Dict) -> Optional[str]:
        """
        Extract store ID from validated token claims

        The store_id should be included as a custom claim in the Okta token.
        This can be configured in Okta using:
        1. Profile attributes on user accounts
        2. Group memberships (e.g., "store-001-associates")
        3. Custom authorization server claims

        Args:
            token_claims: Validated JWT claims

        Returns:
            Store ID string or None
        """
        # Option 1: Direct store_id claim
        if "store_id" in token_claims:
            return token_claims["store_id"]

        # Option 2: Extract from groups (e.g., "store-001-associates")
        groups = token_claims.get("groups", [])
        for group in groups:
            if group.startswith("store-"):
                # Extract store ID from group name
                parts = group.split("-")
                if len(parts) >= 2:
                    return f"STORE-{parts[1]}"

        # Option 3: Extract from email domain or custom attribute
        email = token_claims.get("email", "")
        # Could parse store from email if using naming convention

        return None

    def check_permission(self, token_claims: Dict, required_role: str) -> bool:
        """
        Check if user has required permission

        Args:
            token_claims: Validated JWT claims
            required_role: Required role/group

        Returns:
            True if authorized
        """
        groups = token_claims.get("groups", [])
        return required_role in groups


def create_auth_middleware():
    """
    Create authentication middleware for the agent

    This middleware should be added to the BedrockAgentCoreApp
    to validate all incoming requests
    """
    config = OktaConfig()
    auth_handler = OktaAuthHandler(config)

    def middleware(payload: Dict) -> Dict:
        """
        Validate authentication and add context

        Args:
            payload: Incoming request payload

        Returns:
            Enhanced payload with auth context

        Raises:
            Unauthorized error if token is invalid
        """
        # Extract token from payload
        # In production, this comes from HTTP Authorization header
        auth_header = payload.get("authorization", "")

        if not auth_header:
            raise ValueError("Missing authorization token")

        # Remove "Bearer " prefix if present
        token = auth_header.replace("Bearer ", "")

        # Validate token
        claims = auth_handler.validate_token(token)
        if not claims:
            raise ValueError("Invalid or expired token")

        # Extract store ID
        store_id = auth_handler.extract_store_id(claims)
        if not store_id:
            raise ValueError("Unable to determine store context from token")

        # Add auth context to payload
        payload["store_id"] = store_id
        payload["user_claims"] = claims

        return payload

    return middleware


# TODO: For production Zipline integration
"""
Zipline Integration Notes:
========================

1. **iFrame Embedding:**
   If embedding as iFrame in Zipline, the parent app needs to:
   - Pass Okta token to iFrame via postMessage API
   - Handle token refresh before expiration
   - Forward token with each agent request

   Example iFrame communication:
   ```javascript
   // In Zipline parent app
   const iframe = document.getElementById('skechers-ai');
   const token = await getOktaToken(); // Get from Okta session

   iframe.contentWindow.postMessage({
     type: 'AUTH_TOKEN',
     token: token
   }, 'https://your-agent-domain.com');
   ```

2. **API Gateway Integration:**
   Configure AWS API Gateway in front of Bedrock AgentCore to:
   - Accept Authorization header with Okta JWT
   - Validate token using API Gateway Lambda authorizer
   - Pass validated claims to agent runtime

   Lambda authorizer pseudo-code:
   ```python
   def lambda_handler(event, context):
       token = event['headers']['Authorization']
       claims = validate_okta_token(token)
       if claims:
           return generate_policy(claims['sub'], 'Allow', event['methodArn'], claims)
       else:
           return generate_policy('user', 'Deny', event['methodArn'])
   ```

3. **Store Context Mapping:**
   In Okta admin console:
   - Add custom attribute "storeId" to user profiles
   - Or use group memberships: "store-001-associates"
   - Include in token as custom claim via authorization server

4. **Multi-Tenant Data Isolation:**
   Current implementation isolates data by store_id:
   - InventoryService filters by store_id
   - Agent cache separates agents per store
   - All queries are automatically scoped to the store

   Security considerations:
   - Validate store_id from token (don't trust client input)
   - Log all cross-store access attempts
   - Consider row-level security in database layer
"""
