import unittest

from app import app


class LearningHubTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_page_lists_learning_topics(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Software testing foundations", response.data)
        self.assertIn(b"Browser automation with Playwright", response.data)

    def test_topic_page_shows_learning_content_and_resources(self):
        response = self.client.get("/topics/robot-framework")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Robot Framework", response.data)
        self.assertIn(b"Robot Framework User Guide", response.data)

    def test_unknown_topic_returns_not_found(self):
        response = self.client.get("/topics/not-a-real-topic")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
