#  DuckDuckGo Profile Followers Scraper

This project performs **web scraping** on **DuckDuckGo search results** to estimate how many followers a specific user has on a given social network (e.g., TikTok, Instagram, Twitter).
It uses **Selenium** to automate the browser, perform the search, and extract relevant text data from the results page.

## Features

* Searches for a given username and platform using DuckDuckGo.
* Extracts the **follower count** if it appears in the search results.
* Works automatically via **Selenium WebDriver**.
* Easily customizable to include other social networks.

## How It Works

1. Builds a DuckDuckGo search URL using the format:

   ```
   https://duckduckgo.com/?q=%40<username>+<social_network>+profile
   ```
2. Opens the page using a **Chrome driver**.
3. Scans the page’s text for patterns like `"Followers"` and extracts the number using **regular expressions**.
4. Returns (and prints) the estimated number of followers.


## Example

```python
if __name__ == "__main__":
    perfil = "anabarrads"
    rede = "tiktok"
    seguidores = webScrapePerfil(perfil, rede)
    if seguidores:
        print(f"The profile @{perfil} on {rede} has {seguidores} followers.")
    else:
        print(f"Could not find follower count for @{perfil} on {rede}.")
```

Output example:

```
The profile @anabarrads on tiktok has 12.3K followers.
```


## Installation

### Requirements

* Python 3.8+
* Google Chrome
* ChromeDriver (compatible with your Chrome version)
* Selenium

### Setup

```bash
poetry install
```

Make sure **ChromeDriver** is installed and accessible in your system’s PATH.
You can download it from: [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)

## Disclaimer

This project is for **educational and research purposes only**.
It does **not** scrape any social media platform directly — only publicly available search results from DuckDuckGo.

