import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_links import check  # noqa: E402

URL = "https://host.test/page"


def state(*answers):
    """The verdict and the number of requests for a list of scripted answers."""
    queue, calls = list(answers), []

    def get(url, timeout):
        calls.append(url)
        answer = queue.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return answer if isinstance(answer, tuple) else (answer, url)
    return check(URL, get=get, sleep=lambda _: None)[0], len(calls)


class LinkCheck(unittest.TestCase):
    def test_working(self):
        self.assertEqual(state(200), ("ok", 1))

    def test_redirect(self):
        self.assertEqual(state((200, "https://host.test/new")), ("moved", 1))

    def test_closed_to_scripts_is_not_gone(self):
        for code in (401, 403, 429):
            self.assertEqual(state(code), ("manual", 1))

    def test_one_network_failure_is_retried(self):
        self.assertEqual(state(TimeoutError("slow"), 200), ("ok", 2))

    def test_no_answer_is_not_gone(self):
        self.assertEqual(state(*[OSError("down")] * 3), ("manual", 3))

    def test_server_error_is_not_gone(self):
        self.assertEqual(state(503, 503, 404), ("manual", 3))

    def test_gone_only_when_repeated(self):
        self.assertEqual(state(404, 404, 404), ("gone", 3))
        self.assertEqual(state(404, 200), ("ok", 2))


if __name__ == "__main__":
    unittest.main()
