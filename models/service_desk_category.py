# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ServiceDeskCategory(models.Model):
    _name = 'service.desk.category'
    _description = 'Ticket Category'
    _order = 'sequence, name'
    
    name = fields.Char(string='Category Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    
    # Parent/Child hierarchy
    parent_id = fields.Many2one('service.desk.category', string='Parent Category',
                                ondelete='cascade')
    child_ids = fields.One2many('service.desk.category', 'parent_id', 
                                string='Sub-Categories')
    
    # Team assignment
    team_id = fields.Many2one('service.desk.team', string='Default Team',
                             help='Default team for tickets in this category')
    
    # Statistics
    ticket_count = fields.Integer(string='Tickets', compute='_compute_ticket_count')
    
    # Description
    description = fields.Text(string='Description')
    
    # Color for UI
    color = fields.Integer(string='Color')
    
    _sql_constraints = [
        ('name_uniq', 'unique (name)', 'Category name must be unique!')
    ]
    
    def _compute_ticket_count(self):
        for category in self:
            category.ticket_count = self.env['service.desk.ticket'].search_count([
                ('category_id', '=', category.id)
            ])
    
    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if not self._check_recursion():
            raise ValidationError('You cannot create recursive categories.')
