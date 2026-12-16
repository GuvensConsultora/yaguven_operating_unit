{
    "name": "Unidades Operativas (Yagüven)",
    "summary": "Segmentación por Unidad Operativa (sucursal) dentro de una sola compañía: "
               "usuarios, diarios, almacenes, POS, contabilidad, ventas y analítica.",
    "description": """
Unidad Operativa (UO) = sucursal como unidad de gestión transversal, POR DEBAJO de la
compañía (un solo CUIT). Alternativa liviana a multicompañía / Sucursales nativas: sin
selector de compañía, sin inter-company.

- La UO se AUTOCOMPLETA desde el diario / almacén / POS (no se tipea). El diario es el
  portador natural (mismo CUIT + distinto punto de venta por sucursal).
- Filtro DURO (record rules) en almacén y POS: el usuario solo ve los de sus UOs.
- Dimensión LIBRE en contabilidad / ventas / analítica: la central ve todo consolidado.
- No fuerza cuadre por UO (informativa/analítica).

Ver knowledge/odoo_unidades_operativas.md para el fundamento del diseño.
""",
    "version": "20.0.1.6.0",
    "category": "Productivity",
    "author": "Yagüven C.G.",
    "license": "LGPL-3",
    "depends": [
        "base",
        "stock",
        "point_of_sale",
        "account",
        "account_accountant",
        "sale",
        "sale_stock",
        "analytic",
    ],
    "data": [
        "security/operating_unit_security.xml",
        "security/ir.access.csv",
        "views/operating_unit_views.xml",
        "views/res_users_views.xml",
        "views/account_journal_views.xml",
        "views/stock_warehouse_views.xml",
        "views/pos_config_views.xml",
        "views/account_move_views.xml",
        "views/sale_order_views.xml",
        "views/account_invoice_report_views.xml",
        "views/cuenta_corriente_views.xml",
        "views/pos_payment_views.xml",
    ],
    "installable": True,
    "application": False,
}
