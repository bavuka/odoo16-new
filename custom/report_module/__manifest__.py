{
    'name': 'Report',
    'version': '16.0.1.0.0',
    'category': 'Customization',
    'summary': 'Custom Report Module',
    'description': 'Custom report module for Odoo 16',
    'author': '',
    'website': '',
    'depends': ['base','report_xlsx'],
    'data': [
        'security/ir.model.access.csv',
        'views/report_menus.xml',
        'views/report_sub.xml',
        'report/report.xml',
        'report/xlsx_report.xml',
         'report/report_template.xml',
       
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
