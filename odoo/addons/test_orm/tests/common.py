from odoo import Command


def _load_partners_set(cls):
    # cls.partner_category = cls.env['test_orm.partner.category'].create({
    #     'name': 'Sellers',
    # })
    # cls.partner_category_child_1 = cls.env['test_orm.partner.category'].create({
    #     'name': 'Office Supplies',
    #     'parent_id': cls.partner_category.id,
    # })
    # cls.partner_category_child_2 = cls.env['test_orm.partner.category'].create({
    #     'name': 'Desk Manufacturers',
    #     'parent_id': cls.partner_category.id,
    # })

    # Load all the demo partners
    cls.partners = cls.env['test_orm.partner'].create([
        {
            'name': 'Inner Works',
            # 'state_id': cls.env.ref('base.state_us_1').id,
            # 'category_id': [Command.set([cls.partner_category_child_1.id, cls.partner_category_child_2.id])],
            # 'child_ids': [
            #     Command.create({'name': 'Sheila Ruiz'}),
            #     Command.create({'name': 'Wyatt Howard'}),
            #     Command.create({'name': 'Austin Kennedy'}),
            # ],
        }, {
            'name': 'Pepper Street',
            # 'state_id': cls.env.ref('base.state_us_2').id,
            # 'child_ids': [
            #     Command.create({'name': 'Liam King'}),
            #     Command.create({'name': 'Craig Richardson'}),
            #     Command.create({'name': 'Adam Cox'}),
            # ],
        }, {
            'name': 'AnalytIQ',
            # 'state_id': cls.env.ref('base.state_us_3').id,
            # 'child_ids': [
            #     Command.create({'name': 'Pedro Boyd'}),
            #     Command.create({
            #         'name': 'Landon Roberts',
            #         # 'company_id': cls.env.ref('base.main_company').id,
            #     }),
            #     Command.create({'name': 'Leona Shelton'}),
            #     Command.create({'name': 'Scott Kim'}),
            # ],
        }, {
            'name': 'Urban Trends',
            # 'state_id': cls.env.ref('base.state_us_4').id,
            # 'category_id': [Command.set([cls.partner_category_child_1.id, cls.partner_category_child_2.id, ])],
            # 'child_ids': [
            #     Command.create({'name': 'Louella Jacobs'}),
            #     Command.create({'name': 'Albert Alexander'}),
            #     Command.create({'name': 'Brad Castillo'}),
            #     Command.create({'name': 'Sophie Montgomery'}),
            #     Command.create({'name': 'Chloe Bates'}),
            #     Command.create({'name': 'Mason Crawford'}),
            #     Command.create({'name': 'Elsie Kennedy'}),
            # ],
        }, {
            'name': 'Ctrl-Alt-Fix',
            # 'state_id': cls.env.ref('base.state_us_5').id,
            # 'child_ids': [
            #     Command.create({'name': 'carole miller'}),
            #     Command.create({'name': 'Cecil Holmes'}),
            # ],
        }, {
            'name': 'Ignitive Labs',
            # 'state_id': cls.env.ref('base.state_us_6').id,
            # 'child_ids': [
            #     Command.create({'name': 'Jonathan Webb'}),
            #     Command.create({'name': 'Clinton Clark'}),
            #     Command.create({'name': 'Howard Bryant'}),
            # ],
        }, {
            'name': 'Amber & Forge',
            # 'state_id': cls.env.ref('base.state_us_7').id,
            # 'child_ids': [
            #     Command.create({'name': 'Mark Webb'}),
            # ],
        }, {
            'name': 'Rebecca Day',
            # 'parent_id': cls.env.ref('base.main_partner').id,
        }, {
            'name': 'Gabriella Jennings',
            # 'parent_id': cls.env.ref('base.main_partner').id,
        }
    ])
