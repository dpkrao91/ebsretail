import { Component, useState } from "@odoo/owl";

export class PlanBox extends Component {
    static template = "mysubscription.PlanBox";

    static props = {
        isEnterprise: { type: Boolean, optional: true },
    }

    setup() {
        this.dashboardState = useState(this.env.dashboardState);
    };

    get enterpriseContent() {
        return {
            subtitle: "Open Source Apps +",
            addons: [
                { category: "Finance", apps: "Accounting, Documents" },
                { category: "Services", apps: "Field Service" },
                { category: "Logistic", apps: "Barcode, Shop Floor, PLM, Quality" },
                { category: "HR", apps: "Referrals, Appraisals" },
                { category: "Marketing", apps: "Automation, Social" },
                { category: "Productivity", apps: "AI, Sign, ESG, Timesheets" },
                { category: "Studio" },
            ]
        };
    }

    get communityContent() {
        return {
            subtitle: "Open Source Apps",
            addons: [],
        };
    }

    get plan() {
        return this.props.isEnterprise
            ? {
                title: "Odoo Enterprise",
                content: this.enterpriseContent,
                price: "46.80€",
            }
            : {
                title: "Odoo Community",
                content: this.communityContent,
                price: "Free",
                href: ""
            };
    }
}
