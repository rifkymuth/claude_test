"""
Facebook Scraper Module

This module provides functionality to scrape data from Facebook.
Supports both browser automation and API approaches.

Note: Always respect Facebook's Terms of Service and privacy policies.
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
from selenium.webdriver.common.keys import Keys


class FacebookScraper:
    """
    A scraper for Facebook that supports public data extraction.
    """

    def __init__(self, headless: bool = True):
        """
        Initialize the Facebook scraper.

        Args:
            headless: Whether to run browser in headless mode
        """
        self.headless = headless
        self.driver = None
        self.logged_in = False

    def setup_driver(self):
        """Set up Selenium WebDriver with appropriate options."""
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        chrome_options.add_argument('--disable-notifications')

        self.driver = webdriver.Chrome(options=chrome_options)
        return self.driver

    def login(self, email: str, password: str) -> bool:
        """
        Login to Facebook (required for most scraping operations).

        Args:
            email: Facebook email/username
            password: Facebook password

        Returns:
            True if login successful, False otherwise
        """
        if not self.driver:
            self.setup_driver()

        try:
            self.driver.get("https://www.facebook.com")
            time.sleep(2)

            # Find and fill email
            email_field = self.driver.find_element(By.ID, "email")
            email_field.send_keys(email)

            # Find and fill password
            password_field = self.driver.find_element(By.ID, "pass")
            password_field.send_keys(password)

            # Click login button
            password_field.send_keys(Keys.RETURN)

            time.sleep(5)

            # Check if login was successful
            if "login" not in self.driver.current_url.lower():
                self.logged_in = True
                print("Login successful!")
                return True
            else:
                print("Login failed!")
                return False

        except Exception as e:
            print(f"Login error: {e}")
            return False

    def scrape_public_page(self, page_name: str) -> Dict:
        """
        Scrape public information from a Facebook page.

        Args:
            page_name: Facebook page username/slug

        Returns:
            Dictionary containing page information
        """
        if not self.driver:
            self.setup_driver()

        page_data = {
            'page_name': page_name,
            'scraped_at': datetime.now().isoformat(),
            'page_info': {},
            'error': None
        }

        try:
            url = f"https://www.facebook.com/{page_name}"
            self.driver.get(url)
            time.sleep(3)

            # Extract page title/name
            try:
                page_title = self.driver.title
                page_data['page_info']['title'] = page_title
            except:
                pass

            # Get page description/about
            try:
                about_elements = self.driver.find_elements(By.XPATH,
                    "//div[contains(@class, 'about')]")
                if about_elements:
                    page_data['page_info']['about'] = about_elements[0].text
            except:
                pass

        except Exception as e:
            page_data['error'] = str(e)

        return page_data

    def scrape_page_posts(self, page_name: str, max_posts: int = 10) -> List[Dict]:
        """
        Scrape recent posts from a Facebook page.

        Args:
            page_name: Facebook page username/slug
            max_posts: Maximum number of posts to scrape

        Returns:
            List of dictionaries containing post data
        """
        if not self.driver:
            self.setup_driver()

        posts = []

        try:
            url = f"https://www.facebook.com/{page_name}"
            self.driver.get(url)
            time.sleep(3)

            # Scroll to load posts
            scroll_attempts = 0
            max_scrolls = 5

            while len(posts) < max_posts and scroll_attempts < max_scrolls:
                # Find post elements (Facebook uses different selectors)
                post_elements = self.driver.find_elements(By.XPATH,
                    "//div[@data-ad-preview='message' or contains(@class, 'userContent')]")

                for post_elem in post_elements:
                    if len(posts) >= max_posts:
                        break

                    try:
                        post_data = {
                            'text': post_elem.text,
                            'scraped_at': datetime.now().isoformat()
                        }

                        # Avoid duplicates
                        if post_data not in posts:
                            posts.append(post_data)
                    except Exception as e:
                        continue

                # Scroll down
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                scroll_attempts += 1

        except Exception as e:
            print(f"Error scraping posts: {e}")

        return posts

    def scrape_group_posts(self, group_id: str, max_posts: int = 10) -> List[Dict]:
        """
        Scrape posts from a Facebook group (requires login and group membership).

        Args:
            group_id: Facebook group ID or name
            max_posts: Maximum number of posts to scrape

        Returns:
            List of dictionaries containing post data
        """
        if not self.driver:
            self.setup_driver()

        if not self.logged_in:
            print("Warning: Login required to scrape group posts")

        posts = []

        try:
            url = f"https://www.facebook.com/groups/{group_id}"
            self.driver.get(url)
            time.sleep(3)

            scroll_attempts = 0
            max_scrolls = 5

            while len(posts) < max_posts and scroll_attempts < max_scrolls:
                # Find post elements
                post_elements = self.driver.find_elements(By.XPATH,
                    "//div[contains(@class, 'userContent') or @data-ad-preview='message']")

                for post_elem in post_elements:
                    if len(posts) >= max_posts:
                        break

                    try:
                        post_data = {
                            'text': post_elem.text,
                            'scraped_at': datetime.now().isoformat(),
                            'group_id': group_id
                        }

                        if post_data not in posts:
                            posts.append(post_data)
                    except Exception as e:
                        continue

                # Scroll down
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                scroll_attempts += 1

        except Exception as e:
            print(f"Error scraping group posts: {e}")

        return posts

    def search_facebook(self, query: str, search_type: str = "posts", max_results: int = 10) -> List[Dict]:
        """
        Search Facebook for content.

        Args:
            query: Search query
            search_type: Type of search (posts, people, pages, groups)
            max_results: Maximum number of results

        Returns:
            List of dictionaries containing search results
        """
        if not self.driver:
            self.setup_driver()

        results = []

        try:
            # URL encode the query
            encoded_query = requests.utils.quote(query)

            # Different search URLs based on type
            if search_type == "posts":
                url = f"https://www.facebook.com/search/posts/?q={encoded_query}"
            elif search_type == "people":
                url = f"https://www.facebook.com/search/people/?q={encoded_query}"
            elif search_type == "pages":
                url = f"https://www.facebook.com/search/pages/?q={encoded_query}"
            elif search_type == "groups":
                url = f"https://www.facebook.com/search/groups/?q={encoded_query}"
            else:
                url = f"https://www.facebook.com/search/top/?q={encoded_query}"

            self.driver.get(url)
            time.sleep(3)

            # Collect search results
            result_elements = self.driver.find_elements(By.XPATH,
                "//div[contains(@class, 'userContent') or contains(@role, 'article')]")[:max_results]

            for result_elem in result_elements:
                try:
                    result_data = {
                        'text': result_elem.text,
                        'query': query,
                        'search_type': search_type,
                        'scraped_at': datetime.now().isoformat()
                    }
                    results.append(result_data)
                except Exception as e:
                    continue

        except Exception as e:
            print(f"Error searching Facebook: {e}")

        return results

    def scrape_profile_info(self, profile_id: str) -> Dict:
        """
        Scrape public profile information.

        Args:
            profile_id: Facebook profile ID or username

        Returns:
            Dictionary containing profile information
        """
        if not self.driver:
            self.setup_driver()

        profile_data = {
            'profile_id': profile_id,
            'scraped_at': datetime.now().isoformat(),
            'profile_info': {},
            'error': None
        }

        try:
            url = f"https://www.facebook.com/{profile_id}"
            self.driver.get(url)
            time.sleep(3)

            # Extract profile name
            try:
                profile_name = self.driver.title
                profile_data['profile_info']['name'] = profile_name
            except:
                pass

            # Extract other visible public information
            # Note: Facebook's structure changes frequently

        except Exception as e:
            profile_data['error'] = str(e)

        return profile_data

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


class FacebookGraphAPI:
    """
    Facebook Graph API scraper (requires API credentials and proper permissions).
    This is the recommended approach if you have API access.
    """

    def __init__(self, access_token: str):
        """
        Initialize Facebook Graph API scraper.

        Args:
            access_token: Facebook Graph API access token
        """
        self.access_token = access_token
        self.base_url = "https://graph.facebook.com/v18.0"

    def get_page_info(self, page_id: str) -> Dict:
        """
        Get page information using Graph API.

        Args:
            page_id: Facebook page ID

        Returns:
            Page data dictionary
        """
        url = f"{self.base_url}/{page_id}"
        params = {
            "fields": "id,name,about,category,followers_count,fan_count",
            "access_token": self.access_token
        }

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}

    def get_page_posts(self, page_id: str, max_posts: int = 10) -> List[Dict]:
        """
        Get posts from a page using Graph API.

        Args:
            page_id: Facebook page ID
            max_posts: Maximum number of posts

        Returns:
            List of post dictionaries
        """
        url = f"{self.base_url}/{page_id}/posts"
        params = {
            "fields": "id,message,created_time,likes.summary(true),comments.summary(true)",
            "limit": max_posts,
            "access_token": self.access_token
        }

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            return [{"error": str(e)}]

    def get_post_comments(self, post_id: str, max_comments: int = 10) -> List[Dict]:
        """
        Get comments from a post using Graph API.

        Args:
            post_id: Facebook post ID
            max_comments: Maximum number of comments

        Returns:
            List of comment dictionaries
        """
        url = f"{self.base_url}/{post_id}/comments"
        params = {
            "fields": "id,message,from,created_time",
            "limit": max_comments,
            "access_token": self.access_token
        }

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            return [{"error": str(e)}]


def save_to_json(data: any, filename: str):
    """Save scraped data to JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Data saved to {filename}")
