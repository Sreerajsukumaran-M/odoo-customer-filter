# -*- coding: utf-8 -*-
from ast import literal_eval

from odoo import fields, models, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    customer_id = fields.Many2one('res.partner', string='Customers')
    customer_Tag_ids = fields.Many2many('res.partner.category',
                                        'customerfilter_tag_rel',
                                        'partner_id', 'tag_id',
                                        string='customer Tags')
    vendor_tag_ids = fields.Many2many('res.partner.category',
                                      'vendor_filter_tag_rel',
                                      'partner_id', 'tag_id'
                                      , string='customer Tags')

    def set_values(self):
        res = super(ResConfigSettings, self).set_values()
        print(res)
        cust = self.env['res.partner'].search([])
        print(cust)
        for i in cust:
            print(i.name)
            i._compute_tags()
            i._compute_vendor_tags()
        customer_Tag_ids = self.env['ir.config_parameter'].sudo().set_param('customer_vendor_filter.customer_Tag_ids',
                                                                            self.customer_Tag_ids.ids)
        vendor_tag_ids = self.env['ir.config_parameter'].sudo().set_param('customer_vendor_filter.vendor_tag_ids',
                                                                          self.vendor_tag_ids.ids)

        print(customer_Tag_ids)
        print(vendor_tag_ids)
        return res

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        cust = self.env['res.partner'].search([])
        for i in cust:
            i._compute_tags()
            i._compute_vendor_tags()

        customer_Tag_ids = self.env['ir.config_parameter'].sudo().get_param('customer_vendor_filter.customer_Tag_ids')
        vendor_tag_ids = self.env['ir.config_parameter'].sudo().get_param('customer_vendor_filter.vendor_tag_ids')

        print(customer_Tag_ids)
        print(vendor_tag_ids)
        res.update(
            customer_Tag_ids=[(6, 0, literal_eval(customer_Tag_ids))] if customer_Tag_ids else False,
            vendor_tag_ids=[(6, 0, literal_eval(vendor_tag_ids))] if vendor_tag_ids else False,
        )
        return res
