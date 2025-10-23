from odoo import fields,models,api,_

class LibraryBook(models.Model):
    _name = 'library.book'
    _inherit = ["mail.activity.mixin", "mail.thread"]
    _description = 'Library Book'
    
    name = fields.Char(string='Title', required=True)
    cover_image = fields.Binary(string='Cover Image')
    isbn = fields.Char(string='ISBN',required=True,help="International Standard Book Number")
    num_copies=fields.Integer(string='Num.Copies')
    num_available_copies=fields.Integer(string='Num.A Copies',compute="_compute_available_copies")
    author_ids = fields.Many2many('library.author', string='Authors',required=True)
    published_date = fields.Date(string='Published Date')
    summary = fields.Html(string='Summary')
    is_available = fields.Boolean(string='Is Available', compute='_compute_is_available')
    rental_ids = fields.One2many('library.rental', 'book_id', string='Rentals')
    rental_count=fields.Integer(compute="_compute_rental_count")
    
    service_line_ids = fields.One2many('library.book.service.line', 'book_id', string='Service Lines')

    @api.depends('rental_ids.state','num_available_copies')
    def _compute_is_available(self):
        for record in self.sudo():
            record.is_available= record.num_available_copies > 0
            
    
    
    @api.depends('num_copies','rental_ids.state')
    def _compute_available_copies(self):
        for record in self:
            rented_count = self.env['library.rental'].sudo().search_count([
                ('book_id', '=', record.id),
                ('state', 'in', ['rented','lost'])
            ])
            record.num_available_copies = max(record.num_copies - rented_count, 0)
            
    @api.depends()
    def _compute_rental_count(self):
        for record in self:
            record.rental_count=self.env['library.rental'].sudo().search_count([('book_id','=',record.id),('state','=','rented')])
    
    def action_view_rental_book(self):
        self.ensure_one()
        return {
            'name': 'Rental Book',
            'type': 'ir.actions.act_window',
            'res_model': 'library.rental',
            'view_mode': 'list,form',
            'domain': [('book_id', '=', self.id),('state', '=', 'rented')],
            'context': {'default_book_id': self.id},
        }