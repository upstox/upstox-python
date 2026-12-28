import unittest

from upstox_client.configuration import Configuration


class TestConfigurationSandbox(unittest.TestCase):

    def test_sandbox_argument_is_honoured_after_a_default_configuration(self):
        live = Configuration()
        self.assertEqual(live.host, "https://api.upstox.com")
        self.assertFalse(live.sandbox)

        sandbox = Configuration(sandbox=True)
        self.assertTrue(sandbox.sandbox)
        self.assertEqual(sandbox.host, "https://api-sandbox.upstox.com")
        self.assertEqual(sandbox.order_host, "https://api-sandbox.upstox.com")

        again = Configuration(sandbox=True)
        self.assertTrue(again.sandbox)
        self.assertEqual(again.host, "https://api-sandbox.upstox.com")

    def test_default_configuration_is_still_a_copy_of_the_default(self):
        first = Configuration()
        first.access_token = "token-from-first"

        second = Configuration()
        self.assertEqual(second.access_token, "")
        self.assertFalse(second.sandbox)


if __name__ == "__main__":
    unittest.main()
