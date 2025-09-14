{
    'name': 'Discuss Extended Menus',
    'version': '1.0',
    'summary': 'Adds Project, CRM, and Task Management menus under Discuss',
    'description': 'Integrates Project, CRM, and custom Task Management into Discuss top menu',
    'author': 'Your Name',
    'category': 'Discuss',
    'depends': [
        'mail',
        'project',
        'crm',
        'hr_timesheet',
        'task_management'
    ],
    'data': [
        'views/discuss_menus.xml',
    ],
    'installable': True,
    'application': False,
}