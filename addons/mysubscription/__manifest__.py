{
    'name': 'My Subscription',
    'version': '1.0',
    'summary': 'Backend Subscription App',
    'category': 'Sales', # Makes more sense for a backend app
    'depends': ['base', 'web'],
    'data': [
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mysubscription/static/src/**/*.js',
            'mysubscription/static/src/**/*.xml',
        ],
    },
    'installable': True,
    'application': True,
}
