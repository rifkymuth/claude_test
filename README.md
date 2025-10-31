# Social Media Scraper - Twitter & Facebook

A Python-based social media scraping tool that supports data extraction from Twitter (X) and Facebook. This project provides both browser automation (Selenium) and API-based approaches for scraping public data.

## Features

### Twitter/X Scraper
- Scrape user profiles and public information
- Extract tweets from user timelines
- Search tweets by keywords
- Scrape tweets by hashtag
- Support for Twitter API v2 integration

### Facebook Scraper
- Scrape public pages and their information
- Extract posts from Facebook pages
- Search Facebook for posts, people, pages, and groups
- Scrape group posts (requires login)
- Support for Facebook Graph API integration

## Installation

### Prerequisites
- Python 3.8 or higher
- Chrome/Chromium browser installed
- ChromeDriver (automatically managed by webdriver-manager)

### Setup

1. Clone this repository:
```bash
git clone <repository-url>
cd claude_test
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) For API access, obtain credentials:
   - **Twitter API**: Get a Bearer Token from [Twitter Developer Portal](https://developer.twitter.com/)
   - **Facebook API**: Get an Access Token from [Facebook Developers](https://developers.facebook.com/)

## Usage

### Quick Start

Run the example script to see all features in action:

```bash
python example_usage.py
```

### Twitter Scraping Examples

#### Using Selenium (No API required)

```python
from twitter_scraper import TwitterScraper, save_to_json

# Create scraper instance
with TwitterScraper(headless=True) as scraper:
    # Scrape user profile
    profile = scraper.scrape_user_profile("elonmusk")
    save_to_json(profile, "profile.json")

    # Scrape tweets from timeline
    tweets = scraper.scrape_tweets("elonmusk", max_tweets=10)
    save_to_json(tweets, "tweets.json")

    # Search tweets by keyword
    results = scraper.search_tweets("python programming", max_results=10)
    save_to_json(results, "search.json")

    # Scrape hashtag
    hashtag_tweets = scraper.scrape_hashtag("AI", max_tweets=10)
    save_to_json(hashtag_tweets, "hashtag.json")
```

#### Using Twitter API v2

```python
from twitter_scraper import TwitterAPIScraperV2

# Initialize with Bearer Token
BEARER_TOKEN = "your_bearer_token_here"
scraper = TwitterAPIScraperV2(BEARER_TOKEN)

# Get user information
user_data = scraper.get_user_by_username("twitter")
print(user_data)

# Get user tweets
tweets = scraper.get_user_tweets("user_id", max_results=10)

# Search recent tweets (last 7 days)
search_results = scraper.search_recent_tweets("python", max_results=10)
```

### Facebook Scraping Examples

#### Using Selenium (No API required)

```python
from facebook_scraper import FacebookScraper, save_to_json

# Create scraper instance
with FacebookScraper(headless=True) as scraper:
    # Scrape public page
    page_data = scraper.scrape_public_page("facebook")
    save_to_json(page_data, "page.json")

    # Scrape page posts
    posts = scraper.scrape_page_posts("facebook", max_posts=10)
    save_to_json(posts, "posts.json")

    # Search Facebook
    results = scraper.search_facebook("python", search_type="posts", max_results=10)
    save_to_json(results, "search.json")

    # Login and scrape group (requires credentials)
    if scraper.login("your_email@example.com", "your_password"):
        group_posts = scraper.scrape_group_posts("group_name", max_posts=10)
        save_to_json(group_posts, "group.json")
```

#### Using Facebook Graph API

```python
from facebook_scraper import FacebookGraphAPI

# Initialize with Access Token
ACCESS_TOKEN = "your_access_token_here"
api = FacebookGraphAPI(ACCESS_TOKEN)

# Get page information
page_info = api.get_page_info("page_id")
print(page_info)

# Get page posts
posts = api.get_page_posts("page_id", max_posts=10)

# Get post comments
comments = api.get_post_comments("post_id", max_comments=10)
```

## Configuration

### Headless Mode

Both scrapers support headless mode (browser runs in background):

```python
# Headless mode (default)
scraper = TwitterScraper(headless=True)

