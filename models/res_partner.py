# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.tools.safe_eval import safe_eval


class ResPartner(models.Model):
    _inherit = 'res.partner'

    sale_order_id = fields.Many2one('sale.order', string="Sale Order Id")
    is_tag = fields.Boolean(string="is Tag", default=False, compute="_compute_tags", store=True)
    is_vendor_tag = fields.Boolean(string="is Tag", default=False, compute="_compute_vendor_tags", store=True)

    def _compute_tags(self):
        print("1")
        settings_tags = self.env['ir.config_parameter'].sudo().get_param(
            'customer_vendor_filter.customer_Tag_ids')
        settings_tags = safe_eval(settings_tags)
        print(settings_tags)
        print(type(settings_tags))

        customer_tags = self.category_id.ids
        print(customer_tags)
        print(type(customer_tags))

        for record in customer_tags:
            for rec in settings_tags:
                if rec == record:
                    self.is_tag = True
                    print("2")
                    print(self.is_tag)
                    break
                else:
                    self.is_tag = False
            if self.is_tag == True:
                break
            else:
                continue

    def _compute_vendor_tags(self):
        print("6")
        settings_vendor_tag = self.env['ir.config_parameter'].sudo().get_param(
            'customer_vendor_filter.vendor_tag_ids')
        settings_vendor_tag = safe_eval(settings_vendor_tag)
        customer_tags = self.category_id.ids

        for record in customer_tags:
            for rec in settings_vendor_tag:
                if rec == record:
                    self.is_vendor_tag = True
                    print("2")
                    print(self.is_vendor_tag)
                    break
                else:
                    self.is_vendor_tag = False
            if self.is_vendor_tag == True:
                break
            else:
                continue
