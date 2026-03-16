/** @odoo-module **/

import { registry } from "@web/core/registry";
import {
    clickOnEditAndWaitEditMode,
    clickOnSave,
    registerWebsitePreviewTour,
} from "@website/js/tours/tour_utils";

var imageSelector = '#o-carousel-product .carousel-item.active img';
var imageName = "A Colorful Image";
var nameGreen = "Forest Green";

// This tour relies on a data created from the python test.
registry.category("web_tour.tours").add('shop_zoom', {
    url: '/shop?debug=1&search=' + imageName,
    steps: () => [
    {
        content: "select " + imageName,
        trigger: `.oe_product_cart a:text(${imageName})`,
        run: "click",
        expectUnloadPage: true,
    },
    {
        content: "click on the image",
        trigger: imageSelector,
        run: "click",
    },
    {
        content: "check that the image viewer opened",
        trigger: '.o_wsale_image_viewer',
    },
    {
        content: "close the image viewer",
        trigger: '.o_wsale_image_viewer_header span.fa-times',
        run: "click",
    },
    {
        content: "change variant",
        trigger: `input[data-attribute_name='Beautiful Color'][data-value_name='${nameGreen}']:not(:visible)`,
        run: 'click',
    },
    {
        content: "wait for variant to be loaded",
        trigger: '.oe_currency_value:contains("21.00")',
        run: "click",
    },
    {
        content: "click on the image",
        trigger: imageSelector,
        run: "click",
    },
    {
        content: "check there is a zoom on that big image",
        trigger: '.o_wsale_image_viewer',
    },
]});

registerWebsitePreviewTour(
    "shop_zoom_grid_image_order",
    {
        url: "/shop?debug=1&search=" + imageName,
    },
    () => [
        {
            content: "select " + imageName,
            trigger: `:iframe .oe_product_cart a:text(${imageName})`,
            run: "click",
        },
        ...clickOnEditAndWaitEditMode(),
        {
            content: "open customize tab",
            trigger: ".o_we_customize_snippet_btn",
            run: "click",
        },
        {
            content: "open the image layout selector",
            trigger: "we-select[data-name='o_wsale_image_layout'] we-toggler",
            run: "click",
        },
        {
            content: "switch to grid layout",
            trigger:
                "we-select[data-name='o_wsale_image_layout'] we-button[data-set-image-layout='grid']",
            run: "click",
        },
        ...clickOnSave(),
        // This step ensures that when a user clicks an image in the grid,
        // the image viewer opens on the same image the user visually
        // selected.
        {
            content: "click the second image in the grid (top-right image)",
            trigger: ":iframe .o_wsale_product_page_grid_column:nth-child(2) .product_detail_img",
            run: "click",
        },
        {
            content: "check the image viewer opened",
            trigger: ":iframe .o_wsale_image_viewer",
        },
        {
            content: "verify that the same image is selected in the viewer (second image)",
            trigger: ":iframe .o_wsale_image_viewer_carousel li:nth-child(2).active",
        },
        {
            content: "close the image viewer",
            trigger: ":iframe .o_wsale_image_viewer_header span.fa-times",
            run: "click",
        },
    ]
);
