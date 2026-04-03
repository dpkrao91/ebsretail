# Part of Odoo. See LICENSE file for full copyright and licensing details.

import contextlib
import requests

from lxml import etree
from unittest import mock

from odoo.addons.l10n_hu_edi.tests.common import L10nHuEdiTestCommon
from odoo.addons.l10n_hu_edi.models.l10n_hu_edi_connection import XML_NAMESPACES
from odoo.tests import tagged
from odoo.tools.misc import file_open


@tagged('post_install', '-at_install', 'post_install_l10n')
class TestApiMocked(L10nHuEdiTestCommon):

    def test_fetching_bills_from_nav(self):
        self.assertEqual(self.company.l10n_hu_edi_server_mode, 'test')
        wizard = self.env['l10n_hu_edi.receive.bills.wizard'].create({})
        with self.patch_post():
            action = wizard.action_receive_bills()
        move_ids = action['params']['next']['domain'][0][2]
        moves = self.env['account.move'].browse(move_ids)
        self.assertRecordValues(moves, [
            {'ref': 'INV/2026/00003', 'move_type': 'in_invoice', 'amount_total': 771.75},
            {'ref': 'INV/2026/00004', 'move_type': 'in_invoice', 'amount_total': 298.45},
            {'ref': 'BATCH_MOD_2026_0002-1', 'move_type': 'in_refund', 'amount_total': 771.75},
            {'ref': 'BATCH_MOD_2026_0002-2', 'move_type': 'in_refund', 'amount_total': 298.45},
        ])

    # === Helpers === #

    @contextlib.contextmanager
    def patch_post(self, responses=None):
        test_case = self

        class MockedSession:
            def post(self, url, data, headers, timeout=None):
                prod_url = 'https://api.onlineszamla.nav.gov.hu/invoiceService/v3'
                demo_url = 'https://api-test.onlineszamla.nav.gov.hu/invoiceService/v3'
                mocked_requests = ['queryInvoiceDigest', 'queryInvoiceData']

                base_url, __, service = url.rpartition('/')
                if base_url not in (prod_url, demo_url) or service not in mocked_requests:
                    test_case.fail(f'Invalid POST url: {url}')

                batch_suffix = '_batch' if b'batchIndex' in data else ''
                with file_open(f'l10n_hu_edi_receive/tests/mocked_requests/{service + batch_suffix}_request.xml', 'rb') as expected_request_file:
                    test_case.assertXmlTreeEqual(
                        test_case.get_xml_tree_from_string(data),
                        test_case.get_xml_tree_from_string(expected_request_file.read()),
                    )

                mock_response = mock.Mock(spec=requests.Response)
                mock_response.status_code = 200
                mock_response.headers = ''

                if service == 'queryInvoiceDigest':
                    suffix = 'queryInvoiceDigest_response'
                else:
                    query = (etree.fromstring(data)).find('api:invoiceNumberQuery', namespaces=XML_NAMESPACES)
                    suffix = query.findtext('api:invoiceNumber', namespaces=XML_NAMESPACES).replace('/', '_')
                    if batch_index := query.findtext('api:batchIndex', namespaces=XML_NAMESPACES):
                        suffix += ('_' + batch_index)

                with file_open(f'l10n_hu_edi_receive/tests/mocked_requests/{suffix}.xml', 'r') as response_file:
                    mock_response.text = response_file.read()

                return mock_response

            def close(self):
                pass

        with mock.patch('odoo.addons.l10n_hu_edi.models.l10n_hu_edi_connection.requests.Session', side_effect=MockedSession, autospec=True):
            yield
