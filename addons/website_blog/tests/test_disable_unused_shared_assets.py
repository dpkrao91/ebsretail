# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests import tagged
from odoo.addons.website.tests.test_disable_unused_snippets_assets import TestDisableSnippetsAssets


@tagged('post_install', '-at_install')
class TestDisableSharedAssets(TestDisableSnippetsAssets):
    def setUp(self):
        super().setUp()
        self.IrAsset.create({
            'name': 'Dynamic snippet 001 SCSS',
            'bundle': 'web.assets_frontend',
            'path': 'website/static/src/snippets/s_dynamic_snippet/001.scss',
        })
        self.IrAsset.create({
            'name': 'Dynamic snippet carousel 001 SCSS',
            'bundle': 'web.assets_frontend',
            'path': 'website/static/src/snippets/s_dynamic_snippet_carousel/001.scss',
        })
        s_dynamic_snippet = self.env.ref('website.s_dynamic_snippet')
        s_dynamic_snippet_carousel = self.env.ref('website.s_dynamic_snippet_carousel')

        s_dynamic_snippet.write({
            'arch_db': s_dynamic_snippet.arch_db.replace(
                'snippet_name.f="s_dynamic_snippet"',
                'snippet_name.f="s_dynamic_snippet" vcss.f="001"')
            })
        s_dynamic_snippet.flush_recordset()
        s_dynamic_snippet_carousel.write({
            'arch_db': s_dynamic_snippet_carousel.arch_db.replace(
                'snippet_name.f="s_dynamic_snippet_carousel"',
                'snippet_name.f="s_dynamic_snippet_carousel" vcss.f="001"')
            })
        s_dynamic_snippet_carousel.flush_recordset()

    def test_dynamic_snippet_new_generic_old_shared_specific(self):
        snippets = f"""
            {generic_dynamic_snippet('001')}
            {specific_dynamic_snippet(False, False)}
            """
        self.homepage.write({'arch_db': dynamic_snippet_homepage(snippets)})
        self.homepage.flush_recordset()
        self.Website._disable_unused_snippets_assets()

        s_dynamic_snippet_000_scss = self._get_snippet_asset('s_dynamic_snippet', '000', 'scss')
        s_dynamic_snippet_001_scss = self._get_snippet_asset('s_dynamic_snippet', '001', 'scss')

        self.assertEqual(s_dynamic_snippet_000_scss.active, True)
        self.assertEqual(s_dynamic_snippet_001_scss.active, True)

    def test_dynamic_snippet_new_generic_new_shared_specific(self):
        snippets = f"""
            {generic_dynamic_snippet('001')}
            {specific_dynamic_snippet(False, '001')}
            """
        self.homepage.write({'arch_db': dynamic_snippet_homepage(snippets)})
        self.homepage.flush_recordset()
        self.Website._disable_unused_snippets_assets()

        s_dynamic_snippet_000_scss = self._get_snippet_asset('s_dynamic_snippet', '000', 'scss')
        s_dynamic_snippet_001_scss = self._get_snippet_asset('s_dynamic_snippet', '001', 'scss')

        self.assertEqual(s_dynamic_snippet_000_scss.active, False)
        self.assertEqual(s_dynamic_snippet_001_scss.active, True)

    def test_dynamic_snippet_new_generic_new_sharedx2_specific(self):
        snippets = f"""
            {generic_dynamic_snippet('001')}
            {specific_dynamic_snippet_carousel('001', '001', '001')}
            """
        self.homepage.write({'arch_db': dynamic_snippet_homepage(snippets)})
        self.homepage.flush_recordset()
        self.Website._disable_unused_snippets_assets()

        s_dynamic_snippet_000_scss = self._get_snippet_asset('s_dynamic_snippet', '000', 'scss')
        s_dynamic_snippet_001_scss = self._get_snippet_asset('s_dynamic_snippet', '001', 'scss')
        s_dynamic_snippet_carousel_000_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '000', 'scss')
        s_dynamic_snippet_carousel_001_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '001', 'scss')

        self.assertEqual(s_dynamic_snippet_000_scss.active, False)
        self.assertEqual(s_dynamic_snippet_001_scss.active, True)
        self.assertEqual(s_dynamic_snippet_carousel_000_scss.active, False)
        self.assertEqual(s_dynamic_snippet_carousel_001_scss.active, True)

    def test_dynamic_snippet_new_generic_new_generic_carousel(self):
        snippets = f"""
            {generic_dynamic_snippet('001')}
            {generic_dynamic_snippet_carousel('001', False)}
            """
        self.homepage.write({'arch_db': dynamic_snippet_homepage(snippets)})
        self.homepage.flush_recordset()
        self.Website._disable_unused_snippets_assets()

        s_dynamic_snippet_000_scss = self._get_snippet_asset('s_dynamic_snippet', '000', 'scss')
        s_dynamic_snippet_001_scss = self._get_snippet_asset('s_dynamic_snippet', '001', 'scss')
        s_dynamic_snippet_carousel_000_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '000', 'scss')
        s_dynamic_snippet_carousel_001_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '001', 'scss')

        self.assertEqual(s_dynamic_snippet_000_scss.active, True)
        self.assertEqual(s_dynamic_snippet_001_scss.active, True)
        self.assertEqual(s_dynamic_snippet_carousel_000_scss.active, False)
        self.assertEqual(s_dynamic_snippet_carousel_001_scss.active, True)

    def test_dynamic_snippet_new_generic_new_shared_specific_carousel(self):
        snippets = f"""
            {generic_dynamic_snippet_carousel('001', '001')}
            {specific_dynamic_snippet_carousel(False, False, '001')}
            """
        self.homepage.write({'arch_db': dynamic_snippet_homepage(snippets)})
        self.homepage.flush_recordset()
        self.Website._disable_unused_snippets_assets()

        s_dynamic_snippet_000_scss = self._get_snippet_asset('s_dynamic_snippet', '000', 'scss')
        s_dynamic_snippet_001_scss = self._get_snippet_asset('s_dynamic_snippet', '001', 'scss')
        s_dynamic_snippet_carousel_000_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '000', 'scss')
        s_dynamic_snippet_carousel_001_scss = self._get_snippet_asset('s_dynamic_snippet_carousel', '001', 'scss')

        self.assertEqual(s_dynamic_snippet_000_scss.active, True)
        self.assertEqual(s_dynamic_snippet_001_scss.active, True)
        self.assertEqual(s_dynamic_snippet_carousel_000_scss.active, False)
        self.assertEqual(s_dynamic_snippet_carousel_001_scss.active, True)


