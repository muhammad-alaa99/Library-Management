from odoo import fields,models,api,_

class LibraryBookServices(models.Model):
    _name = 'library.book.service'
    _inherit = ["mail.activity.mixin", "mail.thread"]

    sercice_lines_ids=fields.One2many('library.book.service.line','service_book_id')
    book_id = fields.Many2one('library.book', string='Book')
    borrower_id = fields.Many2one('res.partner', string='Borrower', required=True)
    invoce_count=fields.Integer(compute="_compute_invoice_count")
    def action_create_invoice(self):
        invoice_vals = {
            'partner_id': self.borrower_id.id,
            'move_type': 'out_invoice',
            'invoice_line_ids': [(0, 0, {
                'product_id': line.service_id.id,
                'quantity': line.service_qty,
            }) for line in self.sercice_lines_ids]
        }

        invoice = self.env['account.move'].create(invoice_vals)

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': invoice.id,
            'view_mode': 'form',
            'target': 'current',
            'context': {'default_move_type': 'out_invoice'},
        }

    def _compute_invoice_count(self):
        self.invoce_count=self.env['account.move'].sudo().search_count([
                ('partner_id', '=', self.borrower_id.id),
                ('move_type', 'in', ['out_invoice','in_invoice'])
            ])
    
    def action_view_invoices(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Invoices',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'domain': [('partner_id', '=', self.borrower_id.id), ('move_type', 'in', ['out_invoice','in_invoice'])],
            'target': 'current',
        }

class LibraryBookServicesLine(models.Model):
    _name = 'library.book.service.line'
    _description = 'Library Book Services'
    
    service_book_id=fields.Many2one('library.book.service',ondelete="cascade")
    book_id = fields.Many2one('library.book', string='Book',related='service_book_id.book_id')
    service_id=fields.Many2one('product.product','Service',required=True)
    price=fields.Float(related='service_id.lst_price')
    service_qty=fields.Float('Quantity')