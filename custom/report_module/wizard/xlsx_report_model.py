from odoo import models, fields



class ListReport(models.AbstractModel):
    _name = 'report.report_module.list_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Price List Report'


    def generate_xlsx_report(self, workbook, data, lines):
            sheet=workbook.add_worksheet('Party Statement')

            
            bold_centerr=workbook.add_format({'bold':True, 'align':'center'})
            bold=workbook.add_format({'bold':True})
            header_format=workbook.add_format({'bold':True,'align':'center','border':1,'bg_color': '#C5D9F1','pattern': 1 })
            heading_partt=workbook.add_format({'bold':True,'bottom':1,'align':'center',})

            
            sheet.set_column(0,0,15)
            sheet.set_column(1,1,15) 
            sheet.set_column(2,2,15) 
            sheet.set_column(3,3,15)
            sheet.set_column(4,4,15) 
            sheet.set_column(5,5,15)
            sheet.set_column(6,6,15) 
        
            sheet.merge_range('A1:G1','LI MAHAD AMER AL AMRI & SONS TRAD.CO',bold_centerr) 
            sheet.merge_range('C5:D5','Party Statement', heading_partt)
            sheet.write('A7', 'Party name:',bold)
            sheet.merge_range('B7:E7', data.get('partner',''))
            sheet.write('A8', 'Address:',bold)
            sheet.merge_range('B8:E8', data.get('address',''))
            sheet.merge_range('A10:G10',f"Duration: From {data.get('start','')} to {data.get('end','')}",bold)

            
            
            sheet.write(11,0,'Date', header_format)
            sheet.write(11,1,'Txn Type', header_format)
            sheet.write(11,2,'Ref No.', header_format)
            sheet.write(11,3,'Payment Status', header_format)
            sheet.write(11,4,'Debit', header_format)
            sheet.write(11,5,'Credit', header_format)
            sheet.write(11,6,'Running Balance', header_format)
            # lines1=data['lines']

            # if data[lines]:
            #     row=12
            #     for col in range(len(lines1)):
            #          sheet.write(row,col,lines1[col], header_format)
            #          row+=1
            #     sheet.write(row,0,'Total', header_format)
            #     sheet.write(row,1,"data['total']", header_format)     
     

        
        












































































        # row = 12
        # for col in range(7):
        #     sheet.write(row, col, '', cell_format)