def dynamic_snippet_homepage(snippets):
    return f"""
    <t name="Homepage" t-name="website.dynamic_snippet_homepage">
        <t t-call="website.layout" pageName.f="homepage">
            <div id="wrap" class="oe_structure oe_empty">
                {snippets}
            </div>
        </t>
    </t>
    """


def generic_dynamic_snippet(vcss):
    data_vcss = f'data-vcss="{vcss}"' if vcss else ''
    return f"""
    <section data-snippet="s_dynamic_snippet" class="s_dynamic_snippet s_dynamic pt32 pb32 o_colored_level" data-name="Dynamic Snippet"
        data-filter-id="1"
        data-template-key="website.dynamic_filter_template_test_item"
        data-number-of-records="16"
        data-extra-classes="g-3"
        data-column-classes="col-12 col-sm-6 col-lg-4"
        {data_vcss}>
        <div class="container">
            <div class="row s_nb_column_fixed">
                <section class="s_dynamic_snippet_content oe_unremovable oe_unmovable o_not_editable col o_colored_level">
                    <div class="dynamic_snippet_template"></div>
                </section>
            </div>
        </div>
    </section>
    """


def specific_dynamic_snippet(vcss, dynamic_snippet_vcss):
    data_vcss = f'data-vcss="{vcss}"' if vcss else ''
    data_dynamic_snippet_vcss = f'data-s_dynamic_snippet-vcss="{dynamic_snippet_vcss}"' if dynamic_snippet_vcss else ''
    return f"""
    <section data-snippet="s_blog_posts" class="s_blog_posts s_dynamic_snippet_blog_posts s_blog_post_big_picture s_blog_posts_effect_marley s_blog_posts_post_picture_size_default s_dynamic pt32 pb32 o_colored_level"
        data-name="Blog Posts"
        data-filter-by-blog-id="1"
        data-filter-id="1"
        data-template-key="website_blog.dynamic_filter_template_blog_post_big_picture"
        data-number-of-records="16"
        data-extra-classes="g-3"
        data-column-classes="col-12 col-sm-6 col-lg-4"
        {' '.join(filter(bool, [data_vcss, data_dynamic_snippet_vcss]))}>
        <div class="container">
            <div class="row s_nb_column_fixed">
                <section class="s_dynamic_snippet_content oe_unremovable oe_unmovable o_not_editable col o_colored_level">
                    <div class="dynamic_snippet_template"></div>
                </section>
            </div>
        </div>
    </section>
    """


