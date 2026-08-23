from src.rag.retriever import ReviewRetriever


def test_search_returns_results():

    retriever = ReviewRetriever()

    results = retriever.search("best biryani, spicy, fast delivery", top_k=5)
    assert len(results) > 0, "Expected at least one result for a biryani query"
    assert len(results) <= 5


def test_search_results_have_required_fields():

    retriever = ReviewRetriever()

    results = retriever.search("good pizza with fast delivery", top_k=3)

    for r in results:
        assert "restaurant_id" in r
        assert "restaurant_name" in r
        assert "review_text" in r
        assert "rating" in r
        assert "similarity_score" in r
        assert 0 <= r["similarity_score"] <= 1


def test_search_by_restaurant_only_returns_that_restaurant():

    retriever = ReviewRetriever()

    # r1 is Arsalan, a Mughlai/biryani place in Kolkata from seed data
    results = retriever.search_by_restaurant("tender flavorful biryani", restaurant_id="r1", top_k=3)

    assert len(results) > 0, "Expected at least one matching review for restaurant r1"

    for r in results:
        assert r["restaurant_id"] == "r1", "search_by_restaurant() returned a result from another restaurant"


def print_eyeball_check(query: str, top_k: int = 4):

    """This is not an assert-based test — prints results so that we can manually judge
    relevance."""

    retriever = ReviewRetriever()

    print(f"\nQuery: {query}")
    print("-" * 60)

    results = retriever.search(query, top_k=top_k)

    for r in results:
        print(f"Restaurant: {r['restaurant_name']}")
        print(f"Score: {r['similarity_score']:.3f} | Rating: {r['rating']}")
        print(f'Review: "{r["review_text"]}"')

    print("-" * 60)


def run_all_tests():

    test_search_returns_results()
    test_search_results_have_required_fields()
    test_search_by_restaurant_only_returns_that_restaurant()
    print("All retriever structural tests passed!!!\n")

    print("======== Manual relevance check ========")
    print_eyeball_check("best biryani, spicy, fast delivery")
    print_eyeball_check("good burger, juicy patty")
    print_eyeball_check("authentic Bengali food")
    print_eyeball_check("Creamy butter chicken")
    print_eyeball_check("slow delivery, disappointing experience")


if __name__ == "__main__":

    run_all_tests()