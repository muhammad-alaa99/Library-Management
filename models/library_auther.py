from odoo import fields,models,api,_

class LibraryAuthor(models.Model):
    _name = 'library.author'
    _inherit = ["mail.activity.mixin", "mail.thread"]
    _description = 'Library Author'
    
    name = fields.Char(string='Full Name', required=True)
    author_image=fields.Binary()
    biography = fields.Html(string='Biography')
    book_count = fields.Integer(string='Books Count', compute='_compute_book_count')

    @api.depends('name')
    def _compute_book_count(self):
        for author in self:
            author.book_count = self.env['library.book'].sudo().search_count([('author_ids', 'in', author.id)])

    def action_view_books(self):
        self.ensure_one()
        return {
            'name': 'Books',
            'type': 'ir.actions.act_window',
            'res_model': 'library.book',
            'view_mode': 'list,form',
            'domain': [('author_ids', 'in', self.id)],
            'context': {'default_author_ids': [(6, 0, [self.id])]},
        }