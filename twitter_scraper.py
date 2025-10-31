"""
Twitter/X Scraper Module

This module provides functionality to scrape data from Twitter/X.
Supports both API-based and browser automation approaches.

Note: Always respect Twitter's Terms of Service and rate limits.
"""

import json
import time
from datetime import datetime
from typing import List, Dict, Optional
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.options import Options


class TwitterScraper:
    """
    A scraper for Twitter/X that supports multiple data extraction methods.
    """

    def __init__(self, headless: bool = True):
        """
        Initialize the Twitter scraper.

        Args:
            headless: Whether to run browser in headless mode
        """
        self.headless = headless
        self.driver = None

    def setup_driver(self):
        """Set up Selenium WebDriver with appropriate options."""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

        self.driver = webdriver.Chrome(options=chrome_options)
        return self.driver

    def scrape_user_profile(self, username: str) -> Dict:
        """
        Scrape public profile information for a Twitter user.

        Args:
            username: Twitter username (without @)

        Returns:
            Dictionary containing profile information
        """
        if not self.driver:
            self.setup_driver()

        profile_data = {
            'username': username,
            'scraped_at': datetime.now().isoformat(),
            'profile_info': {},
            'error': None
        }

        try:
            url = f"https://twitter.com/{username}"
            self.driver.get(url)

            # Wait for page to load
            time.sleep(3)

            # Extract profile information
            try:
                # Get display name
                display_name = self.driver.find_element(By.XPATH,
                    "//div[@data-testid='UserName']//span").text
                profile_data['profile_info']['display_name'] = display_name
            except NoSuchElementException:
                pass

            try:
                # Get bio
                bio = self.driver.find_element(By.XPATH,
                    "//div[@data-testid='UserDescription']").text
                profile_data['profile_info']['bio'] = bio
            except NoSuchElementException:
                pass

            # Get follower counts, location, etc.
            # Note: Twitter's DOM changes frequently, these selectors may need updates

        except Exception as e:
            profile_data['error'] = str(e)

        return profile_data

    def scrape_tweets(self, username: str, max_tweets: int = 10) -> List[Dict]:
        """
        Scrape recent tweets from a user's timeline.

        Args:
            username: Twitter username (without @)
            max_tweets: Maximum number of tweets to scrape

        Returns:
            List of dictionaries containing tweet data
        """
        if not self.driver:
            self.setup_driver()

        tweets = []

        try:
            url = f"https://twitter.com/{username}"
            self.driver.get(url)

            # Wait for tweets to load
            time.sleep(3)

            # Scroll and collect tweets
            last_height = self.driver.execute_script("return document.body.scrollHeight")
            scroll_attempts = 0
            max_scrolls = 5

            while len(tweets) < max_tweets and scroll_attempts < max_scrolls:
                # Find tweet elements
                tweet_elements = self.driver.find_elements(By.XPATH,
                    "//article[@data-testid='tweet']")

                for tweet_elem in tweet_elements:
                    if len(tweets) >= max_tweets:
                        break

                    try:
                        tweet_data = {
                            'text': tweet_elem.text,
                            'scraped_at': datetime.now().isoformat()
                        }
                        tweets.append(tweet_data)
                    except Exception as e:
                        continue

                # Scroll down
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)

                new_height = self.driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height
                scroll_attempts += 1

        except Exception as e:
            print(f"Error scraping tweets: {e}")

        return tweets

    def search_tweets(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        Search for tweets matching a query.

        Args:
            query: Search query
            max_results: Maximum number of results to return

        Returns:
            List of dictionaries containing tweet data
        """
        if not self.driver:
            self.setup_driver()

        results = []

        try:
            # URL encode the query
            encoded_query = requests.utils.quote(query)
            url = f"https://twitter.com/search?q={encoded_query}&src=typed_query"
            self.driver.get(url)

            time.sleep(3)

            # Collect search results
            tweet_elements = self.driver.find_elements(By.XPATH,
                "//article[@data-testid='tweet']")[:max_results]

            for tweet_elem in tweet_elements:
                try:
                    tweet_data = {
                        'text': tweet_elem.text,
                        'query': query,
                        'scraped_at': datetime.now().isoformat()
                    }
                    results.append(tweet_data)
                except Exception as e:
                    continue

        except Exception as e:
            print(f"Error searching tweets: {e}")

        return results

    def scrape_hashtag(self, hashtag: str, max_tweets: int = 10) -> List[Dict]:
        """
        Scrape tweets for a specific hashtag.

        Args:
            hashtag: Hashtag to search (with or without #)
            max_tweets: Maximum number of tweets to scrape

        Returns:
            List of dictionaries containing tweet data
        """
        # Remove # if present
        hashtag = hashtag.lstrip('#')
        query = f"#{hashtag}"

        return self.search_tweets(query, max_tweets)

    def close(self):
        """Close the browser driver."""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()


class TwitterAPIScraperV2:
    """
    Twitter API v2 scraper (requires API credentials).
    This is the recommended approach if you have API access.
    """

    def __init__(self, bearer_token: str):
        """
        Initialize Twitter API scraper.

        Args:
            bearer_token: Twitter API Bearer Token
        """
        self.bearer_token = bearer_token
        self.base_url = "https://api.twitter.com/2"
        self.headers = {
            "Authorization": f"Bearer {bearer_token}"
        }

    def get_user_by_username(self, username: str) -> Dict:
        """
        Get user information by username.

        Args:
            username: Twitter username (without @)

        Returns:
            User data dictionary
        """
        url = f"{self.base_url}/users/by/username/{username}"
        params = {
            "user.fields": "created_at,description,public_metrics,verified"
        }

        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}

    def get_user_tweets(self, user_id: str, max_results: int = 10) -> List[Dict]:
        """
        Get recent tweets from a user.

        Args:
            user_id: Twitter user ID
            max_results: Maximum number of tweets (5-100)

        Returns:
            List of tweet dictionaries
        """
        url = f"{self.base_url}/users/{user_id}/tweets"
        params = {
            "max_results": min(max_results, 100),
            "tweet.fields": "created_at,public_metrics,lang"
        }

        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            return [{"error": str(e)}]

    def search_recent_tweets(self, query: str, max_results: int = 10) -> List[Dict]:
        """
        Search recent tweets (last 7 days).

        Args:
            query: Search query
            max_results: Maximum number of results (10-100)

        Returns:
            List of tweet dictionaries
        """
        url = f"{self.base_url}/tweets/search/recent"
        params = {
            "query": query,
            "max_results": min(max_results, 100),
            "tweet.fields": "created_at,public_metrics,author_id"
        }

        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            return [{"error": str(e)}]


def save_to_json(data: any, filename: str):
    """Save scraped data to JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Data saved to {filename}")
