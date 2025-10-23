from odoo import api,fields,models,_
from odoo.exceptions import ValidationError
from datetime import datetime

class LibraryRental(models.Model):
    _name = 'library.rental'
    _inherit = ["mail.activity.mixin", "mail.thread"]
    _description = 'Library Rental'
    
    book_id = fields.Many2one('library.book', string='Book', required=True,ondelete="cascade")
    borrower_id = fields.Many2one('res.partner', string='Borrower', required=True)
    rental_date = fields.Datetime(string='Rental Date', default=lambda self: fields.Datetime.now())
    return_date = fields.Datetime(string='Return Date')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('rented', 'Rented'),
        ('returned', 'Returned'),
        ('lost', 'Lost')
    ], string='State', default='draft')
    
    
    
    @api.constrains('book_id','state')
    def _check_book_availability(self):
        for record in self:
            if record.state=='rented':
                already_rental=self.sudo().search_count([
                        ('book_id','=',record.book_id.id),
                        ('state','=','rented'),
                        ('return_date','=',False),
                        ('id','!=',record.id)
                        
                    ])
                if already_rental >= record.book_id.num_copies:
                    raise ValidationError(_("No available copies for this book!"))

    def action_confirm_rental(self):
        for rec in self:
            if rec.state=='draft':
                rec.write({
                    'state':'rented',
                    'rental_date':rec.rental_date or datetime.now()
                })


    def action_return_rental(self):
        for rec in self:
            if rec.state in ['rented','lost']:
                rec.write({
                    'state':'returned',
                    'return_date':rec.return_date or datetime.now()
                })
    def action_lost_book(self):
        for rec in self:
            if rec.state=='rented':
                rec.write({
                    'state':'lost',
                })
