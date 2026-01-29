# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta


class ServiceDeskTicket(models.Model):
    _name = 'service.desk.ticket'
    _description = 'Service Desk Ticket'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'priority desc, id desc'

    name = fields.Char(string='Ticket Number', required=True, copy=False, 
                       readonly=True, default='New')
    title = fields.Char(string='Title', required=True, tracking=True)
    description = fields.Html(string='Description', tracking=True)
    
    # Customer Information
    partner_id = fields.Many2one('res.partner', string='Customer', 
                                 required=True, tracking=True)
    partner_email = fields.Char(related='partner_id.email', string='Email', readonly=True)
    partner_phone = fields.Char(related='partner_id.phone', string='Phone', readonly=True)
    
    # Ticket Classification
    category_id = fields.Many2one('service.desk.category', string='Category', 
                                  required=True, tracking=True)
    tag_ids = fields.Many2many('service.desk.tag', string='Tags')
    
    # Assignment
    team_id = fields.Many2one('service.desk.team', string='Support Team', 
                              tracking=True, required=True)
    user_id = fields.Many2one('res.users', string='Assigned To', 
                             tracking=True, domain=[('share', '=', False)])
    
    # Priority & SLA
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent')
    ], string='Priority', default='1', required=True, tracking=True)
    
    sla_id = fields.Many2one('service.desk.sla', string='SLA Policy', tracking=True)
    sla_deadline = fields.Datetime(string='SLA Deadline', compute='_compute_sla_deadline', 
                                    store=True)
    sla_failed = fields.Boolean(string='SLA Failed', compute='_compute_sla_status', 
                                 store=True)
    
    # Status & Workflow
    stage_id = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('pending', 'Pending'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled')
    ], string='Stage', default='new', required=True, tracking=True, group_expand='_expand_stages')
    
    # Time Tracking
    create_date = fields.Datetime(string='Created On', readonly=True)
    date_assigned = fields.Datetime(string='Assigned On', tracking=True)
    date_resolved = fields.Datetime(string='Resolved On', readonly=True)
    date_closed = fields.Datetime(string='Closed On', readonly=True)
    
    time_to_assign = fields.Float(string='Time to Assign (Hours)', 
                                   compute='_compute_time_metrics', store=True)
    time_to_resolve = fields.Float(string='Time to Resolve (Hours)', 
                                    compute='_compute_time_metrics', store=True)
    time_spent = fields.Float(string='Time Spent (Hours)', tracking=True)
    
    # Solution & Resolution
    solution = fields.Html(string='Solution')
    resolution_notes = fields.Text(string='Resolution Notes')
    
    # Customer Satisfaction
    rating = fields.Selection([
        ('1', '⭐ Poor'),
        ('2', '⭐⭐ Fair'),
        ('3', '⭐⭐⭐ Good'),
        ('4', '⭐⭐⭐⭐ Very Good'),
        ('5', '⭐⭐⭐⭐⭐ Excellent')
    ], string='Customer Rating', tracking=True)
    feedback = fields.Text(string='Customer Feedback')
    
    # Channel
    channel = fields.Selection([
        ('email', 'Email'),
        ('phone', 'Phone'),
        ('portal', 'Customer Portal'),
        ('chat', 'Live Chat'),
        ('other', 'Other')
    ], string='Channel', default='email', required=True)
    
    # Color for kanban
    color = fields.Integer(string='Color Index')
    
    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('service.desk.ticket') or 'New'
        
        if 'user_id' in vals and vals.get('user_id'):
            vals['date_assigned'] = fields.Datetime.now()
        
        ticket = super(ServiceDeskTicket, self).create(vals)
        
        # Auto-assign SLA based on priority and category
        if not ticket.sla_id:
            ticket._auto_assign_sla()
        
        return ticket
    
    def write(self, vals):
        # Track assignment date
        if 'user_id' in vals and vals.get('user_id') and not self.date_assigned:
            vals['date_assigned'] = fields.Datetime.now()
        
        # Track resolution date
        if 'stage_id' in vals:
            if vals['stage_id'] == 'resolved' and not self.date_resolved:
                vals['date_resolved'] = fields.Datetime.now()
            elif vals['stage_id'] == 'closed' and not self.date_closed:
                vals['date_closed'] = fields.Datetime.now()
        
        return super(ServiceDeskTicket, self).write(vals)
    
    @api.depends('sla_id', 'priority', 'create_date')
    def _compute_sla_deadline(self):
        for ticket in self:
            if ticket.sla_id and ticket.create_date:
                hours = ticket.sla_id.response_time
                ticket.sla_deadline = ticket.create_date + timedelta(hours=hours)
            else:
                ticket.sla_deadline = False
    
    @api.depends('sla_deadline', 'stage_id')
    def _compute_sla_status(self):
        now = fields.Datetime.now()
        for ticket in self:
            if ticket.sla_deadline and ticket.stage_id not in ['resolved', 'closed']:
                ticket.sla_failed = now > ticket.sla_deadline
            else:
                ticket.sla_failed = False
    
    @api.depends('create_date', 'date_assigned', 'date_resolved')
    def _compute_time_metrics(self):
        for ticket in self:
            if ticket.create_date and ticket.date_assigned:
                delta = ticket.date_assigned - ticket.create_date
                ticket.time_to_assign = delta.total_seconds() / 3600
            else:
                ticket.time_to_assign = 0
            
            if ticket.create_date and ticket.date_resolved:
                delta = ticket.date_resolved - ticket.create_date
                ticket.time_to_resolve = delta.total_seconds() / 3600
            else:
                ticket.time_to_resolve = 0
    
    def _auto_assign_sla(self):
        """Automatically assign SLA policy based on priority and category"""
        for ticket in self:
            sla = self.env['service.desk.sla'].search([
                ('priority', '=', ticket.priority),
                ('category_id', '=', ticket.category_id.id)
            ], limit=1)
            
            if not sla:
                sla = self.env['service.desk.sla'].search([
                    ('priority', '=', ticket.priority),
                    ('category_id', '=', False)
                ], limit=1)
            
            if sla:
                ticket.sla_id = sla.id
    
    @api.model
    def _expand_stages(self, stages, domain, order):
        """Show all stages in kanban view"""
        return ['new', 'in_progress', 'pending', 'resolved', 'closed', 'cancelled']
    
    def action_assign_to_me(self):
        """Assign ticket to current user"""
        self.write({
            'user_id': self.env.user.id,
            'stage_id': 'in_progress'
        })
    
    def action_mark_in_progress(self):
        self.write({'stage_id': 'in_progress'})
    
    def action_mark_pending(self):
        self.write({'stage_id': 'pending'})
    
    def action_resolve(self):
        if not self.solution:
            raise ValidationError('Please provide a solution before resolving the ticket.')
        self.write({'stage_id': 'resolved'})
    
    def action_close(self):
        self.write({'stage_id': 'closed'})
    
    def action_reopen(self):
        self.write({
            'stage_id': 'in_progress',
            'date_resolved': False,
            'date_closed': False
        })
    
    def action_cancel(self):
        self.write({'stage_id': 'cancelled'})
    
    @api.constrains('priority')
    def _check_priority(self):
        for ticket in self:
            if ticket.priority not in ['0', '1', '2', '3']:
                raise ValidationError('Invalid priority value')


class ServiceDeskTag(models.Model):
    _name = 'service.desk.tag'
    _description = 'Ticket Tag'
    
    name = fields.Char(string='Tag Name', required=True)
    color = fields.Integer(string='Color')
    
    _sql_constraints = [
        ('name_uniq', 'unique (name)', 'Tag name must be unique!')
    ]
