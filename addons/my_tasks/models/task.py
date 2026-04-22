from odoo import models, fields

class MyTask(models.Model):
    _name = 'my.task'
    _description = 'My Personal Tasks'

    name = fields.Char(string='Task Name', required=True)
    description = fields.Text(string='Description')
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High')
    ], string='Priority', default='1')
    is_done = fields.Boolean(string='Completed', default=False)