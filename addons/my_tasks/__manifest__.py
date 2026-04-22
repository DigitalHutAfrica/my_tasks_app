  {
    'name': 'My Task Manager',
    'version': '1.0',
    'category': 'Tools',
    'summary': 'Simple app to manage my daily tasks',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/task_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}