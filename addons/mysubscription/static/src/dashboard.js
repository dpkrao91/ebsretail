import { Component, useState, useSubEnv, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { session } from "@web/session";
import { DashboardBlock } from "./components/dashboard_block";
import { PlanBox } from "./components/plan_box"
import { DatabaseDialog } from "./components/database_dialog"
const { DateTime } = luxon;


class SubscriptionSection extends Component {
    static template = "mysubscription.SubscriptionSection";

    setup() {
        this.expirationDate = session.expiration_date
            ? DateTime.fromSQL(session.expiration_date).toLocaleString(DateTime.DATE_FULL)
            : DateTime.now().plus({ days: 30 }).toLocaleString(DateTime.DATE_FULL);
    }
}


class AddressSection extends Component {
    static template = "mysubscription.AddressSection";
    static components = { DashboardBlock };

    onEditAddress() { alert("Edit Address"); }
    onViewInvoices() { alert("View Invoice"); }
}


class PlanSection extends Component {
    static template = "mysubscription.PlanSection";
    static components = { PlanBox };
}


class DatabaseSection extends Component {
    static template = "mysubscription.DatabaseSection";
    static components = { DashboardBlock, DatabaseDialog };

    setup() {
        this.serverVersion = session.server_version;
        this.dashboardState = useState(this.env.dashboardState);
        this.dialog = useService("dialog");
        this.currentDbName = session.db;
    }

    downloadBackup() {
        this.dialog.add(DatabaseDialog, {
            action: "backup",
            dbName: this.currentDbName,
        });
    }

    duplicateDatabase() {
        this.dialog.add(DatabaseDialog, {
            action: "duplicate",
            dbName: this.currentDbName,
        });
    }

    dropDatabase() {
        this.dialog.add(DatabaseDialog, {
            action: "drop",
            dbName: this.currentDbName,
            warnMode: true,
        });
    }

    get upgradeHref() {
        return this.dashboardState.hasSubscription
            ? "https://upgrade.odoo.com"
            : "https://www.odoo.com/pricing";
    }
}

export class MySubscriptionDashboard extends Component {
    static template = "mysubscription.DashboardTemplate";
    static components = {
        SubscriptionSection,
        AddressSection,
        PlanSection,
        DatabaseSection,
    };
    setup() {
        this.state = useState({
            hasSubscription: false,
        })

        useSubEnv({ dashboardState: this.state });
    }
}

registry.category("actions").add("mysubscription.dashboard", MySubscriptionDashboard);
