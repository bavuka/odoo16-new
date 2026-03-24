from odoo import models, fields


class ReportModel(models.TransientModel):
    _name='report.model'
    _description='Report Model'

    partner=fields.Many2one('res.partner')
    start_date=fields.Date()
    end_date=fields.Date()

    def action_savee(self):
        
        data = {
            'partner':self.partner.name,
            'start':self.start_date,
            'end':self.end_date,
            'address':self.partner.contact_address,
            'lines':[],
            
        }
        return self.env.ref('report_module.action_report_product').report_action([],data=data)
    def action_xlsx(self):
         data= {
            'partner':self.partner.name,
            'start':str(self.start_date),
            'end':str(self.end_date),
            'address':self.partner.contact_address,
             'lines':[]

        }
        
         return self.env.ref('report_module.list_report').report_action(self,data=data)

