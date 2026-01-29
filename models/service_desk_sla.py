# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ServiceDeskSLA(models.Model):
    _name = 'service.desk.sla'
    _description = 'Service Level Agreement'
    _order = 'priority desc, name'
    
    name = fields.Char(string='SLA Name', required=True)
    active = fields.Boolean(string='Active', default=True)
    
    # Conditions
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent')
    ], string='Priority', required=True)
    
    category_id = fields.Many2one('service.desk.category', string='Category',
                                  help='Leave empty to apply to all categories')
    
    # Time Limits (in hours)
    response_time = fields.Float(string='Response Time (Hours)', required=True,
                                  help='Maximum time to first response')
    resolution_time = fields.Float(string='Resolution Time (Hours)', required=True,
                                    help='Maximum time to resolve ticket')
    
    # Working Hours
    use_business_hours = fields.Boolean(string='Use Business Hours Only', default=True,
                                        help='Count only business hours (9-18, Mon-Fri)')
    
    # Statistics
    ticket_count = fields.Integer(string='Tickets', compute='_compute_stats')
    success_rate = fields.Float(string='Success Rate (%)', compute='_compute_stats',
                                help='Percentage of tickets meeting this SLA')
    
    # Description
    description = fields.Text(string='Description')
    
    def _compute_stats(self):
        for sla in self:
            tickets = self.env['service.desk.ticket'].search([
                ('sla_id', '=', sla.id)
            ])
            sla.ticket_count = len(tickets)
            
            if tickets:
                success = len(tickets.filtered(lambda t: not t.sla_failed))
                sla.success_rate = (success / len(tickets)) * 100
            else:
                sla.success_rate = 0
    
    @api.constrains('response_time', 'resolution_time')
    def _check_times(self):
        for sla in self:
            if sla.response_time <= 0 or sla.resolution_time <= 0:
                raise ValidationError('Time values must be positive')
            if sla.response_time > sla.resolution_time:
                raise ValidationError('Response time cannot be greater than resolution time')
