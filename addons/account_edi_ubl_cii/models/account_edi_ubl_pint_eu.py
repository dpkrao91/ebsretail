from odoo import models

from odoo.addons.account_edi_ubl_cii.models.account_edi_common import EUROPEAN_ECONOMIC_AREA_COUNTRY_CODES
from odoo.addons.account_edi_ubl_cii.models.account_edi_ubl_pint import pint_documents


class AccountEdiUBLPintEU(models.AbstractModel):
    _name = "account.edi.ubl_pint_eu"
    _inherit = 'account.edi.ubl_pint'
    _description = "UBL PINT EU"

    @pint_documents('_ubl_add_customization_id_node', ['pint_invoice', 'pint_credit_note'])
    def _ubl_add_customization_id_node_general(self, vals):
        # EXTENDS account.edi.ubl
        super()._ubl_add_customization_id_node(vals)
        vals['document_node']['cbc:CustomizationID']['_text'] = 'urn:cen.eu:en16931:2017#compliant#urn:fdc:peppol.eu:2017:poacc:billing:3.0'

    @pint_documents('_ubl_add_profile_id_node', ['pint_invoice', 'pint_credit_note'])
    def _ubl_add_profile_id_node_general(self, vals):
        # EXTENDS account.edi.ubl
        super()._ubl_add_profile_id_node(vals)
        vals['document_node']['cbc:ProfileID']['_text'] = 'urn:fdc:peppol.eu:2017:poacc:billing:01:1.0'

    @pint_documents('_ubl_invoice_update_delivery_node_from_delivery_address', ['pint_invoice', 'pint_credit_note'])
    def _ubl_invoice_update_delivery_node_from_delivery_address_general(self, vals, node):
        # EXTENDS account.edi.ubl_pint
        # Intracom delivery inside European area.
        node = super()._ubl_invoice_update_delivery_node_from_delivery_address(vals, node)
        invoice = vals['invoice']
        customer = vals['customer']
        supplier = vals['supplier']
        if (
            customer.country_id.code in EUROPEAN_ECONOMIC_AREA_COUNTRY_CODES
            and supplier.country_id.code in EUROPEAN_ECONOMIC_AREA_COUNTRY_CODES
            and supplier.country_id != customer.country_id
        ):
            node['cbc:ActualDeliveryDate']['_text'] = invoice.invoice_date
        return node

    @pint_documents('_ubl_invoice_update_add_payment_means_nodes', ['pint_invoice', 'pint_credit_note'])
    def _ubl_invoice_update_add_payment_means_nodes_general(self, vals):
        # EXTENDS account.edi.ubl_pint
        super()._ubl_invoice_update_add_payment_means_nodes(vals)
        # [DK] In Denmark payment code 30 is not allowed. Hardcode to 1 ("unknown")
        # as we cannot deduce this information from the invoice.
        customer = vals['customer'].commercial_partner_id
        if customer.country_code == 'DK':
            nodes = vals['document_node']['cac:PaymentMeans']
            for node in nodes:
                node['cbc:PaymentMeansCode']['_text'] = 1
                node['cbc:PaymentMeansCode']['name'] = 'unknown'

    @pint_documents('_ubl_add_billing_reference_nodes', ['pint_credit_note'])
    def _ubl_add_billing_reference_nodes_credit_note(self, vals):
        # EXTENDS account.edi.xml.ubl_pint
        super()._ubl_add_billing_reference_nodes(vals)

        # [NL-R-001] For suppliers in the Netherlands, if the document is a creditnote, the document MUST
        # contain an invoice reference (cac:BillingReference/cac:InvoiceDocumentReference/cbc:ID)
        credit_note = vals['invoice']
        nodes = vals['document_node']['cac:BillingReference']
        if (
                vals['supplier'].country_code == 'NL'
                and vals['document_type'] == 'credit_note'
                and credit_note.ref
                and not nodes
        ):
            nodes.append({
                'cac:InvoiceDocumentReference': {
                    'cbc:ID': {'_text': credit_note.ref},
                }
            })
