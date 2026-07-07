import httpx
from bs4 import BeautifulSoup


class WebLoader:

    def fetch_page(self, url: str):

        try:
            response = httpx.get(url, timeout=10)

            soup = BeautifulSoup(response.text, "lxml")

            paragraphs = soup.find_all("p")

            text = " ".join([p.get_text() for p in paragraphs])

            return text[:3000]  # limit tokens

        except Exception:
            return ""