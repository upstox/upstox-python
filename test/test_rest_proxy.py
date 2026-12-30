import unittest

from upstox_client.configuration import Configuration
from upstox_client.rest import RESTClientObject


class TestRestProxyCredentials(unittest.TestCase):

    def test_proxy_credentials_are_sent_as_a_proxy_authorization_header(self):
        configuration = Configuration()
        configuration.proxy = 'http://proxy-user:proxy-pass@proxy.example.com:8080'

        rest = RESTClientObject(configuration)
        headers = rest.pool_manager.proxy_headers

        self.assertIsNotNone(headers, 'no Proxy-Authorization header was built')
        self.assertIn('proxy-authorization', headers)
        self.assertEqual(headers['proxy-authorization'], 'Basic cHJveHktdXNlcjpwcm94eS1wYXNz')
        self.assertEqual(rest.pool_manager.proxy.host, 'proxy.example.com')
        self.assertEqual(rest.pool_manager.proxy.port, 8080)

    def test_proxy_without_credentials_is_used_as_given(self):
        configuration = Configuration()
        configuration.proxy = 'http://proxy.example.com:8080'

        rest = RESTClientObject(configuration)

        self.assertEqual(rest.pool_manager.proxy.host, 'proxy.example.com')
        self.assertEqual(rest.pool_manager.proxy_headers, {})


if __name__ == '__main__':
    unittest.main()
