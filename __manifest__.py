# -*- coding: utf-8 -*-
{
    'name': 'Real Estate Management',
    'version': '17.0.1.0.0',
    'category': 'Sales',
    'summary': 'Manage real estate properties, offers, and sales',
    'description': """
        Real Estate Management System
        ==============================
        This module provides comprehensive real estate management features:
        * Property management with detailed information
        * Property types and tags for classification
        * Property offers and negotiation workflow
        * Sales pipeline with kanban view
        * Commission calculations
        * Reporting and analytics
    """,
    'author': 'Your Name',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        'security/estate_security.xml',
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_menus.xml',
        'report/estate_property_reports.xml',
        'data/estate_property_type_data.xml',
    ],
    'demo': [
        'demo/estate_property_demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
