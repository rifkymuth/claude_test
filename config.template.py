"""
Configuration Template

Copy this file to 'config.py' and add your API credentials.
DO NOT commit config.py to version control!
"""

# Twitter API v2 Credentials
TWITTER_BEARER_TOKEN = "your_twitter_bearer_token_here"

# Facebook Graph API Credentials
FACEBOOK_ACCESS_TOKEN = "your_facebook_access_token_here"

# Facebook Login Credentials (for Selenium-based scraping)
FACEBOOK_EMAIL = "your_email@example.com"
FACEBOOK_PASSWORD = "your_password_here"

# Scraping Configuration
HEADLESS_MODE = True  # Set to False to see browser window
MAX_TWEETS = 10  # Default number of tweets to scrape
MAX_POSTS = 10  # Default number of posts to scrape

# Rate Limiting (seconds between requests)
DELAY_BETWEEN_REQUESTS = 2