def generic_dynamic_snippet_carousel(vcss, dynamic_snippet_vcss):
    data_vcss = f'data-vcss="{vcss}"' if vcss else ''
    data_dynamic_snippet_vcss = f'data-s_dynamic_snippet-vcss="{dynamic_snippet_vcss}"' if dynamic_snippet_vcss else ''
    return f"""
    <section data-snippet="s_dynamic_snippet_carousel" class="s_dynamic_snippet_carousel s_dynamic pt64 pb64 o_colored_level"
        data-number-of-records="4"
        data-name="Dynamic Carousel"
        data-filter-id="110"
        data-template-key="website_appointment.dynamic_filter_template_appointment_type_card"
        data-extra-classes="g-3"
        data-column-classes="s_appointments_card col-12 col-sm-6 col-lg-4 col-xxl-3"
        data-carousel-interval="5000"
        {' '.join(filter(bool, [data_vcss, data_dynamic_snippet_vcss]))}>
        <div class="s_dynamic_snippet_container container">
            <div class="row s_nb_column_fixed">
                <section class="s_dynamic_snippet_holder d-none px-4 placeholder-glow o_colored_level">
                    <div class="row">
                        <span class="placeholder col-3 rounded"></span>
                        <span class="placeholder col-2 offset-7 rounded"></span>
                        <span class="placeholder mt-3 col-6 rounded"></span>
                    </div>
                    <div class="row mt-4">
                        <span class="placeholder col-12 rounded" style="height: 250px;"></span>
                    </div>
                </section>
                <section class="d-flex justify-content-between flex-column flex-md-row s_dynamic_snippet_title oe_unremovable oe_unmovable mb-lg-0 pb-3 pb-md-0 s_col_no_resize o_colored_level">
                    <div>
                        <h2 class="h3">Our latest content</h2>
                        <p class="lead">Check out what's new in our company !</p>
                    </div>
                </section>
                <section class="s_dynamic_snippet_content oe_unremovable oe_unmovable o_not_editable col s_col_no_resize o_colored_level">
                    <div class="dynamic_snippet_template"></div>
                </section>
            </div>
        </div>
    </section>
    """


def specific_dynamic_snippet_carousel(vcss, dynamic_snippet_vcss, dynamic_snippet_carousel_vcss):
    data_vcss = f'data-vcss="{vcss}"' if vcss else ''
    data_dynamic_snippet_vcss = f'data-s_dynamic_snippet-vcss="{dynamic_snippet_vcss}"' if dynamic_snippet_vcss else ''
    data_dynamic_snippet_carousel_vcss = f'data-s_dynamic_snippet_carousel-vcss="{dynamic_snippet_carousel_vcss}"' if dynamic_snippet_carousel_vcss else ''
    return f"""
    <section data-snippet="s_dynamic_snippet_products" class="s_dynamic_snippet_products oe_website_sale s_dynamic pt64 pb64 s_product_product_products_item o_colored_level"
        data-name="Products"
        data-number-of-records="16"
        data-product-category-id="all"
        data-show-variants="true"
        data-filter-id="1"
        data-template-key="website_sale.dynamic_filter_template_product_product_products_item"
        data-number-of-elements="4"
        data-number-of-elements-small-devices="2"
        data-carousel-interval="5000"
        {' '.join(filter(bool, [data_vcss, data_dynamic_snippet_vcss, data_dynamic_snippet_carousel_vcss]))}>
        <div class="s_dynamic_snippet_container container">
            <div class="row s_nb_column_fixed">
                <section class="s_dynamic_snippet_holder d-none px-4 placeholder-glow o_colored_level">
                    <div class="row">
                        <span class="placeholder col-3 rounded"></span>
                        <span class="placeholder col-2 offset-7 rounded"></span>
                        <span class="placeholder mt-3 col-6 rounded"></span>
                    </div>
                    <div class="row mt-4">
                        <span class="placeholder col-12 rounded" style="height: 250px;"></span>
                    </div>
                </section>
                <section class="d-flex flex-column s_dynamic_snippet_title oe_unremovable oe_unmovable mb-lg-0 pb-3 pb-md-0 s_col_no_resize o_colored_level">
                    <div class="w-lg-50">
                        <h2 class="h3">Our latest products</h2>
                        <p class="lead">Explore our curated selection and find the products that perfectly match your needs.</p>
                    </div>
                    <div>
                        <a class="btn btn-secondary" href="/shop">Shop all</a>
                    </div>
                </section>
                <section class="s_dynamic_snippet_content oe_unremovable oe_unmovable o_not_editable col s_col_no_resize o_colored_level">
                    <div class="dynamic_snippet_template"></div>
                </section>
            </div>
        </div>
    </section>
    """
