# -*- coding: utf-8 -*-
{
    'name': 'Service Desk & Ticketing System',
    'version': '17.0.1.0.0',
    'category': 'Services',
    'summary': 'Professional helpdesk and support ticket management with SLA tracking',
    'description': """
        Service Desk & Ticketing System
        ================================
        A comprehensive helpdesk solution for managing customer support tickets:
        
        Key Features:
        * Multi-channel ticket creation (email, phone, portal)
        * Priority-based ticket management with SLA tracking
        * Support team organization and workload distribution
        * Automated ticket assignment and escalation
        * Time tracking and productivity analytics
        * Customer satisfaction ratings (CSAT)
        * Knowledge base article suggestions
        * Rich ticket history and communication log
        * Advanced reporting and dashboards
        * Email integration and notifications
        * Customizable ticket categories and types
        
        Perfect for:
        * IT Help Desk
        * Customer Support Centers
        * Technical Support Teams
        * Service Companies
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    'depends': ['base', 'web', 'mail'],
    'data': [
        'security/service_desk_security.xml',
        'security/ir.model.access.csv',
        'data/service_desk_data.xml',
        'views/service_desk_ticket_views.xml',
        'views/service_desk_team_views.xml',
        'views/service_desk_category_views.xml',
        'views/service_desk_sla_views.xml',
        'views/service_desk_menus.xml',
        'report/service_desk_reports.xml',
    ],
    'demo': [
        'demo/service_desk_demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
