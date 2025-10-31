"""
Example usage of Twitter and Facebook scrapers.

This script demonstrates how to use the social media scraping modules.
"""

from twitter_scraper import TwitterScraper, TwitterAPIScraperV2, save_to_json
from facebook_scraper import FacebookScraper, FacebookGraphAPI
import json


def twitter_examples():
    """Examples of using the Twitter scraper."""
    print("=" * 60)
    print("TWITTER SCRAPING EXAMPLES")
    print("=" * 60)

    # Example 1: Scrape user profile using Selenium
    print("\n1. Scraping Twitter user profile...")
    with TwitterScraper(headless=True) as scraper:
        profile_data = scraper.scrape_user_profile("twitter")
        print(json.dumps(profile_data, indent=2))
        save_to_json(profile_data, "twitter_profile.json")

    # Example 2: Scrape tweets from a user
    print("\n2. Scraping tweets from user timeline...")
    with TwitterScraper(headless=True) as scraper:
        tweets = scraper.scrape_tweets("twitter", max_tweets=5)
        print(f"Found {len(tweets)} tweets")
        save_to_json(tweets, "twitter_tweets.json")

    # Example 3: Search tweets by keyword
    print("\n3. Searching tweets by keyword...")
    with TwitterScraper(headless=True) as scraper:
        results = scraper.search_tweets("python programming", max_results=5)
        print(f"Found {len(results)} results")
        save_to_json(results, "twitter_search.json")

    # Example 4: Scrape hashtag
    print("\n4. Scraping hashtag...")
    with TwitterScraper(headless=True) as scraper:
        hashtag_tweets = scraper.scrape_hashtag("python", max_tweets=5)
        print(f"Found {len(hashtag_tweets)} tweets with #python")
        save_to_json(hashtag_tweets, "twitter_hashtag.json")

    # Example 5: Using Twitter API (requires API credentials)
    print("\n5. Using Twitter API v2 (requires bearer token)...")
    print("Note: Uncomment and add your bearer token to use this feature")
    """
    BEARER_TOKEN = "your_bearer_token_here"
    api_scraper = TwitterAPIScraperV2(BEARER_TOKEN)

    # Get user info
    user_data = api_scraper.get_user_by_username("twitter")
    print(json.dumps(user_data, indent=2))

    # Get user tweets (need user ID)
    # tweets = api_scraper.get_user_tweets("user_id_here", max_results=10)

    # Search recent tweets
    search_results = api_scraper.search_recent_tweets("python", max_results=10)
    save_to_json(search_results, "twitter_api_search.json")
    """


def facebook_examples():
    """Examples of using the Facebook scraper."""
    print("\n" + "=" * 60)
    print("FACEBOOK SCRAPING EXAMPLES")
    print("=" * 60)

    # Example 1: Scrape public page
    print("\n1. Scraping Facebook public page...")
    with FacebookScraper(headless=True) as scraper:
        page_data = scraper.scrape_public_page("facebook")
        print(json.dumps(page_data, indent=2))
        save_to_json(page_data, "facebook_page.json")

    # Example 2: Scrape page posts
    print("\n2. Scraping posts from Facebook page...")
    with FacebookScraper(headless=True) as scraper:
        posts = scraper.scrape_page_posts("facebook", max_posts=5)
        print(f"Found {len(posts)} posts")
        save_to_json(posts, "facebook_posts.json")

    # Example 3: Search Facebook
    print("\n3. Searching Facebook...")
    with FacebookScraper(headless=True) as scraper:
        search_results = scraper.search_facebook("python programming",
                                                   search_type="posts",
                                                   max_results=5)
        print(f"Found {len(search_results)} results")
        save_to_json(search_results, "facebook_search.json")

    # Example 4: Login and scrape (requires credentials)
    print("\n4. Login and scrape group (requires login)...")
    print("Note: Uncomment and add your credentials to use this feature")
    """
    with FacebookScraper(headless=False) as scraper:
        # Login first
        if scraper.login("your_email@example.com", "your_password"):
            # Scrape group posts
            group_posts = scraper.scrape_group_posts("group_id_or_name", max_posts=5)
            save_to_json(group_posts, "facebook_group_posts.json")
    """

    # Example 5: Using Facebook Graph API (requires access token)
    print("\n5. Using Facebook Graph API (requires access token)...")
    print("Note: Uncomment and add your access token to use this feature")
    """
    ACCESS_TOKEN = "your_access_token_here"
    api_scraper = FacebookGraphAPI(ACCESS_TOKEN)

    # Get page info
    page_info = api_scraper.get_page_info("page_id_here")
    print(json.dumps(page_info, indent=2))

    # Get page posts
    posts = api_scraper.get_page_posts("page_id_here", max_posts=10)
    save_to_json(posts, "facebook_api_posts.json")
    """


def main():
    """Main function to run examples."""
    print("\n" + "=" * 60)
    print("SOCIAL MEDIA SCRAPER - EXAMPLE USAGE")
    print("=" * 60)
    print("\nIMPORTANT NOTES:")
    print("1. Ensure you have Chrome/Chromium installed")
    print("2. Respect platforms' Terms of Service and rate limits")
    print("3. Only scrape public data unless you have proper authorization")
    print("4. Some features require login credentials or API tokens")
    print("5. Facebook/Twitter DOM structures change frequently")
    print("=" * 60)

    # Choose which examples to run
    print("\nSelect which examples to run:")
    print("1. Twitter examples")
    print("2. Facebook examples")
    print("3. Both")
    print("4. Skip (just showing code structure)")

    choice = input("\nEnter your choice (1-4): ").strip()

    if choice == "1":
        twitter_examples()
    elif choice == "2":
        facebook_examples()
    elif choice == "3":
        twitter_examples()
        facebook_examples()
    else:
        print("\nSkipping examples. Review the code to understand usage.")
        print("You can modify this script with your specific requirements.")

    print("\n" + "=" * 60)
    print("DONE! Check the generated JSON files for results.")
    print("=" * 60)


if __name__ == "__main__":
    main()