# Visible browser mode (useful for debugging)
scraper = FacebookScraper(headless=False)
```

### Rate Limiting

To avoid being blocked, implement rate limiting:

```python
import time

# Add delays between requests
time.sleep(2)  # Wait 2 seconds between scrapes

# Or use the ratelimit library
from ratelimit import limits, sleep_and_retry

@sleep_and_retry
@limits(calls=10, period=60)  # 10 calls per minute
def scrape_with_limit():
    # Your scraping code here
    pass
```

## Important Notes

### Legal and Ethical Considerations

1. **Terms of Service**: Always review and comply with platform Terms of Service:
   - [Twitter Terms](https://twitter.com/en/tos)
   - [Facebook Terms](https://www.facebook.com/terms.php)

2. **Rate Limits**: Respect rate limits to avoid IP bans
3. **Public Data Only**: Only scrape publicly available data
4. **Privacy**: Respect user privacy and data protection laws (GDPR, CCPA, etc.)
5. **Attribution**: Credit the source when using scraped data
6. **Commercial Use**: Check if commercial use is allowed

### Technical Limitations

1. **DOM Changes**: Social media platforms frequently update their HTML structure
2. **Anti-Scraping**: Platforms may block automated access
3. **Login Requirements**: Some features require authentication
4. **API Quotas**: Official APIs have usage limits
5. **Dynamic Content**: JavaScript-rendered content may require waiting time

### Best Practices

1. **Use Official APIs** when available (more reliable and legal)
2. **Implement error handling** for robust scraping
3. **Add delays** between requests to avoid detection
4. **Rotate user agents** if needed
5. **Handle CAPTCHAs** appropriately
6. **Save data incrementally** to avoid data loss
7. **Test on small samples** first

## Troubleshooting

### Common Issues

1. **ChromeDriver not found**:
   ```bash
   pip install --upgrade webdriver-manager
   ```

2. **Login failed**:
   - Check credentials
   - May require 2FA handling
   - Use cookies for persistent sessions

3. **Elements not found**:
   - Platform HTML structure changed
   - Increase wait time
   - Update XPath selectors

4. **Rate limiting/IP ban**:
   - Add longer delays
   - Use proxies
   - Switch to official API

## Project Structure

```
claude_test/
├── twitter_scraper.py      # Twitter scraping module
├── facebook_scraper.py     # Facebook scraping module
├── example_usage.py        # Usage examples
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Dependencies

- `selenium`: Browser automation
- `webdriver-manager`: Automatic ChromeDriver management
- `requests`: HTTP requests for API calls
- `beautifulsoup4`: HTML parsing (optional)
- `tweepy`: Twitter API client (optional)

## Output Format

Scraped data is saved in JSON format:

```json
{
  "username": "example_user",
  "scraped_at": "2025-10-31T12:00:00",
  "profile_info": {
    "display_name": "Example User",
    "bio": "User biography..."
  }
}
```

## API Credentials Setup

### Twitter API v2

1. Go to [Twitter Developer Portal](https://developer.twitter.com/)
2. Create a new app
3. Generate Bearer Token
4. Use token in your code:
   ```python
   scraper = TwitterAPIScraperV2("your_bearer_token")
   ```

### Facebook Graph API

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app
3. Generate Access Token with required permissions
4. Use token in your code:
   ```python
   api = FacebookGraphAPI("your_access_token")
   ```

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Disclaimer

This tool is for educational and research purposes only. Users are responsible for ensuring their use complies with applicable laws and platform terms of service. The authors are not responsible for misuse of this software.

## License

This project is provided as-is for educational purposes.

## Support

For issues and questions:
- Check the troubleshooting section
- Review example usage
- Consult platform documentation
- Update selectors if DOM structure changed

## Changelog

### Version 1.0.0 (2025-10-31)
- Initial release
- Twitter scraping with Selenium and API support
- Facebook scraping with Selenium and Graph API support
- Comprehensive examples and documentation
