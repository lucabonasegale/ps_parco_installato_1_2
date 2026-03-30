{
    'name': 'PS Parco Installato',
    'version': '17.0.1.1.0',
    'summary': 'Tracciamento prodotti e moduli installati per cliente',
    'description': """
        Modulo per Progetti e Soluzioni S.p.A.
        Permette di tracciare quali prodotti e moduli sono installati
        presso ciascun cliente (comune o SWH partner), con funzionalita di:
        - Vista per cliente del parco installato
        - Gap analysis (chi NON ha il modulo X)
        - Dashboard riepilogativa
    """,
    'category': 'Sales/CRM',
    'author': 'Progetti e Soluzioni S.p.A.',
    'depends': ['base', 'contacts', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/ps_product_views.xml',
        'views/ps_installation_views.xml',
        'views/ps_dashboard_views.xml',
        'views/menus.xml',
        'wizard/ps_gap_analysis_wizard_view.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'images': ['static/description/icon.png'],
}
