# -*- coding: utf-8 -*-

from odoo import models, fields, api


class ServiceDeskTeam(models.Model):
    _name = 'service.desk.team'
    _description = 'Service Desk Team'
    _order = 'sequence, name'
    
    name = fields.Char(string='Team Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    
    # Team Leader
    leader_id = fields.Many2one('res.users', string='Team Leader', 
                                domain=[('share', '=', False)])
    
    # Team Members
    member_ids = fields.Many2many('res.users', string='Team Members',
                                  domain=[('share', '=', False)])
    
    # Assignment Settings
    assignment_method = fields.Selection([
        ('manual', 'Manual Assignment'),
        ('balanced', 'Balanced (Least Tickets)'),
        ('random', 'Random')
    ], string='Assignment Method', default='manual', required=True)
    
    # Statistics
    ticket_count = fields.Integer(string='Active Tickets', 
                                   compute='_compute_ticket_stats')
    open_ticket_count = fields.Integer(string='Open Tickets',
                                        compute='_compute_ticket_stats')
    closed_ticket_count = fields.Integer(string='Closed This Month',
                                          compute='_compute_ticket_stats')
    avg_resolution_time = fields.Float(string='Avg Resolution Time (Hours)',
                                        compute='_compute_ticket_stats')
    
    # Working Hours
    use_working_hours = fields.Boolean(string='Use Working Hours', default=True)
    working_hours_start = fields.Float(string='Start Time', default=9.0)
    working_hours_end = fields.Float(string='End Time', default=18.0)
    
    # Email
    email = fields.Char(string='Team Email')
    
    # Description
    description = fields.Text(string='Description')
    
    # Color for UI
    color = fields.Integer(string='Color')
    
    @api.depends('member_ids')
    def _compute_ticket_stats(self):
        for team in self:
            tickets = self.env['service.desk.ticket'].search([
                ('team_id', '=', team.id)
            ])
            
            team.ticket_count = len(tickets.filtered(
                lambda t: t.stage_id not in ['closed', 'cancelled']))
            
            team.open_ticket_count = len(tickets.filtered(
                lambda t: t.stage_id in ['new', 'in_progress', 'pending']))
            
            # Closed this month
            from datetime import datetime
            first_day = datetime.now().replace(day=1, hour=0, minute=0, second=0)
            team.closed_ticket_count = len(tickets.filtered(
                lambda t: t.stage_id == 'closed' and t.date_closed and t.date_closed >= first_day))
            
            # Average resolution time
            resolved = tickets.filtered(lambda t: t.time_to_resolve > 0)
            if resolved:
                team.avg_resolution_time = sum(resolved.mapped('time_to_resolve')) / len(resolved)
            else:
                team.avg_resolution_time = 0
    
    def action_view_tickets(self):
        """Open tickets for this team"""
        return {
            'name': 'Tickets',
            'type': 'ir.actions.act_window',
            'res_model': 'service.desk.ticket',
            'view_mode': 'kanban,tree,form',
            'domain': [('team_id', '=', self.id)],
            'context': {'default_team_id': self.id}
        }
    
    def get_next_assignee(self):
        """Get next team member for assignment based on assignment method"""
        self.ensure_one()
        
        if not self.member_ids:
            return False
        
        if self.assignment_method == 'manual':
            return False
        elif self.assignment_method == 'random':
            import random
            return random.choice(self.member_ids).id
        elif self.assignment_method == 'balanced':
            # Find member with least open tickets
            member_tickets = {}
            for member in self.member_ids:
                count = self.env['service.desk.ticket'].search_count([
                    ('user_id', '=', member.id),
                    ('stage_id', 'in', ['new', 'in_progress', 'pending'])
                ])
                member_tickets[member.id] = count
            
            return min(member_tickets, key=member_tickets.get) if member_tickets else False
        
        return False
