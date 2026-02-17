# This app scraps data from booking.com

# libraries installed:
# 1. beautifulsoup4
# 2. requests
# 3. lxml

import requests
from bs4 import BeautifulSoup
import csv
import time
import random


def web_scrapper2(web_url, f_name):

    # greetings
    print("Thank you for sharing the url and file name!\n⏳\nReading the content!")

    # random delay (basic anti-bot mimic)
    time.sleep(random.randint(3, 7))

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(web_url, headers=headers)

    if response.status_code == 200:
        print("Connected to the website")

        soup = BeautifulSoup(response.text, "lxml")

        # main hotel containers
        hotel_divs = soup.find_all("div", role="listitem")

        with open(f"{f_name}.csv", "w", newline="", encoding="utf-8") as file_csv:
            writer = csv.writer(file_csv)

            # CSV Header
            writer.writerow(
                ["hotel_name", "location", "price", "rating", "score", "review", "link"]
            )

            for hotel in hotel_divs:

                # hotel name
                hotel_name_tag = hotel.find("div", {"data-testid": "title"})
                hotel_name = hotel_name_tag.text.strip() if hotel_name_tag else "NA"

                # location
                location_tag = hotel.find("span", {"data-testid": "address"})
                location = location_tag.text.strip() if location_tag else "NA"

                # price
                price_tag = hotel.find(
                    "span", {"data-testid": "price-and-discounted-price"}
                )
                price = price_tag.text.strip() if price_tag else "NA"

                # rating word (Very good, Excellent, etc.)
                rating_tag = hotel.find(
                    "div", {"data-testid": "review-score-word"}
                )
                rating = rating_tag.text.strip() if rating_tag else "NA"

                # review score number
                score_tag = hotel.find("div", {"data-testid": "review-score"})
                score = score_tag.text.strip().split()[0] if score_tag else "NA"

                # review count
                review_tag = hotel.find(
                    "div", {"data-testid": "review-score-amount"}
                )
                review = review_tag.text.strip() if review_tag else "NA"

                # link
                link_tag = hotel.find("a", href=True)
                link = (
                    "https://www.booking.com" + link_tag["href"]
                    if link_tag
                    else "NA"
                )

                writer.writerow(
                    [hotel_name, location, price, rating, score, review, link]
                )

        print("Web Scraping done ✅")

    else:
        print(f"Connection Failed! Status Code: {response.status_code}")


# Run script directly
if __name__ == "__main__":
    url = input("Please enter url: ")
    fn = input("Please give file name: ")
    web_scrapper2(url, fn)
