# Service Desk & Ticketing System

A professional helpdesk and support ticket management system for Odoo 17.

## 🎯 Overview

The Service Desk module provides a comprehensive solution for managing customer support requests, IT helpdesk tickets, and internal service requests. It includes advanced features like SLA tracking, automated assignment, time tracking, and customer satisfaction ratings.

## ✨ Key Features

### 🎫 Ticket Management
- **Multi-channel Support**: Email, phone, portal, chat, and other channels
- **Priority-based Workflow**: Low, Normal, High, and Urgent priorities
- **Stage Tracking**: New → In Progress → Pending → Resolved → Closed
- **Rich Ticket Details**: HTML descriptions, solutions, and resolution notes
- **Tagging System**: Flexible categorization with custom tags
- **Chatter Integration**: Complete communication history with email tracking

### 👥 Team Management
- **Multiple Support Teams**: IT Support, Customer Service, etc.
- **Team Leaders & Members**: Organized team structure
- **Automated Assignment**: Manual, balanced (least tickets), or random assignment
- **Team Statistics**: Active tickets, resolution times, and performance metrics
- **Working Hours**: Configurable business hours for SLA calculations

### 📊 SLA (Service Level Agreement)
- **Priority-based SLAs**: Different response and resolution times
- **Business Hours Support**: Calculate SLA based on working hours only
- **SLA Deadline Tracking**: Visual indicators for approaching/missed deadlines
- **SLA Success Metrics**: Track compliance and success rates
- **Automatic Assignment**: SLA policies auto-assigned based on priority and category

### ⏱️ Time Tracking
- **Time to Assign**: Measure response time
- **Time to Resolve**: Track resolution duration
- **Time Spent**: Manual time logging capability
- **Timeline View**: Complete ticket lifecycle visualization

### 📈 Analytics & Reporting
- **Professional PDF Reports**: Detailed ticket reports with all information
- **Team Performance**: Resolution times and ticket volumes
- **SLA Compliance**: Success rates and failed SLAs
- **Customer Satisfaction**: Rating system with feedback collection

### 🔒 Security
- **Role-based Access**: User and Manager roles
- **Record-level Permissions**: Users see their own or unassigned tickets
- **Manager Override**: Full access for management team

## 🛠️ Technical Highlights

### Advanced Odoo Features Demonstrated

1. **Model Inheritance**
   - `mail.thread` for chatter functionality
   - `mail.activity.mixin` for activity tracking

2. **Computed Fields**
   - SLA deadline calculations
   - Time metrics (time to assign, resolve)
   - Team statistics (ticket counts, averages)
   - Dynamic SLA status

3. **Smart Actions**
   - One-click assignment to current user
   - Stage transition buttons
   - Ticket resolution with validation
   - Reopen functionality

4. **Automated Workflows**
   - Auto-assign SLA policies based on priority and category
   - Automatic team assignment based on configured method
   - Date tracking for assignment, resolution, and closure

5. **Advanced Views**
   - Kanban with color indicators
   - Tree view with conditional decorations
   - Rich form view with statusbar
   - Comprehensive search filters and grouping

6. **QWeb Reports**
   - Professional PDF generation
   - Complete ticket information
   - Timeline visualization
   - Customer feedback display

7. **Constraints & Validation**
   - Python constraints for data integrity
   - SQL constraints for uniqueness
   - Business logic validation (e.g., solution required before resolving)
   - Recursive category prevention

## 📦 Installation

1. Copy the `service_desk` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Install the "Service Desk & Ticketing System" module

## 🚀 Usage

### Initial Setup

1. **Configure Teams** (Configuration → Teams)
   - Create support teams (IT Support, Customer Service, etc.)
   - Assign team leaders and members
   - Set assignment method (Manual, Balanced, Random)

2. **Set Up Categories** (Configuration → Categories)
   - Define ticket categories (Technical Issue, Account Access, etc.)
   - Create subcategories if needed
   - Assign default teams to categories

3. **Configure SLA Policies** (Configuration → SLA Policies)
   - Review default SLA policies (P1-P4)
   - Customize response and resolution times
   - Set business hours preferences

### Daily Operations

1. **Create Tickets**
   - From Tickets → All Tickets → Create
   - Select customer, category, and priority
   - Assign to team (auto-assignment if configured)

2. **Work on Tickets**
   - Use "Assign to Me" to take ownership
   - Change status as you progress
   - Log time spent
   - Communicate via chatter

3. **Resolve Tickets**
   - Provide solution in the Solution tab
   - Click "Resolve" button
   - Request customer feedback
   - Close ticket when confirmed

4. **Monitor Performance**
   - View team statistics
   - Track SLA compliance
   - Analyze resolution times
   - Review customer satisfaction ratings

## 📁 Module Structure

```
service_desk/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── service_desk_ticket.py      # Main ticket model
│   ├── service_desk_team.py        # Team management
│   ├── service_desk_category.py    # Ticket categories
│   └── service_desk_sla.py         # SLA policies
├── views/
│   ├── service_desk_ticket_views.xml
│   ├── service_desk_team_views.xml
│   ├── service_desk_category_views.xml
│   ├── service_desk_sla_views.xml
│   └── service_desk_menus.xml
├── security/
│   ├── service_desk_security.xml   # Groups and rules
│   └── ir.model.access.csv         # Access rights
├── report/
│   └── service_desk_reports.xml    # QWeb reports
├── data/
│   └── service_desk_data.xml       # Default data
├── demo/
│   └── service_desk_demo.xml       # Demo data
└── README.md
```

## 🎓 Learning Outcomes

This module demonstrates proficiency in:

- ✅ Complex model relationships (Many2one, One2many, Many2many)
- ✅ Computed fields with dependencies and storage
- ✅ Model inheritance (mail.thread, mail.activity.mixin)
- ✅ Automated workflows and business logic
- ✅ Advanced views (Kanban, Tree, Form, Search)
- ✅ Security (Groups, Record Rules, Access Rights)
- ✅ QWeb reporting
- ✅ Time-based calculations and SLA tracking
- ✅ Data import (XML data files)
- ✅ User experience design (buttons, ribbons, badges)

## 🔧 Requirements

- Odoo 17.0
- Python 3.10+
- Dependencies: `base`, `web`, `mail`

## 📝 Use Cases

Perfect for:
- **IT Help Desk**: Technical support and issue tracking
- **Customer Support**: Customer service request management
- **Facilities Management**: Maintenance and repair requests
- **HR Services**: Employee service requests
- **Any Support Organization**: Flexible enough for any support scenario

## 👤 Author

Developed as a portfolio demonstration project showcasing advanced Odoo development skills and best practices.

## 📄 License

LGPL-3

## 🤝 Contributing

This is a demonstration project. For production use, consider additional features:
- Email gateway integration
- Knowledge base articles
- Customer portal
- Advanced analytics dashboard
- Automated escalation rules
- Multi-language support
- Custom field configuration
