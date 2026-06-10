import requests
import time
import csv
from bs4 import BeautifulSoup

URL = "https://movie.douban.com/top250"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}

def get_title(item: BeautifulSoup) -> str:
    title_tag = item.find("span", class_="title")
    return title_tag.text if title_tag else "No title found"

def get_rating(item: BeautifulSoup) -> str:
    rating_tag = item.find("span", class_= "rating_num")
    return rating_tag.text if rating_tag else "No rating found"

def get_num_votes(item: BeautifulSoup) -> str:
    votes_tag = item.find("span", string=lambda text: text and "人评价" in text)
    return votes_tag.text.replace("人评价", "") if votes_tag else "No votes found"

def get_quote(item: BeautifulSoup) -> str:
    p_quote = item.find("p", class_="quote")
    return p_quote.find("span").text if p_quote else "No quote available"

def main():
    movies = []

    for page in range(10):
        page_url = f"{URL}?start={page * 25}"
        response = requests.get(page_url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        items = soup.find_all("div", class_="item")

        time.sleep(1)

        for item in items:
            title = get_title(item)
            rating = get_rating(item)
            num_votes = get_num_votes(item)
            quote = get_quote(item)
            print(f"Title: {title}, Rating: {rating}, Votes: {num_votes}, Quote: {quote}")
            movies.append({
                "title": title,
                "rating": rating,
                "num_votes": num_votes,
                "quote": quote
            })

    print(f"Total movies scraped: {len(movies)}")

    with open("douban_top250.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
        fieldnames = ["title", "rating", "num_votes", "quote"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(movies)

    print("Data has been written to douban_top250.csv")

if __name__ == "__main__":
    main()