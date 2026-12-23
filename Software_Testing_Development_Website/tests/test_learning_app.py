import unittest

from Learning_app import IMAGE_TOPIC_GROUPS, TOPICS, TOPICS_BY_SLUG, app


class LearningWebsiteTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_lists_learning_topics(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Learning Hub", response.data)
        self.assertIn(b'class="brand-logo"', response.data)
        self.assertIn(b"Software testing foundations", response.data)
        self.assertIn(b"Browser automation with Playwright", response.data)

    def test_topic_page_shows_learning_material(self):
        response = self.client.get("/topics/robot-framework")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"What you will learn", response.data)
        self.assertIn(b"Robot Framework User Guide", response.data)

    def test_core_and_specialized_testing_topics_are_available(self):
        for slug in (
            "test-levels",
            "risk-based-testing",
            "performance-testing",
            "security-testing",
            "accessibility-testing",
            "mobile-testing",
        ):
            with self.subTest(slug=slug):
                response = self.client.get(f"/topics/{slug}")
                self.assertEqual(response.status_code, 200)

    def test_all_topics_from_reference_images_are_listed(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'id="category-filter"', response.data)
        for category, titles in IMAGE_TOPIC_GROUPS.items():
            self.assertIn(category.encode(), response.data)
            for title in titles:
                with self.subTest(category=category, title=title):
                    self.assertIn(title.encode(), response.data)

    def test_all_topic_routes_have_unique_slugs(self):
        self.assertEqual(len(TOPICS_BY_SLUG), len(TOPICS))

    def test_unknown_topic_returns_not_found(self):
        response = self.client.get("/topics/not-a-topic")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
