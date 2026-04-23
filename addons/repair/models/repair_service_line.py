from odoo import fields, models


class RepairServiceLine(models.Model):
    _name = 'repair.service.line'
    _description = "Repair Service Line"

    description = fields.Char()
    sequence = fields.Integer('Sequence', default=0)
    product_id = fields.Many2one(
        'product.product', string='Service',
        domain="[('type', '=', 'service'), '|', ('company_id', '=', company_id), ('company_id', '=', False)]",
        check_company=True)
    repair_id = fields.Many2one('repair.order', check_company=True, index='btree_not_null', copy=False, ondelete='cascade')
    uom_id = fields.Many2one(
        'uom.uom', 'Unit', related='product_id.uom_id')
    quantity = fields.Float(
        'Quantity', digits='Product Unit', required=True, default=1.0)
    company_id = fields.Many2one(
        'res.company', 'Company', index=True)
    sale_line_id = fields.One2many('sale.order.line', 'repair_service_line_id', 'Sale Line', index='btree_not_null')
    invoice_line_id = fields.One2many('account.move.line', 'repair_service_line_id', string='Invoice Line', index='btree_not_null')

    def create(self, vals_list):
        print(vals_list)
        repair_service_line = super().create(vals_list)
        print(self.sale_line_id, self.repair_id.sale_order_id)
        for line in repair_service_line:
            print(line.sale_line_id, line.repair_id.sale_order_id)
            if not line.sale_line_id and line.repair_id.sale_order_id:
                line._create_repair_service_sale_order_line()
            if not line.invoice_line_id and line.repair_id.invoice_ids.filtered(lambda inv: inv.state == 'draft'):
                line._create_repair_invoice_line()
        return repair_service_line

    def write(self, vals):
        res = super().write(vals)
        if 'quantity' in vals:
            for line in self:
                if not line.sale_line_id and self.repair_id.sale_order_id:
                    line._create_repair_service_sale_order_line()
                elif line.sale_line_id:
                    line.sale_line_id.product_uom_qty = vals.get('quantity')

                if not line.invoice_line_id and line.repair_id.invoice_ids.filtered(lambda inv: inv.state == 'draft'):
                    line._create_repair_invoice_line()
                elif line.invoice_line_id:
                    line.invoice_line_id.quantity = vals.get('quantity')
        return res

    def unlink(self):
        # to check if should be split into 2 methods
        self.filtered(
            lambda r: r.repair_id and r.sale_line_id
        ).mapped('sale_line_id').write({'product_uom_qty': 0.0})

        self.filtered(
            lambda r: r.repair_id and r.invoice_line_id
        ).mapped('invoice_line_id').write({'quantity': 0.0})
        return super().unlink()

    def _create_repair_service_sale_order_line(self):
        if not self:
            return
        so_line_vals = []
        for repair_service_line in self:
            if not repair_service_line.repair_id.sale_order_id:
                continue
            so_line_vals.append({
                'order_id': repair_service_line.repair_id.sale_order_id.id,
                'product_id': repair_service_line.product_id.id,
                'product_uom_qty': repair_service_line.quantity,
                'product_uom_id': repair_service_line.uom_id.id,
                'qty_delivered': repair_service_line.quantity if repair_service_line.repair_id.state == 'done' else 0.0,
                'price_unit': 0.0 if repair_service_line.repair_id.under_warranty else repair_service_line.product_id.lst_price,
                'repair_service_line_id': repair_service_line.id,
            })
        self.env['sale.order.line'].create(so_line_vals)

    def _create_repair_invoice_line(self):
        if not self:
            return
        invoice_lines_vals = []
        for repair_service_line in self:
            account_move = repair_service_line.repair_id.invoice_ids.filtered(lambda inv: inv.state == 'draft')
            if repair_service_line.invoice_line_id or not account_move:
                continue
            invoice_lines_vals.append({
                'move_id': account_move.id, ## to check
                'product_id': repair_service_line.product_id.id,
                'quantity': repair_service_line.quantity,
                'product_uom_id': repair_service_line.uom_id.id,
                'price_unit': 0.0 if repair_service_line.repair_id.under_warranty else repair_service_line.product_id.lst_price,
                'repair_service_line_id': repair_service_line.id,
            })
        self.env['account.move.line'].create(invoice_lines_vals)

    def _set_service_qty_delivered(self):
        for line in self.sale_line_id:
            line.qty_delivered = line.product_uom_qty
