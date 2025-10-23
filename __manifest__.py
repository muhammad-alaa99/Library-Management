{
    'name':'Books Management ',
    'summary': "Library Book Management",
    'description': "Library Book Management",
    'author': "M.Alaa",
    'depends': ['base','mail','account','product'],
    'category': 'Books',
    "data": [
        "security/group.xml",
        "security/ir.model.access.csv",
        "views/library_author_views.xml",
        "views/library_book_service_views.xml",
        "views/library_book_views.xml",
        "views/library_rental_views.xml",
        "views/menu.xml"
    ],
    'application': True

}