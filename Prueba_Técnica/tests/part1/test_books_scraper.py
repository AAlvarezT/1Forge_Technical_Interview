from decimal import Decimal
from unittest.mock import Mock

import pytest
import requests

from forge_interview.books import scraper
from forge_interview.books.parser import parse_book_detail
from forge_interview.books.scraper import CatalogClient, ScraperConfig, run_scraper
from forge_interview.books.storage import BookStore

DETAIL = """
<ul class="breadcrumb"><li><a>Home</a></li><li><a>Books</a></li>
<li><a>Poetry</a></li><li>A Light in the Attic</li></ul>
<div class="product_main"><h1>A Light in the Attic</h1>
<p class="price_color">£51.77</p><p class="star-rating Three"></p></div>
<table class="table-striped">
    <tr><th>UPC</th><td>a897fe39b1053632</td></tr>
    <tr><th>Availability</th><td>In stock (22 available)</td></tr>
</table>
"""
LISTING = """
<article class="product_pod"><h3><a href="one/index.html">One</a></h3></article>
<li class="next"><a href="/catalogue/page-2.html">next</a></li>
"""
LISTING_TWO = """
<article class="product_pod"><h3><a href="two/index.html">Two</a></h3></article>
"""


def test_parse_detail_fields():
    book = parse_book_detail(DETAIL, "https://books.toscrape.com/one/index.html")
    assert (book.upc, book.title, book.category) == (
        "a897fe39b1053632",
        "A Light in the Attic",
        "Poetry",
    )
    assert (book.price_gbp, book.rating, book.stock) == (Decimal("51.77"), 3, 22)
    assert book.url.endswith("/one/index.html")
    assert book.extracted_at.utcoffset().total_seconds() == 0


def test_detail_without_upc_cannot_be_persisted():
    with pytest.raises(ValueError, match="UPC"):
        parse_book_detail(DETAIL.replace("UPC", "unknown"), "https://books.toscrape.com/")


def test_pagination_and_resume_after_interrupt(tmp_path, monkeypatch):
    config = ScraperConfig(db=tmp_path / "books.sqlite3", limit=2)
    home = scraper.CATALOG_URL
    first = home + "one/index.html"
    page_two = home + "catalogue/page-2.html"
    second = home + "catalogue/two/index.html"
    outcomes = {
        home: LISTING,
        first: DETAIL,
        page_two: LISTING_TWO,
        second: DETAIL.replace("a897fe39b1053632", "b000000000000002"),
    }
    urls = []

    def fetch(client, url):
        urls.append(url)
        if url == second and urls.count(second) == 1:
            raise KeyboardInterrupt
        return outcomes[url]

    monkeypatch.setattr(CatalogClient, "get_html", fetch)
    with pytest.raises(KeyboardInterrupt):
        run_scraper(config)
    with BookStore(config.db) as store:
        assert store.count() == 1
        assert store.contains_url(first)

    assert run_scraper(config) == 2
    assert urls == [home, first, page_two, second, home, page_two, second]
    assert run_scraper(config) == 2
    assert len(urls) == 7


def response(status):
    result = requests.Response()
    result.status_code = status
    result.url = scraper.CATALOG_URL
    result._content = b"<html></html>"
    return result


def test_retries_with_backoff_and_delays_next_request(tmp_path, monkeypatch):
    session = Mock()
    session.get.side_effect = [
        requests.Timeout("timeout"),
        response(503),
        response(200),
        response(200),
    ]
    waits = []
    monkeypatch.setattr(scraper.time, "sleep", waits.append)
    client = CatalogClient(session, ScraperConfig(db=tmp_path / "books.db", delay=1.5))

    assert client.get_html(scraper.CATALOG_URL) == "<html></html>"
    assert client.get_html(scraper.CATALOG_URL) == "<html></html>"
    assert waits == [1.5, 2, 1.5]
    assert session.get.call_count == 4


@pytest.mark.parametrize("status, attempts", [(403, 1), (429, 1), (503, 2)])
def test_request_limits(tmp_path, monkeypatch, status, attempts):
    session = Mock()
    session.get.return_value = response(status)
    monkeypatch.setattr(scraper.time, "sleep", lambda seconds: None)
    client = CatalogClient(session, ScraperConfig(db=tmp_path / "books.db", max_retries=1))

    with pytest.raises(requests.HTTPError):
        client.get_html(scraper.CATALOG_URL)
    assert session.get.call_count == attempts
