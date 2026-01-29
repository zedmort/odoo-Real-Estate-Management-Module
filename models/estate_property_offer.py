# -*- coding: utf-8 -*-

from dateutil.relativedelta import relativedelta
from odoo import models, fields, api
from odoo.exceptions import UserError
from odoo.tools import float_compare


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Real Estate Property Offer'
    _order = 'price desc'
    _sql_constraints = [
        ('check_price', 'CHECK(price > 0)', 'The offer price must be strictly positive'),
    ]

    price = fields.Float(string='Price', required=True)
    status = fields.Selection(
        string='Status',
        selection=[
            ('accepted', 'Accepted'),
            ('refused', 'Refused')
        ],
        copy=False
    )
    partner_id = fields.Many2one('res.partner', string='Partner', required=True)
    property_id = fields.Many2one('estate.property', string='Property', required=True)
    validity = fields.Integer(string='Validity (days)', default=7)
    date_deadline = fields.Date(
        string='Deadline',
        compute='_compute_date_deadline',
        inverse='_inverse_date_deadline',
        store=True
    )

    # Related fields for convenience
    property_type_id = fields.Many2one(
        'estate.property.type',
        related='property_id.property_type_id',
        string='Property Type',
        store=True
    )

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date:
                record.date_deadline = record.create_date + relativedelta(days=record.validity)
            else:
                record.date_deadline = fields.Date.today() + relativedelta(days=record.validity)

    def _inverse_date_deadline(self):
        for record in self:
            if record.create_date:
                delta = record.date_deadline - record.create_date.date()
                record.validity = delta.days
            else:
                delta = record.date_deadline - fields.Date.today()
                record.validity = delta.days

    def action_accept(self):
        for record in self:
            if record.property_id.state == 'sold':
                raise UserError('This property is already sold.')
            
            # Refuse all other offers for this property
            other_offers = self.env['estate.property.offer'].search([
                ('property_id', '=', record.property_id.id),
                ('id', '!=', record.id)
            ])
            other_offers.write({'status': 'refused'})
            
            # Accept current offer
            record.status = 'accepted'
            record.property_id.write({
                'selling_price': record.price,
                'buyer_id': record.partner_id.id,
                'state': 'offer_accepted'
            })
        return True

    def action_refuse(self):
        for record in self:
            record.status = 'refused'
        return True

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            property_id = vals.get('property_id')
            if property_id:
                property_obj = self.env['estate.property'].browse(property_id)
                
                # Update property state when first offer is received
                if property_obj.state == 'new':
                    property_obj.state = 'offer_received'
                
                # Check if offer is not too low
                existing_offers = self.search([('property_id', '=', property_id)])
                if existing_offers:
                    max_offer = max(existing_offers.mapped('price'))
                    if float_compare(vals.get('price', 0), max_offer, precision_digits=2) <= 0:
                        raise UserError('The offer must be higher than %.2f' % max_offer)
        
        return super().create(vals_list)
