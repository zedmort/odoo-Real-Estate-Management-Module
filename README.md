# Real Estate Management Module

A comprehensive Odoo 17 module for managing real estate properties, offers, and sales pipeline.

## Features

### 📋 Property Management
- Complete property information tracking (bedrooms, living area, garden, garage, etc.)
- Property types and tags for classification
- Multiple view modes: Kanban, Tree, and Form views
- Advanced search and filtering capabilities
- Property states: New → Offer Received → Offer Accepted → Sold

### 💰 Offer Management
- Property offer creation and tracking
- Automatic validation (offers must be higher than previous ones)
- Accept/Refuse offer workflow
- Offer deadline calculation
- Commission tracking

### 🔒 Security
- User and Manager access levels
- Record-level permissions
- Proper access rights configuration

### 📊 Reporting
- Professional PDF reports
- Property details with offers
- Price tracking and analysis

### ✅ Business Logic
- Automatic property state transitions
- Price validation (selling price ≥ 90% of expected price)
- Computed fields (total area, best offer)
- Smart defaults and onchange methods
- SQL constraints for data integrity

## Technical Highlights

### Models
1. **estate.property** - Main property model with full lifecycle management
2. **estate.property.type** - Property categorization
3. **estate.property.tag** - Flexible tagging system
4. **estate.property.offer** - Offer management with workflow

### Key Features Demonstrated
- ✅ Many2one, One2many, Many2many relationships
- ✅ Computed fields with dependencies
- ✅ Onchange methods
- ✅ SQL and Python constraints
- ✅ Smart buttons and actions
- ✅ Status bar with workflow
- ✅ Kanban view with grouping
- ✅ Advanced search filters
- ✅ Access rights and security groups
- ✅ QWeb reports
- ✅ Demo data
- ✅ Proper model organization

## Installation

1. Copy the `estate` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Install the "Real Estate Management" module

## Usage

1. Navigate to **Real Estate** menu
2. Create property types in **Settings → Property Types**
3. Add tags in **Settings → Property Tags**
4. Create properties in **Advertisements → Properties**
5. Receive and manage offers directly from property form
6. Accept offers and track sales pipeline
7. Generate property reports

## Module Structure

```
estate/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── estate_property.py
│   ├── estate_property_type.py
│   ├── estate_property_tag.py
│   └── estate_property_offer.py
├── views/
│   ├── estate_property_views.xml
│   ├── estate_property_type_views.xml
│   ├── estate_property_tag_views.xml
│   ├── estate_property_offer_views.xml
│   └── estate_menus.xml
├── security/
│   ├── estate_security.xml
│   └── ir.model.access.csv
├── report/
│   └── estate_property_reports.xml
├── data/
│   └── estate_property_type_data.xml
├── demo/
│   └── estate_property_demo.xml
└── README.md
```

## Requirements

- Odoo 17.0
- Python 3.10+

## Author

Developed as a portfolio demonstration project showcasing Odoo development best practices.

## License

LGPL-3
